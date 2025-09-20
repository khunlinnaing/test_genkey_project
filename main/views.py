from django.shortcuts import render, redirect, HttpResponse
from django.core.paginator import Paginator
from django.contrib import messages
from django.utils import timezone
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import *
from .models import *
from itsdangerous import URLSafeSerializer
from django.utils import timezone
from .FormFields.authForms import *
from .FormFields.contactForms import *

def encrypt_customer_name(customer):
    SECRET = customer.secret_key
    s = URLSafeSerializer(SECRET)
    json_data = s.dumps({
        "username": customer.name,
        "start_date": str(customer.start_date),
        "end_date": str(customer.end_date)
    })
    return json_data


def index(request):
    return render(request, 'pages/basepages/body.html')


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            identifier = form.cleaned_data['identifier']
            password = form.cleaned_data['password']
            user = authenticate(request, username=identifier, password=password)
            if user is None:
                try:
                    user_obj = User.objects.get(email=identifier)
                    user = authenticate(request, username=user_obj.username, password=password)
                except User.DoesNotExist:
                    user = None
            if user is not None:
                login(request, user)
                return redirect('main:index-page')
            else:
                messages.error(request, 'Invalid credentials')
    else:
        form = LoginForm()
    return render(request, './pages/auth/login.html', {"form": form})

def contact_view(request):
    if request.method == "POST":
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Success')
            return redirect('main:contact-view')
        else:
            messages.error(request, 'error')
        print(form)
    else:
        form = ContactMessageForm()
    return render(request, './pages/contact.html', {"form": form})

def about_view(request):
    return render(request, './pages/about.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect("main:index-page")

@login_required
def get_customer(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer created successfully.")
            return redirect('main:get-customer')
        else:
            messages.error(request, "Please correct the errors in the form.")
    else:
        form = CustomerForm()

    customers = Customer.objects.all().order_by('-id')
    query = request.GET.get('q')
    if query:
        customers = customers.filter(name__icontains=query)
    paginator = Paginator(customers, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'form': form,
        'datas': page_obj,
        'today': timezone.localdate(),
    }
    return render(request, './pages/customers/index.html', context)

@login_required
def customer_delete(request, pk):
    customer = Customer.objects.filter(pk=pk).first()
    if customer:
        customer.delete()
        messages.success(request, "Delete is Success")
    else:
        messages.error(request, "Customer is not found")
    return redirect("main:get-customer")

@login_required
def customer_update(request, pk):
    customer_instance = Customer.objects.get(pk=pk)
    if not customer_instance:
        messages.error(request, "Customer not found.")

    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer_instance)
        if form.is_valid():
            form.save()
            if customer_instance:
                messages.success(request, "Customer updated successfully.")
            else:
                messages.error(request, "Something error.")
            return redirect('main:get-customer')
        else:
            messages.error(request, "Please correct the errors in the form.")
    else:
        form = CustomerForm(instance=customer_instance)

    customers = Customer.objects.all().order_by('-id')
    paginator = Paginator(customers, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'form': form,
        'datas': page_obj,
        'today': timezone.localdate(),
    }

    return render(request, 'pages/customers/index.html', context)

@login_required
def get_generate_key(request):
    keys = GenerateKey.objects.all().order_by('-status', '-id')
    query = request.GET.get('q')
    if query:
        keys = keys.filter(customer__name__icontains=query)

    paginator = Paginator(keys, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'keys': page_obj,
        'today': timezone.now(),
    }
    return render(request, './pages/keypages/index.html',context)

@login_required
def generate_key(request):
    if request.method != "POST":
        return redirect("main:get-customer")

    customer_id = request.POST.get('custer_id')
    customer = Customer.objects.filter(pk=customer_id).first()

    if not customer:
        messages.error(request, "Customer not found.")
        return redirect("main:get-customer")
    
    
    for check in customer.key_owner.all():
        if check.status:
            messages.error(request, "Cannot generate key. Customer's subscription has expired.")
            return redirect("main:get-customer")
            
    gen = GenerateKey.objects.create(
        user=request.user,
        customer=customer,
        own_key=encrypt_customer_name(customer),
        start_date=customer.start_date,
        end_date=customer.end_date
    )

    messages.success(request, f"generate is success")
    return redirect("main:get-customer")

@login_required
def generate_key_delete(request, pk):
    keygen = GenerateKey.objects.filter(pk=pk).first()
    if keygen:
        keygen.delete()
        messages.success(request, "Delete is Success")
    else:
        messages.error(request, "Customer is not found")
    return redirect("main:get-generate-key")

@login_required
def key_download(request, pk):
    key_gen = GenerateKey.objects.filter(pk=pk).first()
    if key_gen:
        content = key_gen.own_key

        response = HttpResponse(content, content_type='text/plain')
        response['Content-Disposition'] = f'attachment; filename="{key_gen.customer}.txt"'
        return response
    else:
        return redirect("main:get-generate-key")