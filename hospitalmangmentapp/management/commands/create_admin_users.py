from django.core.management.base import BaseCommand
from django.contrib.auth.models import User

class Command(BaseCommand):
    help = 'Create admin users for the hospital management system'

    def handle(self, *args, **options):
        # Create hospital admin user
        if not User.objects.filter(username='admin').exists():
            admin_user = User.objects.create_user(
                username='admin',
                email='admin@hospital.com',
                password='root',
                first_name='Hospital',
                last_name='Administrator',
                is_staff=True,
                is_superuser=False
            )
            self.stdout.write(
                self.style.SUCCESS('Successfully created hospital admin user (admin/root)')
            )
        else:
            self.stdout.write(
                self.style.WARNING('Hospital admin user already exists')
            )

        # Create superuser
        if not User.objects.filter(username='prudence').exists():
            superuser = User.objects.create_superuser(
                username='prudence',
                email='prudence@hospital.com',
                password='karugi',
                first_name='Prudence',
                last_name='Karugi'
            )
            self.stdout.write(
                self.style.SUCCESS('Successfully created superuser (prudence/karugi)')
            )
        else:
            self.stdout.write(
                self.style.WARNING('Superuser already exists')
            )

        self.stdout.write(
            self.style.SUCCESS('Admin users setup complete!')
        )
