from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import auth
from django.contrib import messages
from .models import Customer, helpCustomer
def register(request) :
    if request.method == "POST" :
        name = request.POST['name']
        username = request.POST['username']
        password = request.POST['password']
        password2 = request.POST['password2']
        email = request.POST['email']


        if password == password2 :

            if User.objects.filter(username = username).exists() :
                messages.info(request, "User already exists")
                return redirect("register")


            elif User.objects.filter(email= email).exists() : 
                messages.info(request, "Email already exists")
                return redirect("register")

            else : 

                user = User.objects.create_user(
                username=username,
                email=email,
                password=password
                )

                Customer.objects.create(
                    user = user,
                    name=name,
                )
                # user.save()

                print("User saved successfully")
                
                messages.success(request, "Now, you can login... :)")

                return render(request, "login.html", {'users' : user})
        else:
            messages.info(request, "Password didn't match")
            return redirect("register")

    else : 
         return render(request, "register.html")

def login(request) :
    if request.method == "POST" :
        username = request.POST['username']
        password = request.POST['password']
        user = auth.authenticate(username = username, password = password)
        # if Customer.objects.filter(username = username).exists() :
        #     auth.login(request,)

        if user is not None : 
            auth.login(request, user)
            print("User Login successfully!!")
            return redirect('/')
        else : 
            messages.info(request, 'False Credentials')
            return redirect('login')

    else :
        # redirect('/')
        return render(request, 'login.html')

def logout(request) :
    auth.logout(request)
    return  redirect('/')

def user(request) :
    return render(request, 'user.html')

def help(request) :
    if request.method == "POST" :
        name = request.POST['name']
        email = request.POST['email']
        subject = request.POST['subject']
        message = request.POST['message']

        helpCustomer.objects.create(
            name = name,
            email = email,
            subject= subject,
            message = message
        )
        messages.info(request, 'Query sent')
        print("Query accepted")
        # return redirect(request, '#contact')
        return redirect('/#contact')
    else :
        return redirect('/#contact')
