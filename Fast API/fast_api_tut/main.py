from fastapi import FastAPI
from fast_api_tut.product import products
from fast_api_tut.dtos import ProductDTO

app = FastAPI()


@app.get("/")
def home():
     return "Welcome to FastAPI series !"


@app.get("/products")
def get_products():
     return products


# path params
@app.get("/products/{products_id}")
def get_one_products(products_id:int):
     ## if product available with the id, return product, else return error message.

     for oneProduct in products:
          if oneProduct.get("id") == products_id:
               return oneProduct
     return {
          "error": "Product not Found for this ID."
     }


## query params
@app.get("/greet")
def greet_user(request:Request):
     query_params = dict(request.query_params)

     return {
          "greet": f"Hello {query_params.get("name")}, Your age is {query_params.get("age")}?"
     }


## differant type of HTTP Methods

@app.post("/create_product")
def create_product(product_data:ProductDTO):
     product_data = product_data.model_dump()
     products.append(product_data)
     print(product_data)
     return {"status":"Product Created Successfully....", "data":products}

@app.put("/update_product/{product_id}")
def update_product(product_data:ProductDTO, product_id:int):

     for index, oneProduct in enumerate(products):
          if oneProduct.get("id") == product_id:
               products[index] = product_data
     return {"status":"Product updated successfully..", "product":product_data}


     return {
          "error":"Product not Found for this ID."
     }


@app.delete("/delete_product/{product_id}")
def delete_product(product_id:int):
     for index, oneProduct in enumerate(products):
               if oneProduct.get("id") == product_id:
                    delete_product = products.pop(index)
     return { "status":"Product delete successfully..", "product":delete_product}

     return {
               "error":"Product not Found for this ID."
          }

## how to validate data. - DTOS.
## How to call different HTTP Methods. - Any TOOL ?