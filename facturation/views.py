from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Facture, Paiement
from .forms import FactureForm, PaiementForm
import csv
from django.http import HttpResponse
from django.template.loader import render_to_string
import weasyprint
from django.db.models import Sum

def is_secretaire(user):
    return hasattr(user, 'personnel') and user.personnel.role == 'secretaire'

def is_admin(user):
    return user.is_superuser or (hasattr(user, 'personnel') and user.personnel.role == 'admin')

@login_required
def liste_factures(request):
    if is_admin(request.user) or is_secretaire(request.user):
        factures = Facture.objects.all()
    else:
        factures = Facture.objects.none()
    return render(request, "facturation/liste.html", {"factures": factures})

@login_required
@user_passes_test(lambda u: is_admin(u) or is_secretaire(u))
def ajouter_facture(request):
    if request.method == "POST":
        form = FactureForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("liste_factures")
    else:
        form = FactureForm()
    return render(request, "facturation/ajouter.html", {"form": form})

@login_required
@user_passes_test(lambda u: is_admin(u) or is_secretaire(u))
def modifier_facture(request, pk):
    facture = get_object_or_404(Facture, pk=pk)
    if request.method == "POST":
        form = FactureForm(request.POST, instance=facture)
        if form.is_valid():
            form.save()
            return redirect("liste_factures")
    else:
        form = FactureForm(instance=facture)
    return render(request, "facturation/modifier.html", {"form": form, "facture": facture})

@login_required
@user_passes_test(is_admin)
def supprimer_facture(request, pk):
    facture = get_object_or_404(Facture, pk=pk)
    if request.method == "POST":
        facture.delete()
        return redirect("liste_factures")
    return render(request, "facturation/supprimer.html", {"facture": facture})

@login_required
@user_passes_test(lambda u: is_admin(u) or is_secretaire(u))
def ajouter_paiement(request, facture_id):
    facture = get_object_or_404(Facture, pk=facture_id)
    if request.method == "POST":
        form = PaiementForm(request.POST)
        if form.is_valid():
            paiement = form.save(commit=False)
            paiement.facture = facture
            paiement.save()
            # Recalcule le montant restant total après tous les paiements
            total_paye = sum(p.montant for p in facture.paiements.all())
            facture.montant_restant = max(facture.montant - total_paye, 0)
            facture.payee = facture.montant_restant == 0
            facture.save()
            return redirect("liste_factures")
    else:
        form = PaiementForm()
    return render(request, "facturation/ajouter_paiement.html", {"form": form, "facture": facture})

@login_required
def historique_paiements(request, patient_id):
    paiements = Paiement.objects.filter(facture__patient_id=patient_id).order_by('-date_paiement')
    return render(request, "facturation/historique_paiements.html", {"paiements": paiements})

@login_required
def export_factures_excel(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="factures.csv"'
    writer = csv.writer(response)
    writer.writerow(['ID', 'Patient', 'Montant', 'Payée', 'Mode', 'Date', 'Echéancier', 'Assurance', 'Patient', 'Reste'])
    for facture in Facture.objects.all():
        writer.writerow([
            facture.id,
            str(facture.patient),
            facture.montant,
            'Oui' if facture.payee else 'Non',
            facture.get_mode_paiement_display(),
            facture.date_emission.strftime('%d/%m/%Y %H:%M'),
            'Oui' if facture.echeancier else 'Non',
            facture.assurance_part,
            facture.patient_part,
            facture.montant_restant
        ])
    return response

@login_required
def export_recu_pdf(request, paiement_id):
    paiement = Paiement.objects.get(pk=paiement_id)
    html_string = render_to_string('facturation/recu_pdf.html', {'paiement': paiement})
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="recu_{paiement.id}.pdf"'
    weasyprint.HTML(string=html_string).write_pdf(response)
    return response

@login_required
def export_rapport_financier_pdf(request):
    factures = Facture.objects.all()
    paiements = Paiement.objects.all()
    total_recu = paiements.aggregate(Sum('montant'))['montant__sum'] or 0
    total_factures = factures.aggregate(Sum('montant'))['montant__sum'] or 0
    html_string = render_to_string('facturation/rapport_pdf.html', {
        'factures': factures,
        'paiements': paiements,
        'total_recu': total_recu,
        'total_factures': total_factures,
    })
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="rapport_financier.pdf"'
    weasyprint.HTML(string=html_string).write_pdf(response)
    return response
