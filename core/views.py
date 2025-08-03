from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    context = {'name':'Bharath',
               'skills':['python','AI','react','django']}
    return render(request, 'home.html',context)

def about(request):
    return render(request, 'about.html')

