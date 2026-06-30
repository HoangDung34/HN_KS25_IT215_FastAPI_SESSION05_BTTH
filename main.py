from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]

class productCreate(BaseModel):
    id: int
    name: str
    price: float

@app.post("/products")
def add_product(product: productCreate):
    if product.name.strip() == "":
        return {"message": "name không được rỗng"}
    
    if product.price <= 0:
        return {"message": "price phải lớn hơn 0"}
    
    new_product = {"id": len(products) + 1, "name": product.name, "price": product.price}

    products.append(new_product)

    return {"message": f"Thêm thành công sản phẩm {new_product}"}

@app.get("/products")
def get_product():
    return products

@app.delete("/products/{product_id}")
def del_product(product_id: int):
    for pdct in products:
        if pdct['id'] == product_id:
            products.remove(pdct)
            return {"message": f"đã xóa thành công sản phẩm có ID {product_id}"}
        
    return {"message": f"Không tìm thấy sản phẩm có ID {product_id}"}
