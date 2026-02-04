from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    live_link = models.URLField(blank=True, null=True)
    github_link = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Skill(models.Model):
    CATEGORY_CHOICES = [
        ('LANG', 'Programming Languages & Frameworks'),
        ('DEVOPS', 'DevOps & Tools'),
        ('WEB', 'Web & Software Development'),
        ('HARDWARE', 'Hardware & Technical Support'),
        ('OTHER', 'Additional Skills'),
    ]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='OTHER')
    icon_class = models.CharField(max_length=100, help_text="FontAwesome class e.g., 'fa-brands fa-python'")
    proficiency = models.IntegerField(default=0, help_text="Percentage 0-100")

    def __str__(self):
        return self.name

class About(models.Model):
    name = models.CharField(max_length=100, default="John Doe")
    role = models.CharField(max_length=100, default="Full Stack Developer")
    title = models.CharField(max_length=200, default="About Me")
    bio = models.TextField()
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    # resume = models.FileField(upload_to='resume/', blank=True, null=True) # Optional

    def __str__(self):
        return self.title
