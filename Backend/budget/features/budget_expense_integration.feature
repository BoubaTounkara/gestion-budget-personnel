# language: fr
Fonctionnalité: Intégration budget et dépenses
  En tant qu'utilisateur connecté
  Je veux voir l'impact de mes dépenses sur mon budget
  Afin de mieux gérer mes finances

  Contexte:
    Étant donné que je suis un utilisateur connecté
    Et que j'ai un budget de 1000€ pour janvier 2024

  Scénario: Calcul automatique du montant restant
    Étant donné que j'ai un budget de 1000€ pour janvier 2024
    Et que j'ai des dépenses totalisant 300€
    Quand je consulte mon budget
    Alors je vois le montant restant de 700€
    Et le pourcentage utilisé est de 30%

  Scénario: Mise à jour du montant restant après ajout de dépense
    Étant donné que j'ai un budget de 1000€ pour janvier 2024
    Et que j'ai déjà dépensé 200€
    Quand j'ajoute une nouvelle dépense de 100€
    Alors le montant restant passe à 700€
    Et le pourcentage utilisé passe à 30%

  Scénario: Mise à jour du montant restant après modification de dépense
    Étant donné que j'ai un budget de 1000€ pour janvier 2024
    Et que j'ai une dépense de 100€
    Quand je modifie cette dépense à 150€
    Alors le montant restant passe à 850€
    Et le pourcentage utilisé passe à 15%

  Scénario: Mise à jour du montant restant après suppression de dépense
    Étant donné que j'ai un budget de 1000€ pour janvier 2024
    Et que j'ai une dépense de 100€
    Quand je supprime cette dépense
    Alors le montant restant revient à 1000€
    Et le pourcentage utilisé revient à 0%

  Scénario: Dépenses par catégorie
    Étant donné que j'ai un budget de 1000€ pour janvier 2024
    Et que j'ai des dépenses dans différentes catégories
    Quand je consulte le résumé de mon budget
    Alors je vois le total par catégorie
    Et je vois le total général des dépenses
    Et je vois le montant restant

  Scénario: Budget dépassé
    Étant donné que j'ai un budget de 1000€ pour janvier 2024
    Et que j'ai déjà dépensé 900€
    Quand j'ajoute une dépense de 200€
    Alors le budget est dépassé
    Et le montant restant est négatif (-100€)
    Et le pourcentage utilisé est supérieur à 100%

  Scénario: Consultation du budget sans dépenses
    Étant donné que j'ai un budget de 1000€ pour janvier 2024
    Et que je n'ai aucune dépense
    Quand je consulte mon budget
    Alors le montant restant est de 1000€
    Et le pourcentage utilisé est de 0%
    Et le total des dépenses est de 0€

