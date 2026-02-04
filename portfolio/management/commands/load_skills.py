from django.core.management.base import BaseCommand
from portfolio.models import Skill

class Command(BaseCommand):
    help = 'Populates the database with initial skills data'

    def handle(self, *args, **kwargs):
        skills_data = [
            # Programming Languages & Frameworks
            {'name': 'Python', 'category': 'LANG', 'icon_class': 'fa-brands fa-python', 'proficiency': 90},
            {'name': 'Django', 'category': 'LANG', 'icon_class': 'fa-solid fa-layer-group', 'proficiency': 85}, # No official FontAwesome brand icon globally free, using generic or python
            {'name': 'JavaScript', 'category': 'LANG', 'icon_class': 'fa-brands fa-js', 'proficiency': 80},
            {'name': 'React', 'category': 'LANG', 'icon_class': 'fa-brands fa-react', 'proficiency': 75},
            {'name': 'JSX', 'category': 'LANG', 'icon_class': 'fa-brands fa-react', 'proficiency': 75},
            {'name': 'PHP', 'category': 'LANG', 'icon_class': 'fa-brands fa-php', 'proficiency': 70},
            {'name': 'HTML', 'category': 'LANG', 'icon_class': 'fa-brands fa-html5', 'proficiency': 95},
            {'name': 'CSS', 'category': 'LANG', 'icon_class': 'fa-brands fa-css3-alt', 'proficiency': 90},
            {'name': 'Lua', 'category': 'LANG', 'icon_class': 'fa-solid fa-moon', 'proficiency': 60}, # Lua no brand icon in free set usually

            # DevOps & Tools
            {'name': 'Docker', 'category': 'DEVOPS', 'icon_class': 'fa-brands fa-docker', 'proficiency': 70},
            {'name': 'Git', 'category': 'DEVOPS', 'icon_class': 'fa-brands fa-git-alt', 'proficiency': 85},

            # Web & Software Development
            {'name': 'Full-Stack Web Development', 'category': 'WEB', 'icon_class': 'fa-solid fa-code', 'proficiency': 85},
            {'name': 'RESTful API Development', 'category': 'WEB', 'icon_class': 'fa-solid fa-network-wired', 'proficiency': 80},
            {'name': 'Frontend UI Design & Integration', 'category': 'WEB', 'icon_class': 'fa-solid fa-paintbrush', 'proficiency': 75},
            {'name': 'Backend System Development', 'category': 'WEB', 'icon_class': 'fa-solid fa-server', 'proficiency': 85},

            # Hardware & Technical Support
            {'name': 'Computer Assembly/Disassembly', 'category': 'HARDWARE', 'icon_class': 'fa-solid fa-screwdriver-wrench', 'proficiency': 90},
            {'name': 'Computer Repair', 'category': 'HARDWARE', 'icon_class': 'fa-solid fa-microchip', 'proficiency': 85},
            {'name': 'Software Installation', 'category': 'HARDWARE', 'icon_class': 'fa-brands fa-windows', 'proficiency': 95},

            # Additional Skills
            {'name': 'Problem Solving & Debugging', 'category': 'OTHER', 'icon_class': 'fa-solid fa-bug', 'proficiency': 90},
            {'name': 'System Analysis & Design', 'category': 'OTHER', 'icon_class': 'fa-solid fa-sitemap', 'proficiency': 80},
            {'name': 'Basic Networking', 'category': 'OTHER', 'icon_class': 'fa-solid fa-wifi', 'proficiency': 75},
        ]

        # Use bulk_create or update_or_create to avoid duplicates but for reset just delete all first
        Skill.objects.all().delete()
        
        for data in skills_data:
            Skill.objects.create(**data)
            
        self.stdout.write(self.style.SUCCESS('Successfully populated skills'))
