from django.contrib import admin
from .models import *
from AppointmentApp.models import Appointment
from django.contrib.auth.admin import UserAdmin

#admin.site.register(User)
@admin.register(User)
class UsrAdminPerso(UserAdmin):
    add_fieldsets=UserAdmin.add_fieldsets + (
        ('Informations',{
            'fields':('email','first_name','last_name')
        }),
    )

class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked]
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)
admin.site.register(Doctor, DoctorPersoClass)
    
class PatientPersoClass(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
            if not change:
                obj.set_password(obj.password)
            return super().save_model(request, obj, form, change)



admin.site.register(Patient, PatientPersoClass)
admin.site.register(Specialty)