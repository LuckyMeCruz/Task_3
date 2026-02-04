from django.core.management.base import BaseCommand
from portfolio.models import Project

class Command(BaseCommand):
    help = 'Populates the database with GitHub projects'

    def handle(self, *args, **kwargs):
        projects_data = [
            {
                'title': 'BioVault-LATEST',
                'description': 'Latest version of the BioVault biometric system.',
                'github_link': 'https://github.com/LuckyMeCruz/BioVault-LATEST',
                'image': None 
            },
            {
                'title': 'TombitsFighter',
                'description': 'A fighting game project.',
                'github_link': 'https://github.com/LuckyMeCruz/TombitsFighter',
                'image': None
            },
            {
                'title': 'BioVault',
                'description': 'Biometric authentication system project.',
                'github_link': 'https://github.com/LuckyMeCruz/BioVault',
                'image': None
            },
            {
                'title': 'Portfolio',
                'description': 'Personal Portfolio website built with Django.',
                'github_link': 'https://github.com/LuckyMeCruz/Portfolio',
                'image': None
            },
            {
                'title': 'Task_3-CRUD-',
                'description': 'CRUD Application task.',
                'github_link': 'https://github.com/LuckyMeCruz/Task_3-CRUD-',
                'image': None
            },
            {
                'title': 'Task_2',
                'description': 'Programming task repository.',
                'github_link': 'https://github.com/LuckyMeCruz/Task_2',
                'image': None
            },
        ]

        # Clear existing projects (optional, but good for idempotent runs during dev)
        # Project.objects.all().delete() 
        
        for data in projects_data:
            Project.objects.get_or_create(
                title=data['title'],
                defaults={
                    'description': data['description'],
                    'github_link': data['github_link']
                }
            )
            
        self.stdout.write(self.style.SUCCESS('Successfully populated projects'))
