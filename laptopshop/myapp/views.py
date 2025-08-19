from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.db.models import Q
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from.models import Product,Cart,Address,Order
import re 
import random
import razorpay
# from django.core.mail import send_mail
from .models import Contact
import pkg_resources


# Create your views here.



def home(request):
    context={}
    products=Product.objects.all()
    print(products)
    context['products']=products
    return render(request,'home.html',context)



def about(request):
    return render(request,'about.html')


 


def contact(request):
    context={}
    if request.method =="POST":
        un=request.POST['name']
        e=request.POST['email']
        p=request.POST['phone']
        m=request.POST['message']
        print(un,e,p,m)

        cont=Contact.objects.create(name=un,email=e,phone=p,message=m)

        cont.save()

        return redirect('/')

    else:
        return render(request,'contact.html')

def register(request):
    context={}
    if request.method=="POST":
        u=request.POST["uname"]
        a=request.POST["uemail"]
        b=request.POST["upass"]
        c=request.POST["ucpass"]

        if u=="" or a=="" or b=="" or c=="":
            context["error_msg"]="All fields are required please enter all fields"
            return render(request,'register.html',context)
        # elif b!=c:
        #     context["error_msg"]="password and confirm password not matched please check"
        #     return render(request,'register.html',context)

        

        elif len(c) < 8:
            context["error_msg"]="password contain atlist 8 character"
            return render(request,'register.html',context)

        elif not u.isalnum():
            context["error_msg"] = "Username can only contain letters and numbers."
            return render(request, 'register.html', context)


        else:
            u=User.objects.create(username=u,email=a,password=b)
            u.set_password(b)
            u.save()
            return redirect('/login')
    
    else:
        return render(request,'register.html',context)






def cart(request):
    return render(request,'cart.html')

def ulogin(request):
    context={}
    if request.method =="POST":
        un=request.POST['uname']
        p=request.POST['upass']
        print(un,p)
        if un=="" or p=="":
            context["error_msg"]="All fields are required"
            return render(request,'login.html',context)
        else:
            u=authenticate(username=un,password=p)
            print(u)
            if u!=None:
                login(request,u)
                return redirect('/')
            else:
                context["error_msg"]="Invaild username and pasword"
                return render(request,'login.html',context)
       

    else:

        return render(request,'login.html')


def ulogout(request):
    logout(request)
    return redirect('/login')




def product_details(request,pid):
    context={}
    prod=Product.objects.filter(id=pid)
    context["product"]=prod
    return render(request,'product.html',context)



def filterbycategory(request,cid):
    context={}
    products=Product.objects.filter(category=cid)
    context['products']=products


    return render(request,'home.html',context)

def sortbyprice(request,sid):
    context={}
    if sid =="0":
        products=Product.objects.order_by('price')
    else:
        products=Product.objects.order_by('-price')

    context["products"]=products
    return render(request, 'home.html', context)

def pricefilter(request):
    context={}
    mx=request.GET["max"]
    mn=request.GET["min"]
    q1=Q(offer_price__gte=mn)
    q2=Q(offer_price__lte=mx)
    products=Product.objects.filter(q1 & q2)
    context["products"]=products
    return render(request, 'home.html', context)


def addtocart(request,pid):
    prod=Product.objects.filter(id=pid)
    context={}
    context['product']=prod
    if request.user.is_authenticated:
      u=User.objects.filter(id=request.user.id)
      p=Product.objects.filter(id=pid)
      print(u[0],p[0])
      q1=Q(userid=u[0])
      q2=Q(pid=p[0])
      cart=Cart.objects.filter(q1& q2)
      if len(cart)==1:
        context['error_msg']="product already in cart"
        return render(request,'product.html',context)

      else:

          cart=Cart.objects.create(userid=u[0],pid=p[0])
          cart.save()
          context['success']="product added in cart successfully !!!"
          return render(request,'product.html',context)
        
    
    else:
        context['error_msg']="please login here first"
        return render(request,'product.html',context)

def cart(request):
    context={}
    carts=Cart.objects.filter(userid=request.user.id)
    saving_amt=0
    total_amt=0
    items=0
      
    for cart in carts:
        saving_amt+=cart.pid.price - cart.pid.offer_price
        total_amt+=cart.pid.offer_price * cart.qty
        items+=cart.qty
    print(total_amt)
    context['saving']=saving_amt
    context['total']=total_amt
    context['items']=items

    if len(carts)==0:
        context['text']="No item in cart"
        return render(request,'cart.html',context)

    else:
        context['carts']=carts
        print(carts)
        return render(request,'cart.html',context)


