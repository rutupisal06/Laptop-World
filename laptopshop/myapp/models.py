from django.db import models

# Create your models h
class Product(models.Model):
    CAT=((1,"Laptop"),(2,"Desktop"),(3,"Accessories"),(4,"Gaming Laptop"))
    
    pname=models.CharField (max_length=50, verbose_name="product Name")
    price=models.FloatField()
    category=models.IntegerField(choices=CAT, verbose_name="category")
    descripion=models.CharField(max_length=100, verbose_name="descripion")
    is_action=models.BooleanField(default=True, verbose_name="IS Available")
    pimage=models.ImageField(upload_to='image')
    offer_price=models.IntegerField(default=0)


    def __str__(self):
        return self.pname


class Cart(models.Model):
    userid=models.ForeignKey("auth.user",on_delete=models.CASCADE,db_column="userid")
    pid=models.ForeignKey("product",on_delete=models.CASCADE,db_column="pid")
    qty=models.IntegerField(default=1)


class Order(models.Model):
    order_id=models.CharField(max_length=50)
    user_id=models.ForeignKey('auth.user',on_delete=models.CASCADE,db_column='userid')
    p_id=models.ForeignKey("product", on_delete=models.CASCADE, db_column="p_id")
    qty=models.IntegerField(default=1)
    amt=models.FloatField()
    payment_status=models.CharField(max_length=20,default="unpaid")


    def __str__(self):
        return self.order_id


class Address(models.Model):
    user_id=models.ForeignKey('auth.User',on_delete=models.CASCADE,db_column='user_id')
    address=models.CharField( max_length=100)
    fullname=models.CharField(max_length=50)
    city=models.CharField(max_length=50)
    pincode=models.CharField(max_length=50)
    state=models.CharField(max_length=50)
    mobile=models.CharField(max_length=50)

    def __str__(self):
        return self.fullname

#class History(models.Model):
    #order_id=models.ForeignKey('order',on_delete=models.CASCADE,db_column='order_id')
    #user_id=models.ForeignKey('auth.User',on_delete=models.CASCADE,db_column='user_id')
    #amount=models.FloatField()
    #address=models.CharField(max_length=50)
    #status=models.CharField(max_length=50)



class Contact(models.Model):
    name=models.CharField(max_length=50)
    email=models.CharField(max_length=50)
    phone=models.CharField(max_length=20)
    message=models.CharField(max_length=50)

    

    
    def __str__(self):
        return self.name

    
    
   