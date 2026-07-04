from django.shortcuts import render

def index(request) :
    return render(request, 'index.html')

def service(request) :
    return render(request, 'services.html')
def blog(request) :
    return render(request, 'blog.html')

def blog_details(request) :
    return render(request, 'blog_details.html')

def about(request) :
    return render(request, 'about.html')
def contact(request) :
    return render(request, 'contact.html')
