Feature: Création d’un compte utilisateur Backend

  Objectif:
    Permettre à un nouvel utilisateur de créer un compte personnel
    avec un email unique et un mot de passe sécurisé, afin d’accéder à l’application.

  Contexte:
    Given la base de données est vide ou ne contient pas d’utilisateur avec l’email "test@example.com"

  # 1. Création valide
  Scenario: Compte créé avec succès 201
    Given la base de données est vide ou ne contient pas d’utilisateur avec l’email "user@example.com"
    And un utilisateur fournit un email valide et unique "user@example.com"
    And un mot de passe respectant les règles de sécurité "Password@123"
    When il envoie une requête POST vers "/api/user/register"
    Then l’API retourne le statut 201
    And le compte est créé avec succès dans la base de données
    And la réponse contient un message de confirmation "Compte créé avec succès"
    And la réponse ne contient pas le mot de passe
    And le mot de passe est stocké sous forme de hash sécurisé bcrypt ou Argon2

  # 2. Email déjà utilisé
  Scenario: Email déjà utilisé 400
    Given un utilisateur existe déjà avec l’email "test@example.com"
    When il tente de s’inscrire avec le même email
    Then l’API retourne le statut 400
    And le corps contient un message "Email déjà utilisé"
    And le compte n’est pas recréé en base de données

  # 3. Mot de passe faible
  Scenario: Mot de passe faible 400
    Given un utilisateur fournit un email valide et unique "faible@example.com"
    And un mot de passe respectant les règles de sécurité "abc123"
    When il envoie une requête POST vers "/api/user/register"
    Then l’API retourne le statut 400
    And le corps contient un message "Le mot de passe doit contenir au moins 8 caractères, une majuscule, un chiffre et un caractère spécial"

  # 4. Sécurité des données en base
  Scenario: Sécurité du mot de passe en base
    Given un utilisateur existe déjà avec l’email "secure@example.com"
    Then le champ password n’est jamais stocké en clair
    And seul le hash du mot de passe est présent
    And le mot de passe est stocké sous forme de hash sécurisé bcrypt ou Argon2
