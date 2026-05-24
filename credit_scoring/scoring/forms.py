from django import forms
from .models import Client, CreditApplication

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client

        fields = [
            'full_name',
            'age',
            'monthly_income',
            'work_experience',
            'has_overdue_loans',
            'active_loans_count'
        ]

        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите ФИО'
            }),

            'age': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'monthly_income': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'work_experience': forms.NumberInput(attrs={
                'class': 'form-control'
            }),

            'active_loans_count': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
        }

class CreditApplicationForm(forms.ModelForm):
    class Meta:
        model = CreditApplication
        fields = [
            'client',
            'loan_amount',
            'loan_term_months'
        ]