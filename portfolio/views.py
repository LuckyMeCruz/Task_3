from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from .models import Project, Skill, About
from .forms import AboutForm, SkillForm, ProjectForm

def home(request):
    projects = Project.objects.all()
    skills = Skill.objects.all().order_by('category')
    about = About.objects.first()
    return render(request, 'portfolio/home.html', {
        'projects': projects, 
        'skills': skills, 
        'about': about
    })

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'portfolio/editor_form.html', {'form': form, 'title': 'Login'})

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def dashboard(request):
    projects = Project.objects.all()
    skills = Skill.objects.all().order_by('category')
    about = About.objects.first()
    return render(request, 'portfolio/dashboard.html', {
        'projects': projects, 
        'skills': skills, 
        'about': about
    })

@login_required
def edit_about(request):
    about = About.objects.first()
    if not about:
        about = About.objects.create(name="Start Editing", role="Developer")
    
    if request.method == 'POST':
        form = AboutForm(request.POST, request.FILES, instance=about)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = AboutForm(instance=about)
    return render(request, 'portfolio/editor_form.html', {'form': form, 'title': 'Edit Profile'})

@login_required
def add_skill(request):
    if request.method == 'POST':
        form = SkillForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = SkillForm()
    return render(request, 'portfolio/editor_form.html', {'form': form, 'title': 'Add Skill'})

@login_required
def edit_skill(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    if request.method == 'POST':
        form = SkillForm(request.POST, instance=skill)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = SkillForm(instance=skill)
    return render(request, 'portfolio/editor_form.html', {'form': form, 'title': 'Edit Skill'})

@login_required
def delete_skill(request, pk):
    skill = get_object_or_404(Skill, pk=pk)
    if request.method == 'POST':
        skill.delete()
        return redirect('dashboard')
    return render(request, 'portfolio/confirm_delete.html', {'item': skill.name})

@login_required
def add_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProjectForm()
    return render(request, 'portfolio/editor_form.html', {'form': form, 'title': 'Add Project'})

@login_required
def edit_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProjectForm(instance=project)
    return render(request, 'portfolio/editor_form.html', {'form': form, 'title': 'Edit Project'})

@login_required
def delete_project(request, pk):
    project = get_object_or_404(Project, pk=pk)
    if request.method == 'POST':
        project.delete()
        return redirect('dashboard')
    return render(request, 'portfolio/confirm_delete.html', {'item': project.title})
