# HW) Send product lists to Sale class to print and
#      sale products to customer in oop
#   1) project analysis
#   2) design class and function bodies
#   3) Implementation in python


class Product:    
    def __init__(self,name,price,stock):
        self.name=name  # these are global variables for all class functions
        self.price=price
        self.stock=stock
    
    def GetPrice(self):
        print(f"this is a product: {self.name}  price {self.price}$")    
        
    def NewPriceCalculation(self , discount): # discount is local variable
        p=self.price- self.price*discount/100
        print(f"this is a product: {self.name}  price {p}$")    
        

class Sale:
    def __init__(self,sale_list):
        self.sale_list=sale_list
        
    def show_sale_list(self):
        for p in self.sale_list:
            print(f"Product: name: {p.name} , price: {p.price}, stock: {p.stock}")
            print("============================") 
    
    def add_product(self,product):
        self.sale_list.appened(product)          

class Customer:
    def __init__(self,name):
        self.name=name
    

product_list=[Product(name, price,stock) for  name, price,stock in [("laptop",200,10),("monitor",200,10)]]

sale1=Sale(product_list)
sale1.show_sale_list() 
    

input()

##################################################################

        

p1=Product('Laptop',50000,10)

p1.GetPrice()


###################################################
# OOP :
# object oriented programming

# Class in compiler view =>   Skip this scope!!!

# Class contains: یک مفهوم concept as major part in project
# online shop: class  CUSTOMER   /  class   PRODUCT  /.....

# in OOP Class can hide all codes => No CPU Usage 
#                                    No memory reservation

# باید با کدنویسی مفاهیم که تبدیل به کلاس شدند را توصیف کنیم
class Customer:
    # to describe ability :  def Functions / lambda Functions ..
    # to describe property : variables & collections
    def __init__(self , fullname ,address,Tel) : # تابع خودکار مقداردهی اولیه شی کلاس
        self.fullname=fullname
        self.address=address
        self.Tel=Tel

    def SignUpClub(self):
        print('Saving user infor to become a member...')
    def LoginProfile(self):
        print('Submit username and password...')



# To use class , only make Object of class:
C1=Customer(input('fullname: '),input('address: '),input('Tel:'))
C1.SignUpClub()

C2=Customer(input('fullname: '),input('address: '),input('Tel:'))
C2.SignUpClub()


C3=Customer(input('fullname: '),input('address: '),input('Tel:'))
C3.SignUpClub()