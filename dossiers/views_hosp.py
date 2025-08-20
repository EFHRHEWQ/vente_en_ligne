from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models_hosp import Hospitalisation, Chambre
from .forms_hosp import HospitalisationForm
from personnel.models import Personnel

def is_admin(user):
    return user.is_superuser or (hasattr(user, 'personnel') and user.personnel.role == 'admin')

def is_medecin(user):
    return hasattr(user, 'personnel') and user.personnel.role == 'medecin'

@login_required
def liste_hospitalisations(request):
    if is_admin(request.user) or is_medecin(request.user):
        hospitalisations = Hospitalisation.objects.all()
    else:
        hospitalisations = Hospitalisation.objects.filter(patient__user=request.user)
    return render(request, "dossiers/liste_hosp.html", {"hospitalisations": hospitalisations})

@login_required
@user_passes_test(lambda u: is_admin(u) or is_medecin(u))
def ajouter_hospitalisation(request):
    if request.method == "POST":
        form = HospitalisationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("liste_hospitalisations")
    else:
        form = HospitalisationForm()
    return render(request, "dossiers/ajouter_hosp.html", {"form": form})
