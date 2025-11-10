from django.db import models

# Create your models here.
class Feedback(models.Model):
    name = models.CharField(max_length=300)
    post = models.CharField(max_length=400)
    image = models.ImageField(upload_to='feedback_images/')
    comment = models.TextField()
    def __str__(self):
        return self.name

class Service(models.Model):
    name = models.CharField(max_length=400)
    logo = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

class Contact(models.Model):
    name = models.CharField(max_length=300)
    email = models.EmailField(max_length=50)
    subject = models.TextField(blank=True)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Information(models.Model):
    address1 = models.CharField(max_length=300)
    address2 = models.CharField(max_length=300)
    phone = models.CharField(max_length=100)   
    time = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)

    def __str__(self):
        return f"{self.address1} {self.address2}"

class Products(models.Model):
    name = models.CharField(max_length=300)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='product_images/')

    def __str__(self):
        return f"{self.name} {self.price}"