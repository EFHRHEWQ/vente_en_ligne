from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Patient
from .forms import PatientForm
from django.http import HttpResponse
from django.template.loader import render_to_string
import weasyprint

@login_required
def liste_patients(request):
    patients = Patient.objects.all()
    return render(request, "patients/liste.html", {"patients": patients})

@login_required
def ajouter_patient(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("liste_patients")
    else:
        form = PatientForm()
    return render(request, "patients/ajouter.html", {"form": form})

@login_required
def modifier_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            return redirect("liste_patients")
    else:
        form = PatientForm(instance=patient)
    return render(request, "patients/modifier.html", {"form": form, "patient": patient})

@login_required
def supprimer_patient(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        patient.delete()
        return redirect("liste_patients")
    return render(request, "patients/supprimer.html", {"patient": patient})

@login_required
def export_patients_pdf(request):
    patients = Patient.objects.all()
    html_string = render_to_string('patients/export_pdf.html', {'patients': patients})
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="patients.pdf"'
    weasyprint.HTML(string=html_string).write_pdf(response)
    return response
