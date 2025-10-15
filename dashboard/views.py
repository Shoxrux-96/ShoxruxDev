from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from main.models import Service, Portfolio, Contact, Profile
from main.forms import ServiceForm, PortfolioForm, ProfileForm
from django.contrib import messages


def admin_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('dashboard_home')
        else:
            return render(request, 'dashboard/login.html', {'error': 'Login yoki parol noto‘g‘ri'})
    return render(request, 'dashboard/login.html')


@login_required(login_url='/dashboard/login/')
def dashboard_home(request):
    return render(request, 'dashboard/dashboard.html')


@login_required(login_url='/dashboard/login/')
def admin_logout(request):
    logout(request)
    return redirect('admin_login')

# ---------- SERVICE CRUD ----------
@login_required(login_url='/dashboard/login/')
def service_view(request):
    services = Service.objects.all().order_by('-created_at')
    return render(request, 'dashboard/service_list.html', {'services': services})


@login_required(login_url='/dashboard/login/')
def service_add(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Xizmat qo‘shildi ✅")
            return redirect('service_list')
    else:
        form = ServiceForm()
    return render(request, 'dashboard/service_form.html', {'form': form})


@login_required(login_url='/dashboard/login/')
def service_edit(request, pk):
    service = get_object_or_404(Service, pk=pk)
    if request.method == 'POST':
        form = ServiceForm(request.POST, request.FILES, instance=service)
        if form.is_valid():
            form.save()
            messages.success(request, "Xizmat yangilandi ✏️")
            return redirect('service_list')
    else:
        form = ServiceForm(instance=service)
    return render(request, 'dashboard/service_form.html', {'form': form})


@login_required(login_url='/dashboard/login/')
def service_delete(request, pk):
    service = get_object_or_404(Service, pk=pk)
    service.delete()
    messages.warning(request, "Xizmat o‘chirildi 🗑️")
    return redirect('service_list')


# ---------- PORTFOLIO CRUD ----------
@login_required(login_url='/dashboard/login/')
def portfolio_view(request):
    portfolios = Portfolio.objects.all().order_by('-created_at')
    return render(request, 'dashboard/portfolio_list.html', {'portfolios': portfolios})


@login_required(login_url='/dashboard/login/')
def portfolio_add(request):
    if request.method == 'POST':
        form = PortfolioForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Portfolio qo‘shildi ✅")
            return redirect('portfolio_list')
    else:
        form = PortfolioForm()
    return render(request, 'dashboard/portfolio_form.html', {'form': form})


@login_required(login_url='/dashboard/login/')
def portfolio_edit(request, pk):
    portfolio = get_object_or_404(Portfolio, pk=pk)
    if request.method == 'POST':
        form = PortfolioForm(request.POST, request.FILES, instance=portfolio)
        if form.is_valid():
            form.save()
            messages.success(request, "Portfolio yangilandi ✏️")
            return redirect('portfolio_list')
    else:
        form = PortfolioForm(instance=portfolio)
    return render(request, 'dashboard/portfolio_form.html', {'form': form})


@login_required(login_url='/dashboard/login/')
def portfolio_delete(request, pk):
    portfolio = get_object_or_404(Portfolio, pk=pk)
    portfolio.delete()
    messages.warning(request, "Portfolio o‘chirildi 🗑️")
    return redirect('/dashboard/portfolio_list')


# ---------- CONTACT----------
@login_required(login_url='/dashboard/login/')
def contact_view(request):
    contacts = Contact.objects.all()
    return render(request, 'dashboard/contact_list.html', {'contacts': contacts})

@login_required(login_url='/dashboard/login/')
def contact_delete(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    contact.delete()
    messages.success(request, "Xabar muvaffaqiyatli o‘chirildi ✅")
    return redirect('contact_view')

# ---------- PROFILE ----------
@login_required(login_url='/dashboard/login/')
def profile_view(request):
    # Faqat bitta admin profili chiqsin
    profile = Profile.objects.first()  # yoki kerak bo‘lsa request.user bilan bog‘langan profilni ol
    return render(request, 'dashboard/profile_list.html', {'profile': profile})


@login_required(login_url='/dashboard/login/')
def profile_edit(request, pk):
    profile = get_object_or_404(Profile, pk=pk)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil muvaffaqiyatli yangilandi ✅")
            return redirect('profile_view')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'dashboard/profile_form.html', {'form': form})