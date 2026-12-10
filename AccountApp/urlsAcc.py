from django.urls import path
from .views import *

urlpatterns = [
    path('home/<str:name>', home, name="homePage"),
    #path('specialities/',listSpecialities,name="listeSpecilities"),
    path('specialities/', ListSpecialityView.as_view(), name="listeSpecialities"),
    path('specialities/create/', AddSpecialityView.as_view(), name="createSpeciality"),
    path('specialities/<int:id>/', detailSpeciality, name="detailSpeciality"),
    path('patients/', ListPatientView.as_view(), name="listePatients"),
]




