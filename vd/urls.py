from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.home, name='Home'),
    path('about/', views.about_us, name='AboutUs'),
    path('our_product/', views.our_product, name='Our Product'),
    path('contact/', views.contact, name='Contact'),  # Corrected trailing slash
    path('spices/', views.spices, name='Spices'),
    path('dry_fruits/', views.dry_fruits, name='Dry Fruits'),
    path('other_products/', views.other_products, name='Other Products'),
    path('export_corner/', views.export_corner, name='Export Corner'),
#     path('', views.signup, name='signup'),
#     path('login/', views.login, name='login'),

# ]   
]