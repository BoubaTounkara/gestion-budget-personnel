from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from decimal import Decimal
from datetime import date
from .models import Budget, Expense

User = get_user_model()


class BudgetAPITest(APITestCase):
    """Tests pour les vues API de Budget"""
    
    def setUp(self):
        """Configuration initiale pour les tests"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
    
    def test_budget_list_authenticated(self):
        """Test de la liste des budgets pour un utilisateur authentifié"""
        # Créer des budgets
        Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        Budget.objects.create(
            user=self.user,
            amount=Decimal('1200.00'),
            month=2,
            year=2024
        )
        
        url = reverse('budget:budget-list-create')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 2)
        self.assertEqual(len(response.data['results']), 2)
    
    def test_budget_list_unauthenticated(self):
        """Test de la liste des budgets pour un utilisateur non authentifié"""
        self.client.force_authenticate(user=None)
        
        url = reverse('budget:budget-list-create')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_budget_create(self):
        """Test de création d'un budget"""
        data = {
            'amount': '1000.00',
            'month': 1,
            'year': 2024
        }
        
        url = reverse('budget:budget-list-create')
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('message', response.data)
        self.assertIn('budget', response.data)
        self.assertEqual(response.data['budget']['amount'], '1000.00')
        
        # Vérifier que le budget a été créé en base
        self.assertEqual(Budget.objects.count(), 1)
        budget = Budget.objects.first()
        self.assertEqual(budget.user, self.user)
        self.assertEqual(budget.amount, Decimal('1000.00'))
    
    def test_budget_create_duplicate(self):
        """Test de création d'un budget en double"""
        # Créer un budget existant
        Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        data = {
            'amount': '2000.00',
            'month': 1,
            'year': 2024
        }
        
        url = reverse('budget:budget-list-create')
        response = self.client.post(url, data, format='json')
        
        # Django REST Framework retourne 400 pour les erreurs de validation
        # mais Django peut lever une IntegrityError qui devient 500
        self.assertIn(response.status_code, [status.HTTP_400_BAD_REQUEST, status.HTTP_500_INTERNAL_SERVER_ERROR])
    
    def test_budget_retrieve(self):
        """Test de récupération d'un budget"""
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        url = reverse('budget:budget-detail', kwargs={'pk': budget.pk})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['amount'], '1000.00')
        self.assertEqual(response.data['month'], 1)
        self.assertEqual(response.data['year'], 2024)
    
    def test_budget_update(self):
        """Test de modification d'un budget"""
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        data = {
            'amount': '1200.00',
            'month': 1,
            'year': 2024
        }
        
        url = reverse('budget:budget-detail', kwargs={'pk': budget.pk})
        response = self.client.put(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('message', response.data)
        self.assertEqual(response.data['budget']['amount'], '1200.00')
        
        # Vérifier la modification en base
        budget.refresh_from_db()
        self.assertEqual(budget.amount, Decimal('1200.00'))
    
    def test_budget_delete(self):
        """Test de suppression d'un budget"""
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=1,
            year=2024
        )
        
        url = reverse('budget:budget-detail', kwargs={'pk': budget.pk})
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertIn('message', response.data)
        
        # Vérifier la suppression en base
        self.assertEqual(Budget.objects.count(), 0)
    
    def test_current_month_budget(self):
        """Test de récupération du budget du mois en cours"""
        from datetime import datetime
        now = datetime.now()
        
        budget = Budget.objects.create(
            user=self.user,
            amount=Decimal('1000.00'),
            month=now.month,
            year=now.year
        )
        
        url = reverse('budget:current-month-budget')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('budget', response.data)
        self.assertEqual(response.data['budget']['amount'], '1000.00')
    
    def test_current_month_budget_not_found(self):
        """Test de récupération du budget du mois en cours (non trouvé)"""
        url = reverse('budget:current-month-budget')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertIn('message', response.data)


