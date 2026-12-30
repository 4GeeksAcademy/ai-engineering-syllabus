"""The catalogue of Trastero: uv run uvicorn main:app --reload."""

from fastapi import FastAPI, HTTPException

from llm import SuggestionError, suggest
from models import Product, ProductDetail, ProductIn, ProductOut, Suggestion

app = FastAPI(title="Trastero catalogue")

# They live in memory: when the server stops, they're lost
PRODUCTS: list[Product] = []
SUGGESTIONS: list[Suggestion] = []


def find_product(product_id: int) -> Product:
    """Return the product with that id, or answer 404."""
    for product in PRODUCTS:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")


@app.post("/products", status_code=201, response_model=ProductOut)
def create_product(data: ProductIn) -> Product:
    """Save a product of a supplier."""
    product = Product(id=len(PRODUCTS) + 1, **data.model_dump())
    PRODUCTS.append(product)
    return product


@app.get("/products", response_model=list[ProductOut])
def list_products() -> list[Product]:
    """Return all the products, without their suggestions."""
    return PRODUCTS


@app.get("/products/{product_id}")
def get_product(product_id: int) -> ProductDetail:
    """Return a product with its suggestions."""
    product = find_product(product_id)
    suggestions = [item for item in SUGGESTIONS if item.product_id == product_id]
    return ProductDetail(**product.model_dump(), suggestions=suggestions)


@app.post("/products/{product_id}/enrich", status_code=201)
async def enrich_product(product_id: int) -> Suggestion:
    """Ask the model for a suggestion and save it. Each request is a paid call."""
    product = find_product(product_id)
    try:
        data = await suggest(product.name, product.supplier_text)
    except SuggestionError as error:
        raise HTTPException(
            status_code=502,
            detail="The model couldn't give a valid suggestion. Try again.",
        ) from error
    suggestion = Suggestion(
        id=len(SUGGESTIONS) + 1, product_id=product.id, **data.model_dump()
    )
    SUGGESTIONS.append(suggestion)
    return suggestion
