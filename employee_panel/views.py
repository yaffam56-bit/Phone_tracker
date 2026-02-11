from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from accounts.utils import is_employee
from reports.models import LostPhone

@user_passes_test(is_employee)
def employee_dashboard(request):
    dossiers = LostPhone.objects.filter(statut="en_attente").order_by("-id")
    return render(request, "employee_panel/dashboard.html", {"dossiers": dossiers})

@user_passes_test(is_employee)
def valider_dossier(request, id):
    dossier = get_object_or_404(LostPhone, id=id)
    dossier.statut = "valide"
    dossier.save()
    return redirect("employee_dashboard")
