from django.urls import path
from .views import BrandView, CarView

urlpatterns = [
    path('brands/', BrandView.as_view(), name='brand-list'),
    path('brands/<int:pk>/', BrandView.as_view(), name='brand-detail'),
    path('cars/', CarView.as_view(), name='car-list'),
    path('cars/<int:pk>/', CarView.as_view(), name='car-detail'),
]