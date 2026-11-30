from fastapi import FastAPI
from product import products

app = FastAPI()


@app.get("/")
def home():
     return "Welcome to FastAPI series !"


@app.get("/products")
def get_products():
     return products


# path params
@app.get("/products/{products_id}/{data}")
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
def create_product():
     return {"status":"Product Created Successfully...."}



## how to validate data. - DTOS.
## How to call different HTTP Methods. - Any TOOL ?