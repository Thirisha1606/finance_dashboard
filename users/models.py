from django.db import models

class User(models.Model):

    ROLE_CHOICES = [
        ('viewer','Viewer'),
        ('analyst','Analyst'),
        ('admin','Admin')
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name