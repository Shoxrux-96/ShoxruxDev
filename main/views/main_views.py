from django.shortcuts import render, redirect
from ..models import Service, Portfolio, Contact, Profile
from django.http import JsonResponse


def home_view(request):
    services = Service.objects.all()
    return render(request, 'index.html', {'services': services})


def contact_submit(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        if name and email and message:
            Contact.objects.create(name=name, email=email, message=message)
            return JsonResponse({"success": True, "message": "Xabaringiz muvaffaqiyatli yuborildi ✅"})
        else:
            return JsonResponse({"success": False, "message": "Iltimos, barcha maydonlarni to‘ldiring ❌"})

    return JsonResponse({"success": False, "message": "Noto‘g‘ri so‘rov turi"})




def portfolio_view(request):
    portfolio = Portfolio.objects.all()
    return render(request, 'portfolio.html', {'portfolio': portfolio})
