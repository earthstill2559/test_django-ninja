from ninja import Schema, ModelSchema
from .models import Product

class ProductCreateSchema(Schema):
    name        : str
    description : str | None = None
    price       : float
    stock       : int

class ProductUpdateSchema(Schema):
    name        : str
    description : str | None = None
    price       : float
    stock       : int

class ProductOutSchema(ModelSchema):

    class Meta:
        model = Product
        fields = [
            "id",
            "name",
            "price",
            "stock",
        ]


