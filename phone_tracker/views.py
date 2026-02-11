from django.shortcuts import render

def home(request):
    return render(request, "home.html")
from accounts.decorators import admin_required
from django.shortcuts import render

@admin_required
def admin_panel(request):
    return render(request, "admin_panel.html")
