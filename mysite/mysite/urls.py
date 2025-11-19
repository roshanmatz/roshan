from django.contrib import admin
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from main import views    



urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.profile),
    path('register',views.reg),
    path('shop',views.shop),
    path('login1',views.login1),
    path('cam',views.cam1),
    path('logout',views.logout),
    path('newcam',views.newcam),
    path('camdet/<int:id>',views.camdet),
    path('userupdate',views.userupdate),
    path('usdet',views.usdet),
    path('up_us',views.userupdate),
    path('cart',views.cart),
    path('checkout/<total>/<name>',views.checkout),
    path('pay/<int:id>/<name>',views.pay),
    path('payment',views.payment),
    path('success',views.success),
    path('bookingdets',views.bookingdets),
    path('about',views.about),
    path('admin_camera_list',views.admin_camera_list),
    path('contact',views.contact),
    path('services',views.services),

    path('request_cancel/<int:booking_id>/', views.request_cancel, name='request_cancel'),



    path('forgot',views.forgot_password,name="forgot"),
    path('reset/<token>',views.reset_password,name='reset_password'),
    
]

if settings.DEBUG:
    urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)