from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def login_page(request):
    return render(request, 'login.html')

def about_page(request):
    return render(request, 'about.html')

def contact_page(request):
    return render(request, 'contact.html')
