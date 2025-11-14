# language: fr
Fonctionnalité: Authentification API
  En tant qu'utilisateur
  Je veux que l'API soit sécurisée
  Afin de protéger mes données personnelles

  Contexte:
    Étant donné que l'API est configurée avec authentification

  Scénario: Accès non autorisé aux budgets
    Étant donné que je ne suis pas connecté
    Quand j'essaie d'accéder à la liste des budgets
    Alors je reçois une erreur 401 (Non autorisé)
    Et je ne peux pas voir les budgets

  Scénario: Accès non autorisé aux dépenses
    Étant donné que je ne suis pas connecté
    Quand j'essaie d'accéder à la liste des dépenses
    Alors je reçois une erreur 401 (Non autorisé)
    Et je ne peux pas voir les dépenses

  Scénario: Accès autorisé après connexion
    Étant donné que je suis connecté en tant qu'utilisateur valide
    Quand j'accède à la liste des budgets
    Alors je reçois une réponse 200 (OK)
    Et je peux voir mes budgets

  Scénario: Isolation des données utilisateur
    Étant donné que je suis connecté en tant qu'utilisateur A
    Et qu'il existe des budgets pour l'utilisateur B
    Quand j'accède à la liste des budgets
    Alors je ne vois que mes propres budgets
    Et je ne peux pas accéder aux budgets de l'utilisateur B

  Scénario: Création de budget avec authentification
    Étant donné que je suis connecté
    Quand je crée un nouveau budget
    Alors le budget est associé à mon compte
    Et je reçois une confirmation de création

  Scénario: Création de dépense avec authentification
    Étant donné que je suis connecté
    Quand j'ajoute une nouvelle dépense
    Alors la dépense est associée à mon compte
    Et je reçois une confirmation de création

  Scénario: Modification avec authentification
    Étant donné que je suis connecté
    Et que j'ai un budget existant
    Quand je modifie ce budget
    Alors la modification est appliquée
    Et je reçois une confirmation

  Scénario: Suppression avec authentification
    Étant donné que je suis connecté
    Et que j'ai une dépense existante
    Quand je supprime cette dépense
    Alors la suppression est effectuée
    Et je reçois une confirmation

