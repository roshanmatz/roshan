from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from django.utils.crypto import get_random_string
from django.core.mail import send_mail
from django.contrib import messages
import razorpay
from .models import booking, CancelRequest
from django.contrib.auth.decorators import login_required
from main.models import register    
from django.shortcuts import get_object_or_404



# Create your views here.


def reg(request):
    if request.method == 'POST':
        a = request.POST['n1']
        b = request.POST['n2']
        c = request.POST['n3']
        d = request.POST['n4']
        e = request.POST['n5']
        z = register.objects.filter(username=c)
        t = register.objects.filter(email=e)
        if list(z) == []:
            if list(t) == []:
                data = register.objects.create(name=a, phone=b, username=c, password=d, email=e)
                data.save()
                data1 = login.objects.create(username=c, password=d)
                data1.save()
                return redirect(profile)
            else:
                url = 'register'
                msg = '''<script>alert('email already exist')
                                    window.location='%s'</script>''' % (url)
                return HttpResponse(msg)
        else:
            url = 'register'
            msg = '''<script>alert('username already exist')
                    window.location='%s'</script>''' % (url)
            return HttpResponse(msg)
    else:
        return render(request,'register.html')


def login1(request):
    if request.method == "POST":
        a = request.POST['u1']
        b = request.POST['p1']

        # Admin login   
        if a == 'rosh1' and b == 'rosh1':
            request.session['a_id'] = a
            return redirect(profile)

        # User login
        try:
            print("hai")
            d = login.objects.get(username=a)
           
            if d.password == b:
                request.session['u_id'] = a
                return redirect(profile)
            else:
                return HttpResponse("Incorrect password")
        except login.DoesNotExist:
            return HttpResponse("Incorrect username")
    else:
        return render(request,'login.html')

def profile(request):
    # Just show profile directly (no session check)
    if 'u_id' in request.session:
        u = request.session['u_id']
        data = register.objects.filter(username=u)
        return redirect(shop)
    elif 'a_id' in request.session:
        return render(request,'adm_dash.html')
    else:
        return render(request,'index.html')

def shop(request):
    brand = request.GET.get('brand')  # Get the selected brand from URL
    if brand:
        data = camera.objects.filter(cam_name__icontains=brand)
    else:
        data = camera.objects.all()
    return render(request, 'shop.html', {'f': data, 'selected_brand': brand})

def cam1(request):
    return render(request, 'cam1.html')


def newcam(request):
    if request.method == "POST":
        a = request.POST['n1']  # Camera Name
        b = request.POST['n2']  # Camera Price
        d = float(request.POST['n3'])  # Camera RAting
        img1 = request.FILES.get('cam_img1')
        img2 = request.FILES.get('cam_img2')
        img3 = request.FILES.get('cam_img3')
        data = camera.objects.create(
            cam_name=a,
            cam_price=b,
            rating=d,
            cam_img1=img1,
            cam_img2=img2,
            cam_img3=img3
        )
        return HttpResponse('created')
    else:
        return render(request, 'addcam.html')

def camdet(request,id):
    data=camera.objects.get(id=id)
    return render(request,'camdetails.html',{'r':data})

    
def camera_update(request):
    if request.method=='POST':
        a = request.POST['n1']
        b = int(request.POST['n2'])
        d = camera.objects.filter(cam_name=a)
        d.update(cam_price=b)
        return redirect(profile)
    else:
        u = request.session['u_id']
        d=camera.objects.filter(cam_name=a)
        return render(request,'update.html',{'r':d})

def userupdate(request):
    if request.method=='POST':
        a=request.POST['n1']
        b=int(request.POST['n2'])
        c=request.POST['n3']
        d=register.objects.filter(name=a)
        d.update(phone=b,email=c)
        return HttpResponse("updated")
    else:
        return render(request,'up_user.html')

def logout(request):
    if 'u_id' in request.session: #session check
        request.session.flush()
        return redirect(profile)

    elif 'a_id' in request.session:
        request.session.flush()
        return redirect(profile)
    else:
        return redirect(profile)

def usdet(request):
    if request.method=='GET':
        data=register.objects.all()
        return render(request,'disp_users.html',{'r':data})


