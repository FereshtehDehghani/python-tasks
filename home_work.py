cars_name=["Toyota RAV4","Honda CR-V","Ford","BMW","Tesla Model Y"]
cars_prices=[2500,3600,4500,7400,6500]
cars_brands=["Toyota","Honda","Ford","BMW","Tesla"]
cars_data=[];


print("Cars list:")

for i in range(len(cars_name)):
    cars_data.append({"name":cars_name[i],"price":cars_prices[i],"brand":cars_brands[i]});
    print("name:",cars_name[i]," price:",cars_prices[i]," brand:",cars_brands[i])



    
user_input=input("Enter your price or car name or your brand? ")
found_car={}   

for i in range(len(cars_data)):
    for x in cars_data[i].values():
        if str(x) == user_input:
             for x,y in cars_data[i].items():
                 print(x , ": ", y)
             break 
        
    
 
# 
# HW) make a library of books 
#     title ,author , price , pages , genre 
#    _ report all books with same author
#    _ report all reserved books by member
##########################################################################
# LIBRARAY



###########################################################
car={"brand":"Ford" , 'year':1970}

x= car.setdefault("model" , "ABX")

print(car)
print(x)

##########################################################
x=('apple' , 'orange' ,'banana' ,'kiwi')
y=0
myDict= dict.fromkeys(x ,y)

print(myDict)

input()
#############################################################
Countries={'Iran':'Tehran' , 'USA':'WashingtonDC' , 'Australia':'Sydney'}


# search data in dictionary :
print(Countries.get('USAAA' , 'Not exist in menu'))

################## Remove data ############################

# removes last key:value from dictionary
Countries.popitem()

print(Countries)


input()
# pop( key)
# removes declared key from dictionary return removed value
# if key not found you can give default message as second parameter

print('Removes: ', Countries.pop('Italy' ,'Not found!'))


print('Removes: ', Countries.pop('Australia'))
print(Countries)

input()
########################################################################################

Flowers={'Rose':['red',900] , 'Mary':['white',90] ,'Orkid':['white',8900]}
print(Flowers['Orkid'][1])

# point) replacement in list :
numbers=[2,4,8,9,4]
numbers.insert(2 ,2000) # pushes numbers from index 2 ahead
numbers[2]=2000  # assignment will replace old value with new one


# replace Mary color with   'yellowishWhite'

flower_name = input("Enter the flower name to change: ")

if flower_name in Flowers:
    new_color = input("Enter the new color: ")
    
    Flowers[flower_name][0] = new_color
    
    print("Updated Dictionary:", Flowers)
else:
    print("That flower is not in the list.")








input()
#########################################################################
while True:
    k=input('New flower:') 
    flw_inf=[]
    questions=['flower color:' , 'price of flower:']
    for x in range(2):
        # point) Do not fill empty list with [] just use append()
        flw_inf.append( input(f'{questions[x]}') )




input()

