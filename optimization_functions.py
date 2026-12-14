def GetStudents(students):
     students={s:int(input(f'Enter grade for {s}:')) for s in students}
     return students
 
 
def ReportTopStudents(dicStudents):
    [print(f'Top students {s}') for s,v in dicStudents.items() if v>15] 
    
students=['Amir','Sara','Nima','Asra']   
# ReportTopStudents(GetStudents(students) )    

# ************* HOME WORK *************
products={
    'HeadPhone':{'price':850000,'stock':4},
    'Mouse':{'price':420000,'stock':10},
    'Keyboard':{'price':1200000,'stock':0},
    'Monitor':{'price':3500000,'stock':2},
}

# def FilteredProductsByPrice(productsList):
#     filtredProducts={}
#     for p,d in productsList.items():
#         for k,v in d.items():
#             if k == 'price' and  v > 500000:
#                   filtredProducts[p]=d
                
#     print(filtredProducts)
#     return filtredProducts            

# def GetExistedProducts(productsList):
#     filtredProducts={}
#     for p,d in productsList.items():
#         for k,v in d.items():
#             if k == 'stock' and  v > 0:
#                   filtredProducts[p]=d
                
#     print(filtredProducts)
#     return filtredProducts            


    
def FilteredProductsByPrice(productsList):
    return  {productName: d  for productName,d in productsList.items() if d['price']>500000 and d['stock']>0}

def DisplayProductsWithDiscount(productsList,discount):
    [print(f'{productName} Price with {discount}% discount is: {v['price'] * discount/100}') for productName,v in productsList.items()]

DisplayProductsWithDiscount(FilteredProductsByPrice(products),20)
