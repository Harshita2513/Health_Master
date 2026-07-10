from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Service, Service_Customer, Blog, Comment, NewsLetter
def index(request) :
    blogs = Blog.objects.all()[:3] 
    service = Service.objects.all()[:3]
    print(blogs)
    return render(request, 'index.html', {'blogs' : blogs, 'service' : service})

def service(request) :
    service = Service.objects.all()
    return render(request, 'services.html', {'service' : service})
def blog(request) :
    blogg = Blog.objects.all()
    return render(request, 'blog.html', {'blog' : blogg})

def blog_details(request, id):
    blog = get_object_or_404(Blog, id=id)

    if request.method == "POST":
        Comment.objects.create(
            blog=blog,
            name=request.POST['name'],
            email=request.POST['email'],
            website=request.POST['website'],
            comment=request.POST['comment'],
        )

        messages.success(request, "Comment added successfully.")
        return redirect('blog_details', id=id)

    comments = Comment.objects.filter(blog=blog).order_by('-time')

    return render(request, "blog_details.html", {
        "blogs": blog,
        "comment": comments,
    })
def about(request) :
    blogs = Blog.objects.all()[:3] 
    return render(request, 'about.html', {'blogs' : blogs })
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
 
def newsLetter(request) :
    letter = NewsLetter.objects.all()
    if request.method == "POST" :
        email = request.POST['EMAIL']
        next_url = request.POST.get("next", "/")

        if NewsLetter.objects.filter(email = email).exists() :
            messages.error(request, "Email already subscribed")
            # return render(request, 'index.html')
            return redirect(next_url)
        NewsLetter.objects.create( email = email )
        messages.info(request, "Email Subscribed :)")
        return redirect(next_url)
    else :
        return render(request, 'index.html')