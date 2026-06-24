from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .forms import RegisterForm,Loginform,PostForm,CommentForm
from django.contrib.auth.models import User 
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.views import LoginView,LogoutView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
# from django.contrib.auth.hashers import check_password
from .models import Profile,Post
# Create your views here.
def home(request):
    post=Post.objects.all()
    if request.method=="POST":
        form=CommentForm(request.POST)
        if form.is_valid():
            us=form.save(commit=False)
            us.user=request.user
            us.save()
    else:
        form=CommentForm()

    context={"post":post,"form":form}
    return render(request, "main/index.html",context)

def register(request):
    if request.method=="POST":
        form=RegisterForm(request.POST)

        if form.is_valid():
            user=form.save(commit=False)
            password=form.cleaned_data.get("password")
            user.set_password(password)
            user.save()
            return redirect("login")
        else:
            print(form.errors)
    else:
        form=RegisterForm()
    
    context={"form":form}
    return render(request,"main/register.html",context)


class MyLoginView(LoginView):
    template_name="main/login.html"
    authentication_form=Loginform
    def get_success_url(self):
        return reverse_lazy("profile")



@login_required
def profile(request):
    profile,created=Profile.objects.get_or_create(user=request.user)  
    context={"profile":profile}

    return render(request,"main/profile.html",context)

@login_required
def post(request):
    if request.method=="POST":
        form=PostForm(request.POST)
        
        if form.is_valid():
            user=form.save(commit=False)
            user.author=request.user
            user.save()

            form.save_m2m()

            return redirect("home")
        
    else:
        form=PostForm()

    context={"form":form}
    return render(request,"main/create_post.html", context)
    

def updatePost(request,pk):
    post=get_object_or_404(Post,id=pk)
    if post.author!=request.user:
            return HttpResponse("Your are not allowed to Edit this post ")
    else:
        if request.method=="POST":
            form=PostForm(request.POST, instance=post)
        
            
            if form.is_valid():
                user=form.save(commit=False)
                user.author=request.user
                user.save()
                form.save_m2m()

                return redirect("home")
            

        else:
            form=PostForm(instance=post)

        context={"form":form}
        return render(request,"main/edit.html",context)
    

def individualPost(request,pk):
    individual_data=get_object_or_404(Post,id=pk)
    context={
        "data":individual_data
    }

    return render(request,"main/individualPost.html",context)