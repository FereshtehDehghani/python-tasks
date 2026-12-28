# code DRY  
# do not repeat yourself 

# ex) Online shop 
#     physical prodcuts
#     digital prodcuts
#     educational service


class Product:    
    def __init__(self,name,price,stock):
        self.name=name  
        self.price=price
        self.stock=stock
    
    def GetPrice(self):
        print(f"this is a product: {self.name}  price {self.price}$")    
        
    def NewPriceCalculation(self , discount):
        p=self.price- self.price*discount/100
        print(f"this is a product: {self.name}  price {p}$")    
        
class PhisicalProduct(Product):    
    def __init__(self,name,price,stock,is_garanti):
       super().__init__(name,price,stock)
       self.is_garanti=is_garanti
    
    def display_garanti(self):
        if self.is_garanti ==  "yes":
            print(f"{self.name} has garanti")
        else:
           print(f"{self.name} dosnt has garanti")     

class EducationalService(Product):    
    def __init__(self,name,price,stock,supporting_time,certification):
       super().__init__(name,price,stock)
       self.supporting_time=supporting_time
       self.certification=certification
    
    def show_supporting_time(self):      
           print(f"supporting time for {self.name} is {self.supporting_time}")     

class digitalProduct(Product):    
    def __init__(self,name,price,stock):
       super().__init__(name,price,stock)
    
   

# Inheritance in python oop :
# Parent class   ~  Child class
# ex) Employee
#     Hourly staff / Official employee / Contractual employee

class Employee:   # Parent 
    def __init__(self, name , salary) :
        self.name=name
        self.salary= salary
        
    def work(self):
        print(f"{self.name} is working")
        
# Child class (Derived class)
class Developer(Employee):
    def __init__(self, name, salary , language):
       super().__init__(name, salary)   #supper(parent)
       self.language=language
       

    def work(self):
         print(f"{self.name} is coding in {self.language}....")