"""What comes in and what comes out of the API."""

from typing import Literal

from pydantic import BaseModel, Field

Category = Literal[
    "kitchen", "lighting", "storage", "textiles", "garden", "decoration", "other"
]


class ProductIn(BaseModel):
    """What a person sends to create a product."""

    name: str = Field(min_length=1, max_length=120)
    supplier_text: str = Field(min_length=1, max_length=2000)
    supplier_cost: float = Field(ge=0)
    price: float = Field(gt=0)


class Product(ProductIn):
    """A saved product. It has the cost of the supplier, so it never comes out."""

    id: int


class ProductOut(BaseModel):
    """What anybody can see of a product."""

    id: int
    name: str
    supplier_text: str
    price: float


class SuggestionData(BaseModel):
    """What the model has to answer."""

    description: str = Field(min_length=20, max_length=400)
    category: Category
    tags: list[str] = Field(min_length=2, max_length=5)


class Suggestion(SuggestionData):
    """A saved suggestion. It isn't part of the product: it only points to it."""

    id: int
    product_id: int


class ProductDetail(ProductOut):
    """A product with all its suggestions."""

    suggestions: list[Suggestion]
