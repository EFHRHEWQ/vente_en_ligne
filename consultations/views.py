from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Consultation
from .forms import ConsultationForm

def is_medecin(user):
    return hasattr(user, 'personnel') and user.personnel.role == 'medecin'

def is_admin(user):
    return user.is_superuser or (hasattr(user, 'personnel') and user.personnel.role == 'admin')

@login_required
def liste_consultations(request):
    if is_admin(request.user):
        consultations = Consultation.objects.all()
    elif is_medecin(request.user):
        consultations = Consultation.objects.filter(medecin=request.user.personnel)
    else:
        consultations = Consultation.objects.none()
    return render(request, "consultations/liste.html", {"consultations": consultations})

@login_required
@user_passes_test(lambda u: is_admin(u) or is_medecin(u))
def ajouter_consultation(request):
    if request.method == "POST":
        form = ConsultationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("liste_consultations")
    else:
        form = ConsultationForm()
    return render(request, "consultations/ajouter.html", {"form": form})

@login_required
@user_passes_test(lambda u: is_admin(u) or is_medecin(u))
def modifier_consultation(request, pk):
    consultation = get_object_or_404(Consultation, pk=pk)
    if request.method == "POST":
        form = ConsultationForm(request.POST, instance=consultation)
        if form.is_valid():
            form.save()
            return redirect("liste_consultations")
    else:
        form = ConsultationForm(instance=consultation)
    return render(request, "consultations/modifier.html", {"form": form, "consultation": consultation})

@login_required
@user_passes_test(is_admin)
def supprimer_consultation(request, pk):
    consultation = get_object_or_404(Consultation, pk=pk)
    if request.method == "POST":
        consultation.delete()
        return redirect("liste_consultations")
    return render(request, "consultations/supprimer.html", {"consultation": consultation})
