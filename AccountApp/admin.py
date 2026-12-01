from django.contrib import admin
from .models import *
from AppointmentApp.models import Appointment

admin.site.register(User)


class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked]

    def get_readonly_fields(self, request, obj=None):
        return ("license_number",) if obj else ()


class PatientPersoClass(admin.ModelAdmin):
    def get_readonly_fields(self, request, obj=None):
        return ("national_id",) if obj else ()


admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Patient, PatientPersoClass)
admin.site.register(Specialty)