from django.db import models
from AccountApp.models import Doctor, Patient
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'

    reason = models.TextField()
    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
    )
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="appointment")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="appointment")

    def clean(self):
        super().clean()
        if not self.appointment_date:
            return
        if self._state.adding:
            date_changed = True
        else:
            old = (
                Appointment.objects.filter(pk=self.pk)
                .values_list("appointment_date", flat=True)
                .first()
            )
            date_changed = old != self.appointment_date
        if date_changed and self.appointment_date <= timezone.now():
            raise ValidationError(
                {"appointment_date": "La date du rendez-vous doit être postérieure à maintenant."}
            )

    class Meta:
        ordering = ["-appointment_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "appointment_date"],
                name="unique_doctor_appointment_date",
                violation_error_message="Ce docteur possède déjà un rendez-vous à cette date",
            )
        ]

    def __str__(self):
        return f"RDV : {self.reason}"