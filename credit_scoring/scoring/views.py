from django.shortcuts import render
from .models import Client, CreditApplication


def home(request):
    clients_count = Client.objects.count()
    applications_count = CreditApplication.objects.count()
    approved_count = CreditApplication.objects.filter(decision='Одобрено').count()
    rejected_count = CreditApplication.objects.filter(decision='Отказано').count()

    context = {
        'clients_count': clients_count,
        'applications_count': applications_count,
        'approved_count': approved_count,
        'rejected_count': rejected_count,
    }

    return render(request, 'home.html', context)


def client_list(request):
    clients = Client.objects.all()

    context = {
        'clients': clients
    }

    return render(request, 'client_list.html', context)