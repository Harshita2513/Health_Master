from django.contrib import admin
from .models import Service, Service_Customer, Blog, Comment
# Register your models here.
admin.site.register(Service)
admin.site.register(Service_Customer)
admin.site.register(Blog)
admin.site.register(Comment)

