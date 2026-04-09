from django import forms
from app1.models import Doctor, Patient, Appointment
class DoctorForm(forms.ModelForm):

    class Meta:
        model = Doctor
        fields = '__all__'

class PatientForm(forms.ModelForm):

    class Meta:
        model = Patient
        fields = '__all__'

class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()

        doctor = cleaned_data.get("doctor")
        patient = cleaned_data.get("patient")
        date = cleaned_data.get("date")
        time = cleaned_data.get("time")

        if doctor and date and time:
            if Appointment.objects.filter(doctor= doctor, date=date, time=time).exclude(pk= self.instance.pk).exists():
                raise forms.ValidationError("Doctor already has appointment at this time")

        if patient and date and time:
            if Appointment.objects.filter(patient= patient,date = date, time=time).exclude(pk = self.instance.pk).exists():
                raise forms.ValidationError("Patient already has appointment at this time")

        return cleaned_data
    