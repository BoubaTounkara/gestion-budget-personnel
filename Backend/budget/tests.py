"""
Tests principaux pour l'application budget
Ce fichier importe tous les tests des modules spécialisés
"""

from .test_models import BudgetModelTest, ExpenseModelTest
from .test_serializers import BudgetSerializerTest, ExpenseSerializerTest
from .test_views import BudgetAPITest, ExpenseAPITest, BudgetExpenseIntegrationTest

# Les tests sont organisés dans des modules séparés pour une meilleure lisibilité
# Ce fichier sert de point d'entrée pour tous les tests

__all__ = [
    'BudgetModelTest',
    'ExpenseModelTest', 
    'BudgetSerializerTest',
    'ExpenseSerializerTest',
    'BudgetAPITest',
    'ExpenseAPITest',
    'BudgetExpenseIntegrationTest'
]