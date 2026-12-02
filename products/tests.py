from django.test import TestCase
from .models import Product
import json

class ProductModelTestCase(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name="Test Product",
            description="This is a test product.",
            price=9.99,
            stock=100
        )

    def test_product_creation(self):
        self.assertEqual(self.product.name, "Test Product")
        self.assertEqual(self.product.description, "This is a test product.")
        self.assertEqual(self.product.price, 9.99)
        self.assertEqual(self.product.stock, 100)

    def test_product_str_method(self):
        self.assertEqual(str(self.product), "Test Product")


class ProductAPITest(TestCase):

    def setUp(self):
        self.product = Product.objects.create(
            name="Keyboard",
            description="Mechanical Keyboard",
            price=1200,
            stock=10
        )

    # GET - List Products
    def test_get_products(self):
        response = self.client.get("/api/products/")

        self.assertEqual(response.status_code, 200)

    # GET - Product Detail
    def test_get_product_detail(self):
        response = self.client.get(
            f"/api/products/{self.product.id}"
        )

        self.assertEqual(response.status_code, 200)

        data = response.json()
        self.assertEqual(data["name"], "Keyboard")

    # POST - Create Product
    def test_create_product(self):
        data = {
            "name": "Mouse",
            "description": "Wireless Mouse",
            "price": 500,
            "stock": 20
        }

        response = self.client.post(
            "/api/products/",
            data=json.dumps(data),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)

        self.assertTrue(
            Product.objects.filter(name="Mouse").exists()
        )

    # PUT - Update Product
    def test_update_product(self):
        data = {
            "name": "Updated Keyboard",
            "description": "New Keyboard",
            "price": 1500,
            "stock": 15
        }

        response = self.client.put(
            f"/api/products/{self.product.id}",
            data=json.dumps(data),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)

        self.product.refresh_from_db()

        self.assertEqual(
            self.product.name,
            "Updated Keyboard"
        )

    # DELETE - Delete Product
    def test_delete_product(self):
        response = self.client.delete(
            f"/api/products/{self.product.id}"
        )

        self.assertEqual(response.status_code, 200)

        self.assertFalse(
            Product.objects.filter(
                id=self.product.id
            ).exists()
        )