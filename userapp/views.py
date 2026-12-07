from django.shortcuts import render,redirect
from userapp.models import User
def homepage(request):
  return render(request,"Homepage.html")


def signup(request):
  if request.method == "POST":
    username = request.POST.get("username")
    email = request.POST.get("email")
    phone = request.POST.get("phone")
    password = request.POST.get("password")
    profile_pic = request.FILES.get("image")
    
    User.objects.create(
      username = username,
      email = email,
      phone = phone,
      password = password,
      profile_pic = profile_pic
    )
    return redirect("login_link")
    
  return render(request,"Signup.html")

def login(request):
  return render(request,"Login.html")
