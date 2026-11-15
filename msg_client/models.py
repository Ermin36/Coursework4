from django.db import models

from users.models import CustomUser


# Create your models here.
class Message(models.Model):
    topic = models.CharField(max_length=200)
    description = models.TextField()
    created_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    def __str__(self):
        return self.topic

    class Meta:
        verbose_name = "Сообщение"
        verbose_name_plural = "Сообщения"
        permissions = [
            ('view_all_messages', 'Просматривать все сообщения')
        ]


class Client(models.Model):
    email = models.EmailField(max_length=200)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100, null=True, blank=True)
    comment = models.TextField()
    created_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE)


    def __str__(self):
        return self.email

    class Meta:
        verbose_name = "Клиент"
        verbose_name_plural = "Клиенты"
        permissions = [
            ('view_all_clients', 'Просматривать всех клиентов'),
        ]
