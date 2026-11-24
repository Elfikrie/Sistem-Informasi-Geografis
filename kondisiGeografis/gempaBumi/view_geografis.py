from django.shortcuts import render
from django.http import HttpResponse

def gempaSatu(request):
    return render (request, 'gempabumi/welcome.html')