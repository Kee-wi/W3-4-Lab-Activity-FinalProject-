from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to SafeUBelt360! A system for tracking and managing safety belt compliance.")

def about(request):
    return HttpResponse("About SafeUBelt360: We help organizations monitor and improve safety belt usage.")