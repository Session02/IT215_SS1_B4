from fastapi import FastAPI
app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": -1},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/low_stock_books")
def get_books():
    found = False
    storage = []
    for book in books:
        if book.get('quantity') > 0 and book.get('quantity') <= 5:
            found = True
            storage.append(book)
    if found == False:
        return {
             "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
    else:
        return {
            "message": "Danh sách sách sắp hết hàng",
            "data": storage
        }