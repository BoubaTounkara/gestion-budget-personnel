from django.db import models
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    username = None  # Nous n'utilisons pas le champ username
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    date_creation = models.DateTimeField(auto_now_add=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = [] # Aucun champ supplémentaire requis pour la création d'un utilisateur

    def save(self, *args, **kwargs):
         # pour hasher le mot de passe avant de sauvegarder
        if self.password and not self.password.startswith('pbkdf2_'):
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.email