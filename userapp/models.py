from django.db import models

class User(models.Model):
  username = models.CharField(max_length=200)
  email = models.EmailField()
  phone = models.CharField(max_length=100)
  password = models.CharField(max_length=100)
  profile_pic = models.ImageField(upload_to="users/",default="default.jpg")
  
  def __str__(self):
    return self.name
  
class Category(models.Model):
  name = models.CharField(max_length=200)
  
  def __str__(self):
    return self.name
  

class Product(models.Model):
  category = models.ForeignKey(Category,on_delete=models.CASCADE)
  name = models.CharField(max_length=200)
  price = models.DecimalField(max_digits=10,decimal_places=2)
  description = models.TextField()
  unit = models.CharField(max_length=50)
  image = models.ImageField(upload_to="products/",default="default.jpg")
  supplier = models.CharField(max_length=200)
  
  def __str__(self):
    return self.name
  