def cart(request):
    return render(request,'addtocart.html')        

def checkout(request,total,name):
    return render(request,'checkout.html',{'total':total,'c_name':name})

def pay(request, id,name):
        request.session['name'] = name
        request.session['amount']=id

        amount = id*100
        order_currency = 'INR'
        client = razorpay.Client(
            auth=("rzp_test_SROSnyInFv81S4", "WIWYANkTTLg7iGbFgEbwj4BM"))
        # cursor = connection.cursor()
        # cursor.execute(
        #     "update inspection_details set status='completed', fine_paid_date = curdate() where insp_id='" + str(
        #         id) + "' ")

        # payment = client.order.create({'amount': amount, 'currency': 'INR', 'payment_capture': '1'})
        return render(request, "pay.html",{'r':amount,'r1':id})
    
def about(request):
    return render(request,'about.html')


def payment(request):
    return render(request,"payment.html")

def success(request):
    if request.method=='POST':
        username=request.session['u_id']
        cam_name=request.session['name']  
        user = register.objects.get(username = username)
        name = user.name
        email = user.email
        phone = user.phone
        cam_price = camera.objects.get(cam_name=cam_name).cam_price                        
        total=request.session['amount']  
        booking.objects.create(username=username,name=name,cam_name=cam_name,cam_price=cam_price,email=email,phone=phone,total=total).save()
        data=booking.objects.filter(username=username)
        return render(request,"success.html",{'r':data})
    else:
        data=booking.objects.filter(username=username)
        return render(request,'success.html',{'r':data})

def bookingdets(request):
    data = booking.objects.all()

    if request.method == 'POST':
        for b in data:
            # Update order status
            new_status = request.POST.get(f'status_{b.id}')
            if new_status:
                b.status = new_status

            # Update cancellation status if requested
            if b.cancellation_requested:
                new_cancel_status = request.POST.get(f'cancellation_{b.id}')
                if new_cancel_status:
                    b.cancellation_status = new_cancel_status

                    # If admin approves cancellation → mark as Cancelled
                    if new_cancel_status == 'approved':
                        b.status = 'Cancelled'

            b.save()

        return HttpResponse('Updated successfully!')

    return render(request, 'booking_dets.html', {'r': data})


def cart(request):
    username = request.session.get('u_id')
    if not username:
        return redirect('login1')

    user_bookings = booking.objects.filter(username=username)
    return render(request, 'cart.html', {'r': user_bookings})

def services(request):
    return render(request,'services.html')

def admin_camera_list(request):
    all_cameras = camera.objects.all()
    return render(request, 'admin_camera_list.html', {'cameras': all_cameras})

def contact(request):
    return render(request,'contact.html')

def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            u = register.objects.get(email=email)
            
        except:
            messages.info(request,"Email id not registered")
            return redirect(forgot_password)
        # Generate and save a unique token
        token = get_random_string(length=4)
        PasswordReset.objects.create(user=u, token=token)
        # Send email with reset link
        reset_link = f'http://127.0.0.1:2000/reset/{token}'
        try:
            send_mail('Reset Your Password', f'Click the link to reset your password: {reset_link}','settings.EMAIL_HOST_USER', [email],fail_silently=False)
            # return render(request, 'emailsent.html')
        except:
            messages.info(request,"Network connection failed")
            return redirect(forgot_password)

    return render(request, 'forgot.html')
def reset_password(request, token):
    password_reset = PasswordReset.objects.get(token=token)
    if request.method == 'POST':
        new_password = request.POST.get('newpassword')
        repeat_password = request.POST.get('cpassword')

        if repeat_password == new_password:
            u = password_reset.user.username
            login.objects.filter(username=u).update(password=new_password)
            return redirect(login1)
    return render(request, 'reset.html', {'token': token})



def request_cancel(request, booking_id):
    username = request.session.get('u_id')
    if not username:
        return redirect('login1')  # redirect to login if not logged in

    booking_item = get_object_or_404(booking, id=booking_id, username=username)
    
    if not booking_item.cancellation_requested:
        booking_item.cancellation_requested = True
        booking_item.cancellation_status = 'pending'
        booking_item.save()

    return redirect(cart)





