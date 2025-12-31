from django.shortcuts import render
from app.models import Contact
from datetime import datetime
from django.contrib import messages
# Create your views here.
def index(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def service(request):
    return render(request, 'service.html')
def portfolio(request):
    return render(request, 'portfolio.html')
def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        desc = request.POST.get('desc')
        time = datetime.today()
        contact = Contact(name=name, email=email, phone=phone, desc= desc, time=time)
        contact.save()
        messages.success(request, "Your form has been sent")
    return render(request, 'contact.html')