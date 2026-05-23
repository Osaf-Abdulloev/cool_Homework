from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class User(AbstractUser):
    age = models.IntegerField(null=True, blank=True)
    phone = models.CharField(max_length=14)
    adress = models.CharField(max_length=50)
    img = models.ImageField(upload_to='users/', null=True, blank=True)
    
    
    def __str__(self):
        return self.username
    


class Emailconf(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    code = models.CharField(max_length=6)
    
    
    def __str__(self):
        return self.user.username
