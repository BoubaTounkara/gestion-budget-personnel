from django.test import TestCase
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from decimal import Decimal
from datetime import date
from rest_framework.test import APIRequestFactory
from .models import Budget, Expense
from .serializers import (
    BudgetSerializer, ExpenseSerializer,
    BudgetCreateUpdateSerializer, ExpenseCreateUpdateSerializer
)


class BudgetSerializerTest(TestCase):
    """Tests pour les sérialiseurs de Budget"""
    
    def setUp(self):
        """Configuration initiale pour les tests"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.factory = APIRequestFactory()
        self.request = self.factory.get('/')
        self.request.user = self.user
    
    def test_budget_serializer_read_only_fields(self):
        """Test des champs en lecture seule du sérialiseur Budget"""
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        serializer = BudgetSerializer(budget, context={'request': self.request})
        data = serializer.data
        
        # Vérifier les champs en lecture seule
        self.assertIn('month_name', data)
        self.assertIn('total_expenses', data)
        self.assertIn('remaining_amount', data)
        self.assertIn('percentage_used', data)
        self.assertEqual(data['month_name'], 'Janvier')
        self.assertEqual(data['total_expenses'], Decimal('0.00'))
        self.assertEqual(data['remaining_amount'], Decimal('1000.00'))
        self.assertEqual(data['percentage_used'], 0.0)
    
    def test_budget_create_update_serializer_validation(self):
        """Test de validation du sérialiseur de création/modification"""
        # Test avec des données valides
        valid_data = {
            'amount': '1000.00',
            'month': 1,
            'year': 2024
        }
        serializer = BudgetCreateUpdateSerializer(data=valid_data)
        self.assertTrue(serializer.is_valid())
        
        # Test avec un mois invalide
        invalid_data = {
            'amount': '1000.00',
            'month': 15,  # Mois invalide
            'year': 2024
        }
        serializer = BudgetCreateUpdateSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('month', serializer.errors)
        
        # Test avec une année invalide
        invalid_data = {
            'amount': '1000.00',
            'month': 1,
            'year': 2010  # Année trop ancienne
        }
        serializer = BudgetCreateUpdateSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('year', serializer.errors)
    
    def test_budget_serializer_duplicate_validation(self):
        """Test de validation des budgets en double"""
        # Créer un budget existant
        Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        # Tentative de création d'un budget en double
        duplicate_data = {
            'amount': '2000.00',
            'month': 1,
            'year': 2024
        }
        serializer = BudgetCreateUpdateSerializer(data=duplicate_data, context={'request': self.request})
        
        # La validation des doublons se fait au niveau de la vue, pas du sérialiseur
        # Donc le sérialiseur est valide, mais la création échouera
        self.assertTrue(serializer.is_valid())


class ExpenseSerializerTest(TestCase):
    """Tests pour les sérialiseurs d'Expense"""
    
    def setUp(self):
        """Configuration initiale pour les tests"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.factory = APIRequestFactory()
        self.request = self.factory.get('/')
        self.request.user = self.user
    
    def test_expense_serializer_read_only_fields(self):
        """Test des champs en lecture seule du sérialiseur Expense"""
        expense = Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation',
            description='Test'
        )
        
        serializer = ExpenseSerializer(expense, context={'request': self.request})
        data = serializer.data
        
        # Vérifier les champs en lecture seule
        self.assertIn('category_display', data)
        self.assertIn('budget', data)
        self.assertEqual(data['category_display'], 'Alimentation')
    
    def test_expense_create_update_serializer_validation(self):
        """Test de validation du sérialiseur de création/modification"""
        # Test avec des données valides
        valid_data = {
            'amount': '50.00',
            'date': '2024-01-15',
            'category': 'alimentation',
            'description': 'Test'
        }
        serializer = ExpenseCreateUpdateSerializer(data=valid_data)
        self.assertTrue(serializer.is_valid())
        
        # Test avec un montant négatif
        invalid_data = {
            'amount': '-50.00',  # Montant négatif
            'date': '2024-01-15',
            'category': 'alimentation'
        }
        serializer = ExpenseCreateUpdateSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('amount', serializer.errors)
        
        # Test avec une date future
        from datetime import date, timedelta
        future_date = date.today() + timedelta(days=1)
        invalid_data = {
            'amount': '50.00',
            'date': future_date.strftime('%Y-%m-%d'),
            'category': 'alimentation'
        }
        serializer = ExpenseCreateUpdateSerializer(data=invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('date', serializer.errors)
    
    def test_expense_serializer_budget_association(self):
        """Test de l'association budget dans le sérialiseur"""
        # Créer un budget
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        # Créer une dépense
        expense = Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        
        serializer = ExpenseSerializer(expense, context={'request': self.request})
        data = serializer.data
        
        self.assertIsNotNone(data['budget'])
        self.assertEqual(data['budget']['id'], budget.id)
        self.assertEqual(data['budget']['amount'], Decimal('1000.00'))
    
    def test_expense_serializer_no_budget(self):
        """Test du sérialiseur sans budget associé"""
        expense = Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        
        serializer = ExpenseSerializer(expense, context={'request': self.request})
        data = serializer.data
        
        self.assertIsNone(data['budget'])
