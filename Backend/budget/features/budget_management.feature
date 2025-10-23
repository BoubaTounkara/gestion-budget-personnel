# language: fr
Fonctionnalité: Gestion des budgets mensuels
  En tant qu'utilisateur connecté
  Je veux pouvoir gérer mes budgets mensuels
  Afin de planifier et suivre mes dépenses

  Contexte:
    Étant donné que je suis un utilisateur connecté
    Et que j'ai accès à l'API de gestion de budget

  Scénario: Définir un budget mensuel
    Étant donné que je n'ai pas de budget défini pour le mois en cours
    Quand je crée un budget de 1000€ pour le mois de janvier 2024
    Alors le budget est enregistré avec succès
    Et je reçois un message de confirmation
    Et le budget est visible sur mon tableau de bord
    Et le montant total est de 1000€

  Scénario: Ajuster un budget mensuel existant
    Étant donné que j'ai un budget de 1000€ pour janvier 2024
    Quand je modifie le budget pour 1200€
    Alors le budget est mis à jour avec succès
    Et je reçois un message de confirmation
    Et le nouveau montant est de 1200€
    Et l'historique du budget est mis à jour

  Scénario: Consulter le budget du mois
    Étant donné que j'ai un budget de 1000€ pour janvier 2024
    Quand je consulte mon budget du mois
    Alors je vois le montant du budget enregistré
    Et l'interface affiche clairement le budget du mois
    Et je peux voir le montant restant disponible

  Scénario: Tentative de création d'un budget en double
    Étant donné que j'ai déjà un budget pour janvier 2024
    Quand j'essaie de créer un autre budget pour janvier 2024
    Alors je reçois une erreur de validation
    Et le message indique qu'un budget existe déjà pour ce mois

  Scénario: Validation des données de budget
    Étant donné que je suis connecté
    Quand j'essaie de créer un budget avec un montant négatif
    Alors je reçois une erreur de validation
    Et le message indique que le montant doit être positif

  Scénario: Validation du mois
    Étant donné que je suis connecté
    Quand j'essaie de créer un budget avec un mois invalide (15)
    Alors je reçois une erreur de validation
    Et le message indique que le mois doit être entre 1 et 12

