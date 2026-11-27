from django.shortcuts import render

from .models import Project


def home(request):
    projects = Project.objects.filter(is_published=True)
    return render(request, 'index.html', {'name': 'home', 'projects': projects})
