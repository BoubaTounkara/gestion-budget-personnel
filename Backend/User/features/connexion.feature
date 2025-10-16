Feature: Authentification sécurisée

  Objectif:
    Garantir une connexion sécurisée des utilisateurs
    en respectant les bonnes pratiques de validation, de hachage des mots de passe
    et de gestion de session cookie httpOnly ou JWT.

  Contexte:
    Given un utilisateur existe en base avec:
      | email             | passwordHash                        | createdAt           |
      | thiam@example.com | $argon2id$v=19$m=102400,t=2,p=8$... | 2025-10-17T14:30:00 |

  # 1. Connexion réussie
  Scenario: Connexion réussie 200
    When j'envoie une requête POST vers "/api/user/login" avec:
      | email             | password     |
      | thiam@example.com | Password@123 |
    Then la réponse a le statut 200
    And le corps contient un message "Connexion réussie"
    And une session sécurisée est établie avec un token JWT valide qui est renvoyé dans la réponse
    And la réponse contient l’email "thiam@example.com"
    And la réponse ne contient jamais le mot de passe

  # 2. Identifiants invalides
  Scenario: Identifiants invalides 401
    When j'envoie une requête POST vers "/api/user/login" avec:
      | email             | password    |
      | thiam@example.com | Mauvais@123 |
    Then la réponse a le statut 401
    And le corps contient un message d’erreur générique "Identifiants invalides"
    And aucune session ni token n’est créée

  # 3. Validation d’entrée invalide
  Scenario: Mot de passe manquant 400
    When j'envoie une requête POST vers "/api/user/login" avec:
      | email             | password |
      | thiam@example.com |          |
    Then la réponse a le statut 400
    And le corps contient les erreurs suivantes:
      | champ    | erreur            |
      | password | Mot de passe requis |
    And aucun utilisateur n’est authentifié


  # 4. Sécurité du mot de passe
  Scenario: Sécurité du mot de passe
    Then le mot de passe n’est jamais stocké en clair
    And seul un hash sécurisé bcrypt ou Argon2 est présent

  # 5. Gestion des sessions et tokens
  Scenario: Gestion de session sécurisée
    Then le cookie de session doit être httpOnly
    And si JWT est utilisé, le token doit avoir une durée de vie limitée
