from django.shortcuts import render
from .models import Client, CreditApplication
from .forms import ClientForm, CreditApplicationForm
from django.shortcuts import redirect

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

def add_client(request):

    if request.method == 'POST':
        form = ClientForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('client_list')

    else:
        form = ClientForm()

    context = {
        'form': form
    }

    return render(request, 'add_client.html', context)

def add_application(request):
    if request.method == 'POST':
        form = CreditApplicationForm(request.POST)

        if form.is_valid():
            application = form.save()
            return redirect('application_detail', application_id=application.id)

    else:
        form = CreditApplicationForm()

    context = {
        'form': form
    }

    return render(request, 'add_application.html', context)


def application_detail(request, application_id):
    application = CreditApplication.objects.get(id=application_id)

    context = {
        'application': application
    }

    return render(request, 'application_detail.html', context)

def application_list(request):
    applications = CreditApplication.objects.all().order_by('-created_at')

    context = {
        'applications': applications
    }

    return render(request, 'application_list.html', context)