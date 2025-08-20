from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.contrib.auth import login
from .models import Personnel
from .forms import PersonnelForm, UserForm, RegistrationForm

def is_admin(user):
    return user.is_superuser or hasattr(user, 'personnel') and user.personnel.role == 'admin'

@login_required
@user_passes_test(is_admin)
def liste_personnel(request):
    personnels = Personnel.objects.all()
    return render(request, "personnel/liste.html", {"personnels": personnels})

@login_required
@user_passes_test(is_admin)
def ajouter_personnel(request):
    if request.method == "POST":
        user_form = UserForm(request.POST)
        personnel_form = PersonnelForm(request.POST)
        if user_form.is_valid() and personnel_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user.password)
            user.save()
            personnel = personnel_form.save(commit=False)
            personnel.user = user
            personnel.save()
            return redirect("liste_personnel")
    else:
        user_form = UserForm()
        personnel_form = PersonnelForm()
    return render(request, "personnel/ajouter.html", {"user_form": user_form, "personnel_form": personnel_form})

@login_required
@user_passes_test(is_admin)
def modifier_personnel(request, pk):
    personnel = get_object_or_404(Personnel, pk=pk)
    user = personnel.user
    if request.method == "POST":
        user_form = UserForm(request.POST, instance=user)
        personnel_form = PersonnelForm(request.POST, instance=personnel)
        if user_form.is_valid() and personnel_form.is_valid():
            user_form.save()
            personnel_form.save()
            return redirect("liste_personnel")
    else:
        user_form = UserForm(instance=user)
        personnel_form = PersonnelForm(instance=personnel)
    return render(request, "personnel/modifier.html", {"user_form": user_form, "personnel_form": personnel_form, "personnel": personnel})

@login_required
@user_passes_test(is_admin)
def supprimer_personnel(request, pk):
    personnel = get_object_or_404(Personnel, pk=pk)
    if request.method == "POST":
        personnel.user.delete()
        personnel.delete()
        return redirect("liste_personnel")
    return render(request, "personnel/supprimer.html", {"personnel": personnel})

def inscription(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            Personnel.objects.create(
                user=user,
                nom=user.username,
                prenom="",
                role=form.cleaned_data['role']
            )
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegistrationForm()
    return render(request, "registration.html", {"form": form})
