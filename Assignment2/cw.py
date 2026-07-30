from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
app=FastAPI()
books = {
    "1": {
        "title": "Java",
        "author": "Ali Sajid",
        "Edition": 23
    },
    "2": {
        "title": "Python",
        "author": "Mark Lutz",
        "Edition": 5
    },
    "3": {
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "Edition": 1
    },
    "4": {
        "title": "JavaScript",
        "author": "David Flanagan",
        "Edition": 7
    },
    "5": {
        "title": "The Pragmatic Programmer",
        "author": "Andrew Hunt",
        "Edition": 2
    },
    "6": {
        "title": "Effective Java",
        "author": "Joshua Bloch",
        "Edition": 3
    },
    "7": {
        "title": "C++ Primer",
        "author": "Stanley B. Lippman",
        "Edition": 5
    },
    "8": {
        "title": "Learning SQL",
        "author": "Alan Beaulieu",
        "Edition": 3
    },
    "9": {
        "title": "Head First Design Patterns",
        "author": "Eric Freeman",
        "Edition": 2
    },
    "10": {
        "title": "Fluent Python",
        "author": "Luciano Ramalho",
        "Edition": 2
    }
}

@app.get("/")
def view():
    if books is not None:
        return books
    else:
        raise HTTPException(status_code=404,detail="Book khali hai")

@app.post("/create/{book_id}")
def add_book(book_id:str,title:str,author:str,Edition:int=0):
    if book_id in books:
        raise HTTPException(status_code=400,detail="Book ALready Present")
    books[book_id]={
        "title":title,
        "author":author,
        "Edition":Edition
    }

    return {
        "message":"Boook Added in the Library",
        "Book": books[book_id]
    }

@app.delete("/delete/{book_id}")
def delete(book_id: str):

    if book_id not in books:
        return {
            "message": "Book not found"
        }

    deleted_book = books[book_id]

    del deleted_book

    return {
        "message": "Book Deleted",
        "Book": deleted_book
    }

@app.put("/{book_id}")
def putting(book_id:str,title:str,author:str,Edition:int=0):
    if book_id in books:
          books[book_id]={
                "title":title,
                "author":author,
                "Edition":Edition
            }
          return {
              "message":"Book Updated",
              "Book":books[book_id]
          }
    else:
        raise HTTPException(status_code=404,detail="Book Not found")

