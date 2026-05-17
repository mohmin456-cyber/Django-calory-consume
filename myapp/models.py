from django.db import models
from django.contrib.auth.models import AbstractUser


class UserModel(AbstractUser):

    def __str__(self):
        return self.username
    

class ProfileUpdateModel(models.Model):

    GENDER = [
        ('Male', 'Male')
        ('Female', 'Female')
    ]

    user = models.OneToOneField(UserModel, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    gender = models.CharField(choices=GENDER)
    height = models.FloatField()
    weight = models.FloatField()
    password = models.CharField(max_length=150)


class CaloryModel(models.Model):

    user = models.ForeignKey(UserModel, on_delete=models.CASCADE)
    item = models.CharField(max_length=150)
    calory = models.FloatField()