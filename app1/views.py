from django.shortcuts import render
from app1.models import Doctor,Patient, Appointment
from django.http import JsonResponse
from app1.forms import DoctorForm,PatientForm, AppointmentForm
import json
# Create your views here.
def AddDoctor(request):
    if request.method == "POST":
        data = request.body
        result = json.loads(data)
        form = DoctorForm(result)
        if form.is_valid():
            form.save()

            return JsonResponse({"message": "Doctor details added successfully"})
        else:
            return JsonResponse({"errors":form.errors})
def listDoctor(request):

    if request.method == "GET":

        qs = Doctor.objects.values("name","specialization", "contact")
        collection = {}
        for i,e in enumerate(qs,1):
            collection[i] = e

        return JsonResponse(collection)   
    
def updateDoctor(request):
    if request.method == "POST":

        data = request.body
        result = json.loads(data)
        temp = Doctor.objects.get(name = result["name"])
        form = DoctorForm(result, instance=temp)
        if form.is_valid():
            form.save()

            return JsonResponse({"message": "doctor details updated successfully"})
        else:
            return JsonResponse({"errors": form.errors})
           
def Addpatient(request):
    if request.method == "POST":

        data = request.body
        result = json.loads(data)
        form = PatientForm(result)
        if form.is_valid():
            form.save()
            
            return JsonResponse({"message":"Patient details added successfully"})
        else:

            return JsonResponse({"message":form.errors})

def listpatient(request):
    if request.method == "GET":

        data = Patient.objects.values("name","age","gender","contact")
        collection = {}
        for i,e in enumerate(data):
            collection[i] = e
        return JsonResponse(collection)  

def updatepatient(request):
    if request.method == "POST":

        data = request.body
        result = json.loads(data)
        temp = Patient.objects.get(name=result['name'])

        form = PatientForm(result, instance=temp)
        if form.is_valid():
            form.save()

            return JsonResponse({"message":"Patient details updated successfully"})
        else:
            return JsonResponse({"errors":form.errors})
                         
def appointment_view(request):
    
    if request.method == "POST":
        data = json.loads(request.body)

        doctor = Doctor.objects.get(name=data["doctor"])
        patient = Patient.objects.get(name=data["patient"])
        data["doctor"] = doctor.pk
        data["patient"] = patient.pk

        form = AppointmentForm(data)

        if form.is_valid():
            form.save()
            return JsonResponse({"message": "Appointment added"})
        else:
            return JsonResponse({"errors": form.errors}, status=400)

def listappointment(request):
    if request.method == "GET":
        qs = Appointment.objects.values("doctor","patient","date","time")   

        collection = {}

        for i,e in enumerate(qs):
            collection[i] = e 
        return JsonResponse(collection)     



    
