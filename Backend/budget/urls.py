from django.urls import path
from . import views

app_name = 'budget'

urlpatterns = [
    # URLs pour les budgets
    path('budgets/', views.BudgetListCreateView.as_view(), name='budget-list-create'),
    path('budgets/<int:pk>/', views.BudgetRetrieveUpdateDestroyView.as_view(), name='budget-detail'),
    path('budgets/current-month/', views.current_month_budget, name='current-month-budget'),
    path('budgets/summary/<int:year>/<int:month>/', views.budget_summary, name='budget-summary'),
    path('budgets/summary/', views.budget_summary, name='budget-summary-current'),
    
    # URLs pour les dépenses
    path('expenses/', views.ExpenseListCreateView.as_view(), name='expense-list-create'),
    path('expenses/<int:pk>/', views.ExpenseRetrieveUpdateDestroyView.as_view(), name='expense-detail'),

    
]

