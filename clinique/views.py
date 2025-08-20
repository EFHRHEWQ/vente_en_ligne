from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum, Q
from patients.models import Patient
from consultations.models import Consultation
from facturation.models import Facture, Paiement
from personnel.models import Personnel
from django.shortcuts import render
from django.utils import timezone
from datetime import timedelta

@login_required
def dashboard(request):
    nb_patients = Patient.objects.count()
    nb_consultations = Consultation.objects.count()
    revenus = Facture.objects.filter(payee=True).aggregate(Sum('montant'))['montant__sum'] or 0
    medecins = Personnel.objects.filter(role='medecin').annotate(nb=Count('consultation')).order_by('-nb')[:5]
    
    today = timezone.now().date()
    week_ago = today - timedelta(days=7)
    month_ago = today - timedelta(days=30)
    paiements = Paiement.objects.all()
    paiements_jour = paiements.filter(date_paiement__date=today).aggregate(Sum('montant'))['montant__sum'] or 0
    paiements_semaine = paiements.filter(date_paiement__date__gte=week_ago).aggregate(Sum('montant'))['montant__sum'] or 0
    paiements_mois = paiements.filter(date_paiement__date__gte=month_ago).aggregate(Sum('montant'))['montant__sum'] or 0
    repartition_modes = paiements.values('mode').annotate(total=Sum('montant')).order_by('-total')
    total_factures = Facture.objects.count()
    factures_reglees = Facture.objects.filter(payee=True).count()
    taux_recouvrement = (factures_reglees / total_factures * 100) if total_factures else 0
    
    return render(request, "dashboard.html", {
        "nb_patients": nb_patients,
        "nb_consultations": nb_consultations,
        "revenus": revenus,
        "medecins": medecins,
        "paiements_jour": paiements_jour,
        "paiements_semaine": paiements_semaine,
        "paiements_mois": paiements_mois,
        "repartition_modes": repartition_modes,
        "taux_recouvrement": taux_recouvrement,
    })
