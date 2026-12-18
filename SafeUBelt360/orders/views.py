from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return HttpResponse("Welcome to SafeUBelt360! A system for tracking and managing safety belt compliance.")


def about(request):
    return HttpResponse("About SafeUBelt360: We help organizations monitor and improve safety belt usage.")


def contact(request):
    html = """
    <h1>Group Members & Contact</h1>
    <ul>
        <li>John Patrick Cayanan - mjpcayanan@tip.edu.ph</li>
        <li>Cyrus Jake Camalla - mcjcamalla@tip.edu.ph</li>
        <li>Kate Russel Adonis - mkradonis@tip.edu.ph</li>
        <li>J Ferson Bolasa - mjfbolasa@tip.edu.ph</li>
    </ul>
    """
    return HttpResponse(html)