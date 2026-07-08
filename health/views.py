from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Service, Service_Customer, Blog, Comment
def index(request) :
    return render(request, 'index.html')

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
    
# def about_blog(request) :
#     blogg = Blog.objects.all()
#     return render(request, 'blog.html', {'blog' : blogg})

# def comment(request) :
    # if request.method == 'POST' :
    #     name = request.POST['name']
    #     email = request.POST['email']
    #     website = request.POST['website']
    #     comment = request.POST['comment']

    #     comments = Comment.objects.create(
    #         name = name,
    #         email = email,
    #         website = website,
    #         comment = comment
    #     )
    #     messages.success(request, "Comment added")

# def blog_details(request) :
#     return redirect('')
# else :
""" The main problem is your flow. Right now you have **two different views**:

* `/blog_details` → displays the blog page.
* `/comment` → displays comments.

When you submit the form:

```html
<form action="comment" method="post">
```

the browser sends the POST request to `/comment`, **not** `/blog_details`.

Then your `comment()` view renders `blog_details.html`, so the URL becomes `/comment`. That's why you only see the comments there.

## Correct way (Django best practice)

You **don't need a separate `comment` view**.

Handle both GET and POST inside `blog_details`.

### views.py

```python
from django.shortcuts import render, redirect
from .models import Comment

def blog_details(request):

    if request.method == "POST":
        Comment.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            website=request.POST['website'],
            comment=request.POST['comment']
        )

        messages.success(request, "Comment added successfully.")

        # Prevent duplicate submission
        return redirect('blog_details')

    comments = Comment.objects.all()

    return render(request, "blog_details.html", {
        "comment": comments
    })
```

---

### Change the form

Instead of

```html
<form action="comment" method="post">
```

write

```html
<form action="{% url 'blog_details' %}" method="post">
```

or simply

```html
<form method="post">
```

because the form is already on `blog_details`.

---

### urls.py

You can completely remove

```python
path('comment', views.comment, name='comment'),
```

You don't need it anymore.

---

## Your template loop is okay

```django
{% for comment in comment %}
```

although I would rename it to avoid confusion.

Instead use

```python
return render(request, "blog_details.html", {
    "comments": comments
})
```

Then in HTML

```django
{% for comment in comments %}
```

Much clearer.

---

## If you want to keep a separate `/comment` view

Then after saving, don't render the template.

Instead do

```python
return redirect('blog_details')
```

and make sure `blog_details` sends the comments.

```python
def blog_details(request):
    comments = Comment.objects.all()
    return render(request, "blog_details.html", {
        "comment": comments
    })
```

---

### I also noticed another issue

Currently your `blog_details()` is

```python
def blog_details(request):
    return render(request, 'blog_details.html')
```

It never sends the comments.

It should be

```python
def blog_details(request):
    comments = Comment.objects.all()
    return render(request, 'blog_details.html', {
        'comment': comments
    })
```

Otherwise this loop

```django
{% for comment in comment %}
```

has nothing to iterate over.

---

**I recommend the first approach** (handling POST in `blog_details` and removing the separate `comment` view). It's the standard Django pattern and keeps everything related to the blog details page in one place.
"""