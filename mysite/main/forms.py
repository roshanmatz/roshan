from django import forms
from .models import camera

class CameraForm(forms.ModelForm):
    class Meta:
        model = camera
        fields = ['cam_name', 'cam_price', 'cam_img1', 'cam_img2', 'cam_img3', 'rating', 'reviews']
