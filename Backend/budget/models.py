from django.db import models
from django.contrib.auth import get_user_model
from django.db.models import Sum
from django.core import validators
from decimal import Decimal

User = get_user_model()


class Budget(models.Model):
    """
    Modèle pour représenter un budget mensuel d'un utilisateur
    """
    MONTH_CHOICES = [
        (1, 'Janvier'), (2, 'Février'), (3, 'Mars'), (4, 'Avril'),
        (5, 'Mai'), (6, 'Juin'), (7, 'Juillet'), (8, 'Août'),
        (9, 'Septembre'), (10, 'Octobre'), (11, 'Novembre'), (12, 'Décembre')
    ]
    
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='budgets',
        help_text='Utilisateur propriétaire du budget'
    )
    amount = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        help_text='Montant du budget en euros',
        validators=[validators.MinValueValidator(Decimal('0.01'))]
    )
    month = models.PositiveIntegerField(
        help_text='Mois (1-12)',
        choices=MONTH_CHOICES
    )
    year = models.PositiveIntegerField(
        help_text='Année'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Budget'
        verbose_name_plural = 'Budgets'
        ordering = ['-year', '-month']
        unique_together = ('user', 'month', 'year')
    
    def __str__(self):
        return f"Budget {self.user.username} - {self.month:02d}/{self.year}: {self.amount}€"
    
    @property
    def month_name(self):
        """Retourne le nom du mois en français"""
        month_names = {
            1: 'Janvier', 2: 'Février', 3: 'Mars', 4: 'Avril',
            5: 'Mai', 6: 'Juin', 7: 'Juillet', 8: 'Août',
            9: 'Septembre', 10: 'Octobre', 11: 'Novembre', 12: 'Décembre'
        }
        return month_names.get(self.month, '')
    
    @property
    def total_expenses(self):
        """Calcule le total des dépenses pour ce budget"""
        expenses = Expense.objects.filter(
            user=self.user,
            date__month=self.month,
            date__year=self.year
        ).aggregate(total=Sum('amount'))['total']
        return expenses or Decimal('0.00')
    
    @property
    def remaining_amount(self):
        """Calcule le montant restant"""
        return self.amount - self.total_expenses
    
    @property
    def percentage_used(self):
        """Calcule le pourcentage du budget utilisé"""
        if self.amount == 0:
            return 0.0
        return float((self.total_expenses / self.amount) * 100)


class Expense(models.Model):
    """
    Modèle pour représenter une dépense d'un utilisateur
    """
    CATEGORY_CHOICES = [
        ('alimentation', 'Alimentation'),
        ('transport', 'Transport'),
        ('logement', 'Logement'),
        ('sante', 'Santé'),
        ('loisirs', 'Loisirs'),
        ('education', 'Éducation'),
        ('vetements', 'Vêtements'),
        ('autres', 'Autres'),
    ]
    
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='expenses',
        help_text='Utilisateur propriétaire de la dépense'
    )
    amount = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        help_text='Montant de la dépense en euros',
        validators=[validators.MinValueValidator(Decimal('0.01'))]
    )
    date = models.DateField(help_text='Date de la dépense')
    category = models.CharField(
        max_length=20, 
        choices=CATEGORY_CHOICES,
        help_text='Catégorie de la dépense'
    )
    description = models.TextField(
        blank=True, 
        null=True, 
        help_text='Description optionnelle de la dépense'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Dépense'
        verbose_name_plural = 'Dépenses'
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.get_category_display()}: {self.amount}€ ({self.date})"
    
    @property
    def budget(self):
        """Retourne le budget associé à cette dépense"""
        try:
            return Budget.objects.get(
                user=self.user,
                month=self.date.month,
                year=self.date.year
            )
        except Budget.DoesNotExist:
            return None