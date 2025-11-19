from django.db import models
from django.conf import settings 
class register(models.Model):
    name=models.CharField(max_length=30)
    phone=models.IntegerField()
    username=models.CharField(max_length=30)
    password=models.CharField(max_length=40)
    email=models.CharField(max_length=60)
    def __str__(self):
        return self.name

class login(models.Model):
    username=models.CharField(max_length=30)
    password=models.CharField(max_length=40)
    def __str__(self):
        return self.username
    
class camera(models.Model):
    cam_name = models.CharField(max_length=30)
    cam_price = models.IntegerField()
    cam_img1 = models.FileField()
    cam_img2 = models.FileField(upload_to='camera_images/', blank=True, null=True)
    cam_img3 = models.FileField(upload_to='camera_images/', blank=True, null=True)
    rating = models.FloatField(default=4.0)  # or whatever default you want
    reviews = models.PositiveIntegerField(default=0)


    def __str__(self):
        return self.cam_name

class booking(models.Model):
    username = models.CharField(max_length=40)
    cam_name=models.CharField(max_length=30)
    cam_price=models.IntegerField()
    name=models.CharField(max_length=30)
    phone=models.IntegerField()
    email=models.CharField(max_length=30)
    total=models.IntegerField()
    
    STATUS_CHOICES = [
        ('Processing', 'Processing'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    CANCELLATION_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('not approved', 'Not Approved'),
    ]

    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Processing')
    cancellation_requested = models.BooleanField(default=False)
    cancellation_status = models.CharField(max_length=20, choices=CANCELLATION_CHOICES, default='pending')

    def __str__(self):
        return f"{self.username} - {self.cam_name}"
    
    
class CancelRequest(models.Model):
    user = models.ForeignKey(register, on_delete=models.CASCADE)
    booking = models.ForeignKey(booking, on_delete=models.CASCADE)  # Since you have a 'booking' model already
    approved = models.BooleanField(default=False)
    cancellation_requested = models.BooleanField(default=False)
    cancellation_status = models.CharField(max_length=20, default='not requested')  # values: 'approved', 'not approved', 'not requested'
    def __str__(self):
        return f"CancelRequest for booking {self.booking.id}"  # or any attribute that is stringifiable


class PasswordReset(models.Model):
    user=models.ForeignKey(register,on_delete=models.CASCADE)
    token=models.CharField(max_length=4)

