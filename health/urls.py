from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static
urlpatterns =[
    path('',views.index, name='index'),
    path('service', views.service, name='service'),
    path('blog', views.blog, name='blog'),
    path('blog_details/<int:id>', views.blog_details, name='blog_details'),
    path('contact', views.contact, name='contact'),
    path('about', views.about, name='about'),
    path('service_register/<int:service_id>', views.service_register, name='service_register'),
    path('newsLetter', views.newsLetter, name='newsLetter'),
    ]
urlpatterns = urlpatterns + static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
