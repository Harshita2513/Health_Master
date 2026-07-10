# from unicodedata import name
from django.db import models
from django.utils.timezone import now

class Service(models.Model) :
    title = models.CharField(max_length=50)
    desc = models.TextField()
    def __str__(self):
        return self.title

class Service_Customer(models.Model):
    name = models.CharField(max_length=50)
    phoneno = models.CharField(max_length=11)
    date = models.DateField(default=now())
    people = models.IntegerField(default=1)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    message = models.TextField(default=None)
    def __str__(self):
        return self.name

class Blog(models.Model) :
    title = models.CharField(max_length=100)
    desc = models.TextField()
    date = models.DateField(default=now())
    content_type = models.CharField(max_length=50)
    image = models.ImageField(upload_to='blog')
    article = models.TextField()
    notes = models.TextField()
    def __str__(self):
        return self.title

class Comment(models.Model) :
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE,
    related_name='comments',
    null=True,
    blank=True)
    name = models.CharField(max_length=50)
    email = models.EmailField()
    website = models.TextField(default=None)
    comment = models.TextField()
    time = models.DateTimeField(default=now())

    def __str__(self):
        return self.name
    
class NewsLetter(models.Model) :
    email = models.EmailField()
    def __str__(self):
        return self.email