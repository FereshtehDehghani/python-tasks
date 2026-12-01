library =[
    {"title":"title1","author":"A","price":100,"pages":100,"genre":"genre1"},
    {"title":"title2","author":"B","price":200,"pages":200,"genre":"genre2"},
    {"title":"title3","author":"A","price":300,"pages":300,"genre":"genre3"},
    {"title":"title4","author":"B","price":400,"pages":400,"genre":"genre4"},
]

print(library)
authors_book=[]



author_name=input("Enter author name? ")

for i in range(len(library)):
    for v in library[i].values():
        if author_name == v:
            authors_book.append(library[i])
      


print(authors_book)


