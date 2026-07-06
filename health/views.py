from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Service, Service_Customer
def index(request) :
    return render(request, 'index.html')

def service(request) :
    service = Service.objects.all()
    return render(request, 'services.html', {'service' : service})
def blog(request) :
    return render(request, 'blog.html')

def blog_details(request) :
    return render(request, 'blog_details.html')

def about(request) :
    return render(request, 'about.html')
def contact(request) :
    return render(request, 'contact.html')

def service_register(request, service_id) :
    service = get_object_or_404(Service, id= service_id)
    if request.method == "POST" :
        name = request.POST['name']
        phoneno = request.POST['phoneno']
        date = request.POST['date']
        people = request.POST['people']
        message = request.POST['message']
        
        if Service_Customer.objects.filter(phoneno = phoneno).exists() :
            messages.error(request, "Phone no. has already booked a service")
            return redirect('service_register', service_id=service.id)        
        Service_Customer.objects.create(
            name = name,
            phoneno = phoneno,
            date = date,
            people = people,
            service = service,
            message = message
            )
    
        messages.info(request, 'Service booked successfully')
        return redirect('service_register', service_id=service.id)

    else :
        return render(request, 'service_registration.html',  {
    'service': service
})
    
