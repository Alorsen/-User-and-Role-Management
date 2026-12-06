from django.db import models

class User(models.Model):
    class Role(models.TextChoices):
        USER = ('user', 'User')
        ADMIN = ('admin' , 'Admin')

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    role = models.CharField(choices=Role.choices, default=Role.USER)

    def __str__(self) -> str:
        return f'{self.first_name} {self.last_name}'