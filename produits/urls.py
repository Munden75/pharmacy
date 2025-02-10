
from django.urls import path
from . import views
from .views import *
from django.conf import settings
from django.conf.urls.static import static

app_name = "produits"

urlpatterns = [
    # path('', views.index, name = 'index'),
    path('', displayProducts.as_view(), name = 'index'),
    path('ajout/', AddProduct.as_view(), name = 'ajout'),

] + static (settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
