from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models_rdv import RendezVous
from .forms_rdv import RendezVousForm
from personnel.models import Personnel

def is_secretaire(user):
    return hasattr(user, 'personnel') and user.personnel.role == 'secretaire'

def is_admin(user):
    return user.is_superuser or (hasattr(user, 'personnel') and user.personnel.role == 'admin')

@login_required
def liste_rendezvous(request):
    if is_admin(request.user) or is_secretaire(request.user):
        rdvs = RendezVous.objects.all()
    else:
        rdvs = RendezVous.objects.filter(patient__user=request.user)
    return render(request, "consultations/liste_rdv.html", {"rdvs": rdvs})

@login_required
@user_passes_test(lambda u: is_admin(u) or is_secretaire(u))
def ajouter_rendezvous(request):
    if request.method == "POST":
        form = RendezVousForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("liste_rendezvous")
    else:
        form = RendezVousForm()
    return render(request, "consultations/ajouter_rdv.html", {"form": form})

@login_required
@user_passes_test(lambda u: is_admin(u) or is_secretaire(u))
def attribuer_medecin(request, pk):
    rdv = get_object_or_404(RendezVous, pk=pk)
    if request.method == "POST":
        medecin_id = request.POST.get('medecin')
        if medecin_id:
            rdv.medecin = Personnel.objects.get(pk=medecin_id)
            rdv.statut = 'confirme'
            rdv.save()
            return redirect("liste_rendezvous")
    medecins = Personnel.objects.filter(role='medecin')
    return render(request, "consultations/attribuer_medecin.html", {"rdv": rdv, "medecins": medecins})