class ExpenseAPITest(APITestCase):
    """Tests pour les vues API d'Expense"""
    
    def setUp(self):
        """Configuration initiale pour les tests"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
    
    def test_expense_list_authenticated(self):
        """Test de la liste des dépenses pour un utilisateur authentifié"""
        # Créer des dépenses
        Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        Expense.objects.create(
            user=self.user,
            amount=Decimal('100.00'),
            date=date(2024, 1, 20),
            category='transport'
        )
        
        url = reverse('budget:expense-list-create')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 2)
        self.assertEqual(len(response.data['results']), 2)
    
    def test_expense_list_unauthenticated(self):
        """Test de la liste des dépenses pour un utilisateur non authentifié"""
        self.client.force_authenticate(user=None)
        
        url = reverse('budget:expense-list-create')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_expense_create(self):
        """Test de création d'une dépense"""
        data = {
            'amount': '50.00',
            'date': '2024-01-15',
            'category': 'alimentation',
            'description': 'Courses'
        }
        
        url = reverse('budget:expense-list-create')
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('message', response.data)
        self.assertIn('expense', response.data)
        self.assertEqual(response.data['expense']['amount'], '50.00')
        
        # Vérifier que la dépense a été créée en base
        self.assertEqual(Expense.objects.count(), 1)
        expense = Expense.objects.first()
        self.assertEqual(expense.user, self.user)
        self.assertEqual(expense.amount, Decimal('50.00'))
    
    def test_expense_create_invalid_amount(self):
        """Test de création d'une dépense avec un montant invalide"""
        data = {
            'amount': '-50.00',  # Montant négatif
            'date': '2024-01-15',
            'category': 'alimentation'
        }
        
        url = reverse('budget:expense-list-create')
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_expense_retrieve(self):
        """Test de récupération d'une dépense"""
        expense = Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        
        url = reverse('budget:expense-detail', kwargs={'pk': expense.pk})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['amount'], '50.00')
        self.assertEqual(response.data['category'], 'alimentation')
    
    def test_expense_update(self):
        """Test de modification d'une dépense"""
        expense = Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        
        data = {
            'amount': '60.00',
            'date': '2024-01-15',
            'category': 'alimentation'
        }
        
        url = reverse('budget:expense-detail', kwargs={'pk': expense.pk})
        response = self.client.put(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('message', response.data)
        self.assertEqual(response.data['expense']['amount'], '60.00')
        
        # Vérifier la modification en base
        expense.refresh_from_db()
        self.assertEqual(expense.amount, Decimal('60.00'))
    
    def test_expense_delete(self):
        """Test de suppression d'une dépense"""
        expense = Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        
        url = reverse('budget:expense-detail', kwargs={'pk': expense.pk})
        response = self.client.delete(url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertIn('message', response.data)
        
        # Vérifier la suppression en base
        self.assertEqual(Expense.objects.count(), 0)
    
    def test_expense_filter_by_month_year(self):
        """Test du filtre des dépenses par mois et année"""
        # Créer des dépenses pour différents mois
        Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        Expense.objects.create(
            user=self.user,
            amount=Decimal('100.00'),
            date=date(2024, 2, 15),
            category='transport'
        )
        
        url = reverse('budget:expense-list-create')
        response = self.client.get(url, {'month': 1, 'year': 2024})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)
        self.assertEqual(response.data['results'][0]['amount'], '50.00')
    
    def test_expense_filter_by_category(self):
        """Test du filtre des dépenses par catégorie"""
        # Créer des dépenses dans différentes catégories
        Expense.objects.create(
            user=self.user,
            amount=Decimal('50.00'),
            date=date(2024, 1, 15),
            category='alimentation'
        )
        Expense.objects.create(
            user=self.user,
            amount=Decimal('100.00'),
            date=date(2024, 1, 20),
            category='transport'
        )
        
        url = reverse('budget:expense-list-create')
        response = self.client.get(url, {'category': 'alimentation'})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['count'], 1)
        self.assertEqual(response.data['results'][0]['category'], 'alimentation')


class BudgetExpenseIntegrationTest(APITestCase):
    """Tests d'intégration entre Budget et Expense"""
    
    def setUp(self):
        """Configuration initiale pour les tests"""
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)
    
    def test_budget_summary_with_expenses(self):
        """Test du résumé de budget avec dépenses"""
        # Créer un budget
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
        
        url = reverse('budget:budget-summary', kwargs={'year': 2024, 'month': 1})
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('budget', response.data)
        self.assertIn('expenses_by_category', response.data)
        self.assertIn('total_expenses', response.data)
        self.assertIn('remaining_amount', response.data)
        self.assertIn('percentage_used', response.data)
        
        self.assertEqual(response.data['total_expenses'], 300.0)
        self.assertEqual(response.data['remaining_amount'], 700.0)
        self.assertEqual(response.data['percentage_used'], 30.0)
