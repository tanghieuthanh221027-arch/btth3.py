from fastapi import FastAPI

app = FastAPI()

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
        "is_available" : False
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
        "year": 2026,
        "is_available" : True
    }
]

@app.get("/books/statistics")
def get_statistics_books():
    available_book = [book for book in books if book["is_available"] == True]
    borrowed_book = [book for book in books if book["is_available"] == False]

    return {
        "total_books" : len(books),
        "available_books" : len(available_book),
        "borrowed_books" : len(borrowed_book)
    }

@app.get("/books/categories")
def get_categories():
    has_category = []

    for book in books :
        if book['category'] not in has_category:
            has_category.append(book['category'])

    return {
        "categories" : has_category
    }

@app.get("/books/latest")
def get_latest_book():
    books.sort(key = lambda book : book['year'] , reverse = True)

    return {
        "latest_book" : books[0]
    }