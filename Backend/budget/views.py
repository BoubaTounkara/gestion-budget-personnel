from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db.models import Q, Sum
from datetime import datetime
from .models import Budget, Expense
from .serializers import (
    BudgetSerializer, ExpenseSerializer,
    BudgetCreateUpdateSerializer, ExpenseCreateUpdateSerializer
)


class BudgetListCreateView(generics.ListCreateAPIView):
    """
    Vue pour lister et créer des budgets
    """
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return BudgetCreateUpdateSerializer
        return BudgetSerializer
    
    def get_queryset(self):
        return Budget.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        try:
            self.perform_create(serializer)
        except Exception as e:
            return Response({
                'message': 'Un budget existe déjà pour ce mois et cette année',
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Retourner le budget créé avec toutes les informations
        budget_serializer = BudgetSerializer(serializer.instance, context={'request': request})
        return Response({
            'message': 'Budget créé avec succès',
            'budget': budget_serializer.data
        }, status=status.HTTP_201_CREATED)


class BudgetRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    Vue pour récupérer, modifier et supprimer un budget
    """
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return BudgetCreateUpdateSerializer
        return BudgetSerializer
    
    def get_queryset(self):
        return Budget.objects.filter(user=self.request.user)
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        # Retourner le budget modifié avec toutes les informations
        budget_serializer = BudgetSerializer(instance, context={'request': request})
        return Response({
            'message': 'Budget modifié avec succès',
            'budget': budget_serializer.data
        })
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({
            'message': 'Budget supprimé avec succès'
        }, status=status.HTTP_204_NO_CONTENT)


class ExpenseListCreateView(generics.ListCreateAPIView):
    """
    Vue pour lister et créer des dépenses
    """
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ExpenseCreateUpdateSerializer
        return ExpenseSerializer
    
    def get_queryset(self):
        queryset = Expense.objects.filter(user=self.request.user)
        
        # Filtres optionnels
        month = self.request.query_params.get('month')
        year = self.request.query_params.get('year')
        category = self.request.query_params.get('category')
        
        if month and year:
            queryset = queryset.filter(date__month=month, date__year=year)
        elif year:
            queryset = queryset.filter(date__year=year)
        
        if category:
            queryset = queryset.filter(category=category)
        
        return queryset
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        # Retourner la dépense créée avec toutes les informations
        expense_serializer = ExpenseSerializer(serializer.instance, context={'request': request})
        return Response({
            'message': 'Dépense ajoutée avec succès',
            'expense': expense_serializer.data
        }, status=status.HTTP_201_CREATED)


class ExpenseRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    Vue pour récupérer, modifier et supprimer une dépense
    """
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return ExpenseCreateUpdateSerializer
        return ExpenseSerializer
    
    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        
        # Retourner la dépense modifiée avec toutes les informations
        expense_serializer = ExpenseSerializer(instance, context={'request': request})
        return Response({
            'message': 'Dépense modifiée avec succès',
            'expense': expense_serializer.data
        })
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response({
            'message': 'Dépense supprimée avec succès'
        }, status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_month_budget(request):
    """
    Récupère le budget du mois en cours
    """
    now = datetime.now()
    try:
        budget = Budget.objects.get(
            user=request.user,
            month=now.month,
            year=now.year
        )
        serializer = BudgetSerializer(budget, context={'request': request})
        return Response({
            'budget': serializer.data,
            'message': f'Budget trouvé pour {budget.month_name} {budget.year}'
        })
    except Budget.DoesNotExist:
        return Response({
            'budget': None,
            'message': f'Aucun budget défini pour {now.month:02d}/{now.year}'
        }, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def budget_summary(request, year=None, month=None):
    """
    Récupère un résumé des budgets et dépenses
    """
    if not year:
        year = datetime.now().year
    if not month:
        month = datetime.now().month
    
    try:
        budget = Budget.objects.get(
            user=request.user,
            month=month,
            year=year
        )
        
        # Récupérer les dépenses du mois
        expenses = Expense.objects.filter(
            user=request.user,
            date__month=month,
            date__year=year
        )
        
        # Calculer les totaux par catégorie
        category_totals = {}
        for category_code, category_name in Expense.CATEGORY_CHOICES:
            total = expenses.filter(category=category_code).aggregate(
                total=Sum('amount')
            )['total'] or 0
            category_totals[category_code] = {
                'name': category_name,
                'total': float(total)
            }
        
        budget_serializer = BudgetSerializer(budget, context={'request': request})
        
        return Response({
            'budget': budget_serializer.data,
            'expenses_by_category': category_totals,
            'total_expenses': float(budget.total_expenses),
            'remaining_amount': float(budget.remaining_amount),
            'percentage_used': float(budget.percentage_used)
        })
        
    except Budget.DoesNotExist:
        return Response({
            'message': f'Aucun budget défini pour {month:02d}/{year}'
        }, status=status.HTTP_404_NOT_FOUND)