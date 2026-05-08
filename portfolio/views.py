from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .models import Project


def home(request):
    featured_projects = Project.objects.all()[:3]
    return render(request, 'portfolio/home.html', {'featured_projects': featured_projects})


def about(request):
    return render(request, 'portfolio/about.html')


def project_list(request):
    projects = Project.objects.all()
    return render(request, 'portfolio/project_list.html', {'projects': projects})


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, 'portfolio/project_detail.html', {'project': project})


def skills(request):
    skill_groups = [
        {
            'title': 'AI and Automation',
            'items': ['Prompt engineering', 'Chatbot design', 'n8n workflows', 'Google AI Studio', 'AI workflow documentation'],
        },
        {
            'title': 'Data and Analytics',
            'items': ['Python', 'SQL and T-SQL', 'Excel', 'Data visualization', 'Business analysis'],
        },
        {
            'title': 'Business Systems',
            'items': ['Microsoft Excel certified', 'ERP exposure', 'Supplier management', 'Production planning', 'Purchasing analytics'],
        },
        {
            'title': 'Professional Skills',
            'items': ['Academic coaching', 'Teaching assistance', 'Leadership', 'Event planning', 'Business communication'],
        },
        {
            'title': 'Web Development',
            'items': ['Django', 'HTML', 'CSS', 'SQLite', 'GitHub'],
        },
    ]
    return render(request, 'portfolio/skills.html', {'skill_groups': skill_groups})


def resume(request):
    return render(request, 'portfolio/resume.html')


def contact(request):
    if request.method == 'POST':
        messages.success(request, 'Thanks for reaching out. This demo form is ready to connect to email delivery.')
        return redirect('contact')
    return render(request, 'portfolio/contact.html')

# Create your views here.
