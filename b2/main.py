from fastapi import FastAPI 

app = FastAPI(
    title="Xử lý danh sách sách theo trạng thái",
    version="1.2.2"
)

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available" : True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available" : True
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available" : True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available" : False
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available" : False
    }
]

@app.get("/books/available")
def get_book():
    lst = []
    for i in range(len(books)):
        a = books[i]
        if a["is_available"] == True:
            lst.append(a)
    return lst

@app.get("/books/borrowed")
def get_bro():
    lst_bro = []
    for i in range(len(books)):
        a = books[i]
        if a["is_available"] == False:
            lst_bro.append(a)
    return lst_bro
