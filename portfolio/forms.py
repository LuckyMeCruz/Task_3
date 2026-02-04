from django import forms
from .models import About, Skill, Project

class AboutForm(forms.ModelForm):
    class Meta:
        model = About
        fields = ['name', 'role', 'title', 'bio', 'profile_image']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
        }

class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'category', 'icon_class', 'proficiency']

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'image', 'live_link', 'github_link']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }
