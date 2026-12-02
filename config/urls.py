"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from ninja import NinjaAPI
from products.api import router as product_router
from ninja.errors import HttpError

api = NinjaAPI()
api.add_router('/products',product_router)

@api.exception_handler(HttpError)
def http_error_handler(request, exc):
    return api.create_response(
        request,
        {"success": False, 
         "message": str(exc),
         "status": exc.status_code
         },
         
        status=exc.status_code,
    )

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/',api.urls)
]
