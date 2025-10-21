from django.contrib import admin
from .models import Budget, Expense


@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ['user', 'amount', 'month', 'year', 'total_expenses', 'remaining_amount', 'created_at']
    list_filter = ['month', 'year', 'created_at']
    search_fields = ['user__username', 'user__email']
    readonly_fields = ['total_expenses', 'remaining_amount', 'percentage_used', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('user', 'amount', 'month', 'year')
        }),
        ('Calculs automatiques', {
            'fields': ('total_expenses', 'remaining_amount', 'percentage_used'),
            'classes': ('collapse',)
        }),
        ('Métadonnées', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['user', 'amount', 'category', 'date', 'description_short', 'created_at']
    list_filter = ['category', 'date', 'created_at']
    search_fields = ['user__username', 'user__email', 'description']
    date_hierarchy = 'date'
    
    def description_short(self, obj):
        """Affiche une version courte de la description"""
        if obj.description:
            return obj.description[:50] + '...' if len(obj.description) > 50 else obj.description
        return '-'
    description_short.short_description = 'Description'
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('user', 'amount', 'date', 'category', 'description')
        }),
        ('Métadonnées', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )