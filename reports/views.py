from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from reportlab.pdfgen import canvas

from .forms import ReportForm
from .models import LostPhone


# -----------------------------
# Déclaration d’un téléphone
# -----------------------------
def declare_phone(request):
    if request.method == "POST":
        form = ReportForm(request.POST)
        if form.is_valid():
            obj = form.save()
            return render(request, "reports/success.html", {"code": obj.code_dossier})
    else:
        form = ReportForm()

    return render(request, "reports/declare.html", {"form": form})


# -----------------------------
# Suivi de dossier
# -----------------------------
def suivi_dossier(request):
    code = request.GET.get("code_dossier")
    dossier = None
    erreur = None

    if code:
        try:
            dossier = LostPhone.objects.get(code_dossier=code.upper())
        except LostPhone.DoesNotExist:
            erreur = "Aucun dossier trouvé avec ce code."

    return render(request, "reports/suivi.html", {
        "dossier": dossier,
        "erreur": erreur
    })


# -----------------------------
# Export PDF
# -----------------------------
def export_pdf(request, id):
    dossier = get_object_or_404(LostPhone, id=id)

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="dossier_{dossier.code_dossier}.pdf"'

    p = canvas.Canvas(response)

    p.setFont("Helvetica-Bold", 16)
    p.drawString(100, 800, "Rapport de dossier - PhoneTracker")

    p.setFont("Helvetica", 12)
    y = 760
    lignes = [
        f"Code dossier : {dossier.code_dossier}",
        f"Nom : {dossier.nom}",
        f"Prénom : {dossier.prenom}",
        f"Numéro : {dossier.numero}",
        f"IMEI : {dossier.imei}",
        f"Email : {dossier.email}",
        f"Statut : {dossier.statut}",
    ]

    for ligne in lignes:
        p.drawString(100, y, ligne)
        y -= 20

    p.showPage()
    p.save()

    return response

import os
import qrcode
from django.conf import settings
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.platypus import Table, TableStyle
from reportlab.lib import colors
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from .models import LostPhone


def export_pdf(request, id):
    dossier = get_object_or_404(LostPhone, id=id)

    # Réponse HTTP
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="dossier_{dossier.code_dossier}.pdf"'

    # Canvas PDF
    p = canvas.Canvas(response, pagesize=A4)
    width, height = A4

    # ---------------------------------------------------
    # 1) LOGO
    # ---------------------------------------------------
    logo_path = os.path.join(settings.BASE_DIR, "static", "logo.png")
    if os.path.exists(logo_path):
        p.drawImage(logo_path, 40, height - 120, width=80, height=80)

    # ---------------------------------------------------
    # 2) QR CODE (lien vers suivi du dossier)
    # ---------------------------------------------------
    qr_data = f"http://127.0.0.1:8000/reports/suivi/?code_dossier={dossier.code_dossier}"
    qr_img = qrcode.make(qr_data)

    qr_path = os.path.join(settings.BASE_DIR, f"temp_qr_{dossier.id}.png")
    qr_img.save(qr_path)

    p.drawImage(qr_path, width - 160, height - 160, width=100, height=100)

    # On supprime le fichier temporaire
    os.remove(qr_path)

    # ---------------------------------------------------
    # 3) TITRE
    # ---------------------------------------------------
    p.setFont("Helvetica-Bold", 18)
    p.drawString(150, height - 80, "Rapport de dossier - PhoneTracker")

    # ---------------------------------------------------
    # 4) TABLEAU DES INFORMATIONS
    # ---------------------------------------------------
    data = [
        ["Champ", "Valeur"],
        ["Code dossier", dossier.code_dossier],
        ["Nom", dossier.nom],
        ["Prénom", dossier.prenom],
        ["Numéro", dossier.numero],
        ["IMEI", dossier.imei],
        ["Email", dossier.email],
        ["Statut", dossier.statut],
    ]

    table = Table(data, colWidths=[120, 350])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))

    # Position du tableau
    table.wrapOn(p, 50, height - 300)
    table.drawOn(p, 50, height - 350)

    # Finalisation
    p.showPage()
    p.save()

    return response
