from django.contrib import admin
from .models import Client, CreditApplication


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'age',
        'monthly_income',
        'work_experience',
        'has_overdue_loans',
        'active_loans_count',
    )


@admin.register(CreditApplication)
class CreditApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'client',
        'loan_amount',
        'loan_term_months',
        'score',
        'decision',
        'created_at',
    )
    readonly_fields = ('score', 'decision')