def updateqty(request,x,cid):
    cart=Cart.objects.filter(id=cid)
    quantity=cart[0].qty
    print(quantity)
    if x=='1':
        quantity+=1
    elif quantity > 1:
        quantity-=1
    cart.update(qty=quantity)
    return redirect('/cart')

def removecart(request,cid):
    context={}
    cart=Cart.objects.filter(id=cid)
    cart.delete()
    return redirect('/cart/')


def checkaddress(request):
    context={}
    u=User.objects.filter(id=request.user.id)
    add=Address.objects.filter(user_id=u[0])
    if len(add)>=1:
        return redirect('/placeorder/')
    else:
        if request.method=='POST':
            fn=request.POST['full_name']
            ad=request.POST['address']
            ct=request.POST['city']
            st=request.POST['state']
            zp=request.POST['zipcode']
            mob=request.POST['mobile']
            if re.match('[6-9]\d{9}',mob):
                 address=Address.objects.create(user_id=u[0],fullname=fn,address=ad,city=ct,state=st,pincode=zp,mobile=mob)
                 address.save()
                 return redirect('/placeorder/')
            else:
                context['error_msg']="Incorrect moblie please enter valid number"
                return render(request,'address.html',context)
        else:
            return render(request,'address.html')


def placeorder(request):
    carts=Cart.objects.filter(userid=request.user.id)
    for i in carts:
        oid=random.randint(1111,9999)
        totalamt=i.pid.offer_price*i.qty
        order=Order.objects.create(order_id=oid,user_id=i.userid,p_id=i.pid,amt=totalamt,qty=i.qty)
        order.save()

    carts.delete()
    return redirect('/fetchorder/')


def fetchorder(request):
    context={}
    u=User.objects.filter(id=request.user.id)
    address=Address.objects.filter(user_id=u[0])
    q1=Q(user_id=u[0])
    q2=Q(payment_status="unpaid")
    orders=Order.objects.filter(q1&q2)
    context['address']=address
    context['orders']=orders
    #saving_amt=0
    total=0
    q=0

    for i in orders:
        #saving_amt+=i.offer_price
        total+=i.amt
        q+=i.qty
    
    #context['saving']=saving_amt
    context['total']=total
    context['items']=q
    return render(request,'placeorder.html',context)


def makepayment(request):
    context={}
    u=User.objects.filter(id=request.user.id)
    q1=Q(user_id=u[0])
    q2=Q(payment_status="unpaid")
    orders=Order.objects.filter(q1&q2)
    sum=0
    context['orders']=orders
    for order in orders:
        sum+=order.amt
        orderid=order.order_id
    Client = razorpay.Client(auth=("rzp_test_t8xDLsW5wLh1Pf","00ttVQ2DNrN2Ng2xceFGzWS4"))
    data = {"amount": sum*100, "currency": "INR", "receipt": orderid}
    payment = Client.order.create(data=data)
    context['payment']=payment
    return render(request,'pay.html',context)


# def email_send(request):
#     send_mail(
#         "confirmation of order",
#         "your Order is comfirm \n Thanks for Order",
#         "rutupisal09@gmail.com",
#         ['sumatiahirekar1234@gmail.com']
#     )
#     return redirect('/update_order_status')

# def email_send(request):
#     send_mail(
#         subject='Test Email',
#         message='your Order is comfirm \n Thanks for Order.',
#         from_email='rutupisal09@gmail.com',
#         recipient_list=['avadhutjadhav36@gmail.com'],
#         fail_silently=False,
#     )
#     return redirect('/update_order_status')


def update_order_status(request):
    context={}
    u=User.objects.filter(id=request.user.id)
    q1=Q(user_id=u[0])
    q2=Q(payment_status="unpaid")
    orders=Order.objects.filter(q1&q2)
    orders.update(payment_status="paid")

    return redirect('/')


#def order_history(request):
    #user=User.objects.filter(id=request.user.id)
    #orders=Order.objects.filter(user_id=user[0])
    #addr=Address.objects.filter(user_id=user[0])
    #a=""
    #for x in addr:
        #a=x.fullname+" "+x.address+" "+x.city+" "+x.state+" "+x.pincode
    #print(a)
    

    #for i in orders:
        #myorder=History.objects.create(order_id=orders[0],user_id=user[0],amount=i.amt,address=a,status="Delivered")
        #myorder.save()
    #return HttpResponse("your History created !!")