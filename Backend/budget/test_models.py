from django.test import TestCase
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from decimal import Decimal
from datetime import date
from .models import Budget, Expense


class BudgetModelTest(TestCase):
    """Tests pour le modèle Budget"""
    
    def setUp(self):
        """Configuration initiale pour les tests"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_budget_creation(self):
        """Test de création d'un budget"""
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        self.assertEqual(budget.user, self.user)
        self.assertEqual(budget.amount, Decimal('1000.00'))
        self.assertEqual(budget.month, 1)
        self.assertEqual(budget.year, 2024)
        self.assertEqual(str(budget), "Budget testuser - 01/2024: 1000.00€")
    
    def test_budget_month_name(self):
        """Test du nom du mois en français"""
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        self.assertEqual(budget.month_name, 'Janvier')
        
        budget.month = 12
        self.assertEqual(budget.month_name, 'Décembre')
    
    def test_budget_unique_constraint(self):
        """Test de la contrainte d'unicité user/month/year"""
        Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        # Tentative de création d'un budget en double
        with self.assertRaises(Exception):
            Budget.objects.create(
                user=self.user,
                amount=Decimal('2000.00'),
                month=1,
                year=2024
            )
    
    def test_budget_total_expenses_empty(self):
        """Test du calcul des dépenses totales (aucune dépense)"""
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        self.assertEqual(budget.total_expenses, Decimal('0.00'))
    
    def test_budget_total_expenses_with_expenses(self):
        """Test du calcul des dépenses totales avec des dépenses"""
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        # Créer des dépenses
        Expense.objects.create(
            user=self.user,
            amount=Decimal('100.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        Expense.objects.create(
            user=self.user,
            amount=Decimal('200.00'),
            date=date(2024, 1, 20),
            category='transport'
        )
        
        self.assertEqual(budget.total_expenses, Decimal('300.00'))
    
    def test_budget_remaining_amount(self):
        """Test du calcul du montant restant"""
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        Expense.objects.create(
            user=self.user,
            amount=Decimal('300.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        
        self.assertEqual(budget.remaining_amount, Decimal('700.00'))
    
    def test_budget_percentage_used(self):
        """Test du calcul du pourcentage utilisé"""
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        Expense.objects.create(
            user=self.user,
            amount=Decimal('250.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        
        self.assertEqual(budget.percentage_used, 25.0)
    
    def test_budget_ordering(self):
        """Test de l'ordre des budgets (plus récent en premier)"""
        budget1 = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        budget2 = Budget.objects.create(
            user=self.user,
            amount=Decimal('1200.00'),
            month=2,
            year=2024
        )
        
        budgets = Budget.objects.all()
        self.assertEqual(budgets[0], budget2)  # Plus récent en premier
        self.assertEqual(budgets[1], budget1)


class ExpenseModelTest(TestCase):
    """Tests pour le modèle Expense"""
    
    def setUp(self):
        """Configuration initiale pour les tests"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_expense_creation(self):
        """Test de création d'une dépense"""
        expense = Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation',
            description='Courses au supermarché'
        )
        
        self.assertEqual(expense.user, self.user)
        self.assertEqual(expense.amount, Decimal('50.00'))
        self.assertEqual(expense.date, date(2024, 1, 15))
        self.assertEqual(expense.category, 'alimentation')
        self.assertEqual(expense.description, 'Courses au supermarché')
        self.assertEqual(str(expense), "testuser - Alimentation: 50.00€ (2024-01-15)")
    
    def test_expense_category_choices(self):
        """Test des choix de catégories disponibles"""
        valid_categories = [choice[0] for choice in Expense.CATEGORY_CHOICES]
        
        for category in valid_categories:
            expense = Expense.objects.create(
                user=self.user,
                amount=Decimal('10.00'),
                date=date(2024, 1, 15),
                category=category
            )
            self.assertEqual(expense.category, category)
    
    def test_expense_budget_association(self):
        """Test de l'association dépense-budget"""
        # Créer un budget
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        # Créer une dépense pour le même mois/année
        expense = Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        
        self.assertEqual(expense.budget, budget)
    
    def test_expense_budget_no_budget(self):
        """Test de l'association dépense-budget (pas de budget)"""
        expense = Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        
        self.assertIsNone(expense.budget)
    
    def test_expense_ordering(self):
        """Test de l'ordre des dépenses (plus récente en premier)"""
        expense1 = Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        expense2 = Expense.objects.create(
            user=self.user,
            amount=Decimal('100.00'),
            date=date(2024, 1, 20),
            category='transport'
        )
        
        expenses = Expense.objects.all()
        self.assertEqual(expenses[0], expense2)  # Plus récente en premier
        self.assertEqual(expenses[1], expense1)
    
    def test_expense_without_description(self):
        """Test de création d'une dépense sans description"""
        expense = Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        
        self.assertIsNone(expense.description)

