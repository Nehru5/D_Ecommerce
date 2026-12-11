from django.shortcuts import render,redirect
from django.http import HttpResponse
from userapp.models import User,Category,Product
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
  if request.method == "POST":
    username = request.POST.get("username")
    password = request.POST.get("password")
    
    user = User.objects.filter(username=username,password=password).first()
    if(user):
      request.session["user_id"] = user.id
      request.session["username"] = user.username
      return redirect("dashboard_link")
    else:
      return HttpResponse("Invalid credentials...")
  return render(request,"Login.html")


def dashboard(request):
  if "user_id" not in request.session:
    return redirect("login_link")
  
  username = request.session.get("username")
  user_id = request.session.get("user_id")
  user = User.objects.get(id = user_id)
  
  products = Product.objects.all()
  
  
  
    
  return render(request,"Dashboard.html",{"username":username,"user":user,"products":products})



def productDetails(request,id):
  if "user_id" not in request.session:
    return redirect("login_link")
  
  product = Product.objects.get(id = id)
  return render(request,"ProductDetails.html",{"product":product})
  
  


def logout(request):
  request.session.flush()
  return redirect("login_link")
