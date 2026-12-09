from django.contrib import admin
from .models import Appointment
from django.utils import timezone
from datetime import timedelta
class DateAppointmentFilter(admin.SimpleListFilter):
    title='date de rendez-vous'
    parameter_name='filter'

    def lookups(self, request, model_admin):
        return [('today','Today'),
                ('upcoming','Upcoming'),
                ('week','this week')]
    
    def queryset(self, request, queryset):
        today=timezone.now()
        if self.value()=='today':
            return queryset.filter(appointment_date=today)
        if self.value()=='upcoming':
                    return queryset.filter(appointment_date__gt=today)

        if self.value()=='week':
                    start=today - timedelta(days=today.weekday())
                    end=start + timedelta(days=6)
                    return queryset.filter(appointment_date__range=(start,end))
        return queryset

@admin.action(description="make them confirmed")
def Confirmed_Appointement(model,req,queryset):
    queryset.update(status="CONFIRMED")

@admin.register(Appointment)
class AppointementAdminPers(admin.ModelAdmin):
    actions=[Confirmed_Appointement,]
    list_display = ("reason", "status", "duration_minutes", "appointment_date")
    list_filter = ("status", "appointment_date",DateAppointmentFilter)
    list_editable = ("status",)
    search_fields = ("status", "reason")
    ordering = ("-appointment_date",)
    list_per_page = 2
    fieldsets = (
        ("Description", {
            "fields": ("reason", "status", "prescription")
        }),
        ("Date + Duration", {
            "fields": ("appointment_date", "duration_minutes")
        }),
        ("Patients/Doctors", {
            "fields": ("doctor", "patient")
        }),                                  
        ("Planification", {
            "fields": ("created_at", "updated_at")
        }),
    )
    readonly_fields=("created_at", "updated_at")