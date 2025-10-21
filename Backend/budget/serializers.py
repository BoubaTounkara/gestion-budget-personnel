from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Budget, Expense
from datetime import datetime

User = get_user_model()


class BudgetSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour le modèle Budget
    """
    month_name = serializers.ReadOnlyField()
    total_expenses = serializers.ReadOnlyField()
    remaining_amount = serializers.ReadOnlyField()
    percentage_used = serializers.ReadOnlyField()
    user = serializers.StringRelatedField(read_only=True)
    user_id = serializers.IntegerField(source='user.id', read_only=True)
    
    class Meta:
        model = Budget
        fields = [
            'id', 'user', 'user_id', 'amount', 'month', 'year', 
            'month_name', 'total_expenses', 'remaining_amount', 
            'percentage_used', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate_month(self, value):
        """Validation du mois (1-12)"""
        if not 1 <= value <= 12:
            raise serializers.ValidationError("Le mois doit être entre 1 et 12")
        return value
    
    def validate_year(self, value):
        """Validation de l'année"""
        current_year = datetime.now().year
        if value < 2020 or value > current_year + 1:
            raise serializers.ValidationError(
                f"L'année doit être entre 2020 et {current_year + 1}"
            )
        return value
    
    def validate(self, data):
        """Validation globale"""
        # Vérifier qu'il n'y a pas déjà un budget pour ce mois/année
        if self.instance is None:  # Création
            existing_budget = Budget.objects.filter(
                user=self.context['request'].user,
                month=data['month'],
                year=data['year']
            ).exists()
            if existing_budget:
                raise serializers.ValidationError(
                    "Un budget existe déjà pour ce mois et cette année"
                )
        return data


class ExpenseSerializer(serializers.ModelSerializer):
    """
    Sérialiseur pour le modèle Expense
    """
    category_display = serializers.CharField(source='get_category_display', read_only=True)
    user = serializers.StringRelatedField(read_only=True)
    user_id = serializers.IntegerField(source='user.id', read_only=True)
    budget = serializers.SerializerMethodField()
    
    class Meta:
        model = Expense
        fields = [
            'id', 'user', 'user_id', 'amount', 'date', 'category', 
            'category_display', 'description', 'budget',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_budget(self, obj):
        """Retourne les informations du budget associé"""
        budget = obj.budget
        if budget:
            return {
                'id': budget.id,
                'amount': budget.amount,
                'month': budget.month,
                'year': budget.year,
                'remaining_amount': budget.remaining_amount
            }
        return None
    
    def validate_date(self, value):
        """Validation de la date"""
        if value > datetime.now().date():
            raise serializers.ValidationError(
                "La date de la dépense ne peut pas être dans le futur"
            )
        return value
    
    def validate_amount(self, value):
        """Validation du montant"""
        if value <= 0:
            raise serializers.ValidationError(
                "Le montant doit être supérieur à 0"
            )
        return value


class BudgetCreateUpdateSerializer(serializers.ModelSerializer):
    """
    Sérialiseur simplifié pour la création/modification de budget
    """
    class Meta:
        model = Budget
        fields = ['amount', 'month', 'year']
    
    def validate_month(self, value):
        """Validation du mois (1-12)"""
        if not 1 <= value <= 12:
            raise serializers.ValidationError("Le mois doit être entre 1 et 12")
        return value
    
    def validate_year(self, value):
        """Validation de l'année"""
        current_year = datetime.now().year
        if value < 2020 or value > current_year + 1:
            raise serializers.ValidationError(
                f"L'année doit être entre 2020 et {current_year + 1}"
            )
        return value


class ExpenseCreateUpdateSerializer(serializers.ModelSerializer):
    """
    Sérialiseur simplifié pour la création/modification de dépense
    """
    class Meta:
        model = Expense
        fields = ['amount', 'date', 'category', 'description']
    
    def validate_date(self, value):
        """Validation de la date"""
        if value > datetime.now().date():
            raise serializers.ValidationError(
                "La date de la dépense ne peut pas être dans le futur"
            )
        return value
    
    def validate_amount(self, value):
        """Validation du montant"""
        if value <= 0:
            raise serializers.ValidationError(
                "Le montant doit être supérieur à 0"
            )
        return value

