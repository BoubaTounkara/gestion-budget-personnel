# language: fr
Fonctionnalité: Gestion des dépenses
  En tant qu'utilisateur connecté
  Je veux pouvoir gérer mes dépenses
  Afin de suivre mes dépenses réelles et les comparer avec mon budget

  Contexte:
    Étant donné que je suis un utilisateur connecté
    Et que j'ai accès à l'API de gestion des dépenses

  Scénario: Ajouter une dépense
    Étant donné que je suis connecté
    Quand j'ajoute une dépense de 50€ pour l'alimentation le 15 janvier 2024
    Alors la dépense est enregistrée avec succès
    Et je reçois un message de confirmation
    Et la dépense est liée à mon compte
    Et le total des dépenses est mis à jour
    Et la dépense est associée au budget du mois correspondant

  Scénario: Modifier une dépense
    Étant donné que j'ai une dépense de 50€ pour l'alimentation
    Quand je modifie le montant à 60€
    Alors la dépense est mise à jour avec succès
    Et je reçois un message de confirmation
    Et le nouveau montant est de 60€
    Et les totaux sont recalculés automatiquement

  Scénario: Supprimer une dépense
    Étant donné que j'ai une dépense de 50€ pour l'alimentation
    Quand je supprime cette dépense
    Alors la dépense est supprimée avec succès
    Et je reçois un message de confirmation
    Et la dépense est supprimée de la base de données
    Et le total des dépenses est mis à jour

  Scénario: Ajouter une dépense avec description
    Étant donné que je suis connecté
    Quand j'ajoute une dépense de 25€ pour le transport avec la description "Taxi vers l'aéroport"
    Alors la dépense est enregistrée avec succès
    Et la description est sauvegardée
    Et je peux voir la description dans la liste des dépenses

  Scénario: Lister les dépenses par catégorie
    Étant donné que j'ai des dépenses dans différentes catégories
    Quand je consulte mes dépenses
    Alors je vois toutes mes dépenses
    Et elles sont organisées par catégorie
    Et je peux filtrer par catégorie

  Scénario: Lister les dépenses par mois
    Étant donné que j'ai des dépenses sur plusieurs mois
    Quand je consulte mes dépenses pour janvier 2024
    Alors je vois seulement les dépenses de janvier 2024
    Et les dépenses sont triées par date

  Scénario: Validation des données de dépense
    Étant donné que je suis connecté
    Quand j'essaie d'ajouter une dépense avec un montant négatif
    Alors je reçois une erreur de validation
    Et le message indique que le montant doit être positif

  Scénario: Validation de la date de dépense
    Étant donné que je suis connecté
    Quand j'essaie d'ajouter une dépense avec une date future
    Alors je reçois une erreur de validation
    Et le message indique que la date ne peut pas être dans le futur

  Scénario: Validation de la catégorie
    Étant donné que je suis connecté
    Quand j'essaie d'ajouter une dépense avec une catégorie invalide
    Alors je reçois une erreur de validation
    Et le message indique les catégories disponibles

