# from unicodedata import name
from django.db import models
from django.utils.timezone import now

class Service(models.Model) :
    title = models.CharField(max_length=50)
    desc = models.TextField()

class Service_Customer(models.Model):
    name = models.CharField(max_length=50)
    phoneno = models.CharField(max_length=11)
    date = models.DateField(default=now)
    people = models.IntegerField(default=1)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    message = models.TextField(default=None)