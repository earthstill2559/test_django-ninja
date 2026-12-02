from ninja import Router
from django.shortcuts import get_object_or_404
from .models import Product
from .schema import ProductCreateSchema, ProductUpdateSchema,ProductUpdateSchema

router = Router()

@router .post("/", response=ProductCreateSchema)
def create_product(request, data: ProductCreateSchema):
    product = Product.objects.create(
        name=data.name,
        description=data.description,
        price=data.price,
        stock=data.stock
    )
    return product

@router.get("/", response=list[ProductCreateSchema])
def list_products(request):
    products = Product.objects.all()
    return products

@router.get("/{product_id}", response=ProductCreateSchema)
def get_product(request, product_id: int):
    product = get_object_or_404(
        Product, 
        id=product_id
        )
    return product

@router.put("/{product_id}", response=ProductCreateSchema)
def update_product(
    request,
    product_id: int,
    data: ProductUpdateSchema
    ):
    product = get_object_or_404(
        Product, 
        id=product_id
        )
    product.name = data.name
    product.description = data.description
    product.price = data.price
    product.stock = data.stock
    product.save()
    return product

@router.delete("/{product_id}")
def delete_product(request, product_id: int):
    product = get_object_or_404(
        Product, 
        id=product_id
        )
    product.delete()
    return {"message": "Product deleted successfully."}