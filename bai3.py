# Phan 1
    # input: products, keyword:str, max_price:float
    # output:Danh sach san pham, {"detail": "max_price không được âm"} nếu max_price nhỏ hơn 0
# phan 2:
from fastapi import FastAPI
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]
@app.get("/products")
def get_products(keyword: str = None, max_price: float = None):
    if max_price is not None and max_price < 0:
        return {"detail": "max_price không được âm"}
    find_product = []
    for product in products:
        check = True
        if keyword is not None:
            if keyword.lower() not in product["name"].lower():
                check = False
        if max_price is not None:
            if product["price"] > max_price:
                check = False
        if check:
            find_product.append(product)
    return find_product