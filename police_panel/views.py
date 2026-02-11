from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from accounts.utils import is_police
from reports.models import LostPhone

@user_passes_test(is_police)
def police_dashboard(request):
    dossiers = LostPhone.objects.filter(statut="en_cours").order_by("-id")
    return render(request, "police_panel/dashboard.html", {"dossiers": dossiers})

@user_passes_test(is_police)
def marquer_traite(request, id):
    dossier = get_object_or_404(LostPhone, id=id)
    dossier.statut = "traite"
    dossier.save()
    return redirect("police_dashboard")
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from accounts.utils import is_police
from reports.models import LostPhone

@user_passes_test(is_police)
def police_dashboard(request):
    dossiers = LostPhone.objects.filter(statut="en_cours").order_by("-id")
    return render(request, "police_panel/dashboard.html", {"dossiers": dossiers})

@user_passes_test(is_police)
def valider_police(request, id):
    dossier = get_object_or_404(LostPhone, id=id)
    dossier.statut = "traite"
    dossier.save()
    return redirect("police_dashboard")

@user_passes_test(is_police)
def police_traite(request, id):
    dossier = get_object_or_404(LostPhone, id=id)
    dossier.statut = "traite"
    dossier.save()
    return redirect("police_dashboard")
