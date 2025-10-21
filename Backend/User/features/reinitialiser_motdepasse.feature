Feature: Réinitialisation du mot de passe
  Objectif :
  Permettre à un utilisateur de réinitialiser son mot de passe via un token JWT
  envoyé par email et valide pour une durée limitée.

  Background:
    Given un utilisateur existe en base avec:
      | email                  | passwordHash                        | createdAt           |
      | thiam@example.com       | $argon2id$v=19$m=102400,t=2,p=8$... | 2025-10-18T12:00:00 |

  # SCÉNARIO 1 : Demande de réinitialisation réussie


  Scenario: Demande de réinitialisation réussie
    When j'envoie une requête POST vers "/api/user/reset-request/" avec:
      | email            |
      | thiam@example.com |
    Then la réponse a le statut 200
    And le message de réponse est:
      """
      Si un compte existe avec cet email, un lien de réinitialisation a été envoyé.
      """
    And un lien de réinitialisation est généré avec un token JWT valide

  # SCÉNARIO 2 : Réinitialisation réussie avec un token valide


  Scenario: Réinitialisation réussie
    Given j'ai reçu un token de réinitialisation valide
    When j'envoie une requête POST vers "/api/user/reset-password/" avec:
      | token         | newPassword     |
      | <token_valide> | Nouveau@12345   |
    Then la réponse a le statut 200
    And le message de réponse est:
      """
      Mot de passe mis à jour avec succès.
      """
    And le mot de passe en base est mis à jour et haché

  # SCÉNARIO 3 : Token expiré ou invalide


  Scenario: Token expiré ou invalide
    Given j'utilise un token expiré ou altéré
    When j'envoie une requête POST vers "/api/user/reset-password/" avec:
      | token             | newPassword |
      | <token_invalide>  | Test@12345  |
    Then la réponse a le statut 400
    And le message de réponse contient "Lien invalide ou expiré"

  # SCÉNARIO 4 : Mot de passe non conforme


  Scenario: Mot de passe non conforme
    Given j'ai reçu un token de réinitialisation valide
    When j'envoie une requête POST vers "/api/user/reset-password/" avec:
      | token         | newPassword |
      | <token_valide> | faible123   |
    Then la réponse a le statut 400
    And le message de réponse contient "Le mot de passe doit contenir"

  # SCÉNARIO 5 : Email manquant dans la requête


  Scenario: Email manquant dans la requête
    When j'envoie une requête POST vers "/api/user/reset-request/" avec:
      | email |
      |        |
    Then la réponse a le statut 400
    And le message de réponse est:
      """
      Email requis
      """
