from django.shortcuts import render
from .models import Client, CreditApplication
from .forms import ClientForm, CreditApplicationForm
from django.shortcuts import redirect
from django.db.models import Avg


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


def dashboard(request):
    total_applications = CreditApplication.objects.count()
    approved = CreditApplication.objects.filter(decision='Одобрено').count()
    rejected = CreditApplication.objects.filter(decision='Отказано').count()
    manual = CreditApplication.objects.filter(decision='На ручную проверку').count()

    avg_score = CreditApplication.objects.aggregate(Avg('score'))['score__avg']

    context = {
        'total_applications': total_applications,
        'approved': approved,
        'rejected': rejected,
        'manual': manual,
        'avg_score': avg_score,
    }

    return render(request, 'dashboard.html', context)

def application_list(request):
    decision = request.GET.get('decision')

    applications = CreditApplication.objects.all().order_by('-created_at')

    if decision:
        applications = applications.filter(decision=decision)

    context = {
        'applications': applications,
        'selected_decision': decision
    }

    return render(request, 'application_list.html', context)


def client_list(request):
    search = request.GET.get('search')

    clients = Client.objects.all()

    if search:
        clients = clients.filter(full_name__icontains=search)

    context = {
        'clients': clients,
        'search': search
    }

    return render(request, 'client_list.html', context)

def client_detail(request, client_id):
    client = Client.objects.get(id=client_id)
    applications = CreditApplication.objects.filter(client=client).order_by('-created_at')

    context = {
        'client': client,
        'applications': applications
    }

    return render(request, 'client_detail.html', context)

def edit_client(request, client_id):

    client = Client.objects.get(id=client_id)

    if request.method == 'POST':
        form = ClientForm(request.POST, instance=client)

        if form.is_valid():
            form.save()
            return redirect('client_detail', client_id=client.id)

    else:
        form = ClientForm(instance=client)

    context = {
        'form': form,
        'client': client
    }

    return render(request, 'edit_client.html', context)


def delete_client(request, client_id):

    client = Client.objects.get(id=client_id)

    if request.method == 'POST':
        client.delete()
        return redirect('client_list')

    context = {
        'client': client
    }

    return render(request, 'delete_client.html', context)