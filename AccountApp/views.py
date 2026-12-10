from django.shortcuts import render
from django.http import HttpResponse, Http404
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from .models import Specialty, Patient


def home(req, name):
    return HttpResponse(f"hello {name}!!")


class ListSpecialityView(ListView):
    model = Specialty
    template_name = "accounts/liste.html"
    context_object_name = "specialities"


class AddSpecialityView(CreateView):
    model = Specialty
    template_name = "accounts/form.html"
    fields = ["name"]
    success_url = reverse_lazy("listeSpecialities")

class ListPatientView(ListView):
    model = Patient
    template_name = "accounts/liste_patients.html"
    context_object_name = "patients"


def detailSpeciality(req, id):
    try:
        specialty = Specialty.objects.get(pk=id)
        list_doc = specialty.doctors.all()
    except Specialty.DoesNotExist:
        raise Http404("Specialty doesn't exist")
    return render(req, "accounts/detail_speciality.html", {
        "spec": specialty,
        "doctors": list_doc,
    })

