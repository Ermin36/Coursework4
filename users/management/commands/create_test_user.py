from django.core.management import BaseCommand

from users.models import CustomUser

class Command(BaseCommand):
    help = 'create test user'

    def handle(self, *args, **options):
        email = 'test@example.com'
        password = 'test.'

        if CustomUser.objects.filter(email=email).exists():
            self.stdout.write(self.style.WARNING(
                f'Суперпользователь {email} уже существует, пропускаю создание.'
            ))
            return

        user = CustomUser.objects.create_user(email=email, password=password)

        self.stdout.write(self.style.SUCCESS(
            f'Суперпользователь {user.email} создан.'
        ))