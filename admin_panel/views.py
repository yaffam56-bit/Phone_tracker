from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q, Count
from django.contrib.auth.decorators import user_passes_test
from accounts.utils import is_admin
from reports.models import LostPhone
import json

@user_passes_test(is_admin)
def admin_dashboard(request):
    query = request.GET.get("q")
    statut_filter = request.GET.get("statut")
    date_start = request.GET.get("start")
    date_end = request.GET.get("end")

    dossiers = LostPhone.objects.all().order_by("-id")

    if query:
        dossiers = dossiers.filter(
            Q(nom__icontains=query) |
            Q(prenom__icontains=query) |
            Q(numero__icontains=query) |
            Q(imei__icontains=query) |
            Q(code_dossier__icontains=query)
        )

    if statut_filter:
        dossiers = dossiers.filter(statut=statut_filter)

    if date_start:
        dossiers = dossiers.filter(created_at__gte=date_start)

    if date_end:
        dossiers = dossiers.filter(created_at__lte=date_end)

    stats = LostPhone.objects.values("statut").annotate(total=Count("id"))
    labels = [s["statut"] for s in stats]
    data = [s["total"] for s in stats]

    return render(request, "admin_panel/dashboard.html", {
        "dossiers": dossiers,
        "query": query,
        "labels": json.dumps(labels),
        "data": json.dumps(data),
    })


@user_passes_test(is_admin)
def valider_employe(request, id):
    dossier = get_object_or_404(LostPhone, id=id)
    dossier.statut = "valide"
    dossier.save()
    return redirect("admin_dashboard")


@user_passes_test(is_admin)
def transmettre_police(request, id):
    dossier = get_object_or_404(LostPhone, id=id)
    dossier.statut = "en_cours"
    dossier.save()
    return redirect("admin_dashboard")


@user_passes_test(is_admin)
def marquer_traite(request, id):
    dossier = get_object_or_404(LostPhone, id=id)
    dossier.statut = "traite"
    dossier.save()
    return redirect("admin_dashboard")


@user_passes_test(is_admin)
def stats_dashboard(request):
    stats = LostPhone.objects.values("statut").annotate(total=Count("id"))
    labels = [s["statut"] for s in stats]
    data = [s["total"] for s in stats]

    return render(request, "admin_panel/stats.html", {
        "labels": json.dumps(labels),
        "data": json.dumps(data),
    })
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)  # Création de la session

            next_url = request.GET.get("next", "/")
            return redirect(next_url)
    else:
        form = AuthenticationForm()

    return render(request, "login.html", {"form": form})
