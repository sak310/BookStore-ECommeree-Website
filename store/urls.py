from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),

    # CRUD
    path('add/', views.add_book, name='add_book'),
    path('update/<int:id>/', views.update_book, name='update_book'),
    path('delete/<int:id>/', views.delete_book, name='delete_book'),
    
    path('increase/<int:id>/', views.increase_qty),
    path('decrease/<int:id>/', views.decrease_qty),
    path('remove/<int:id>/', views.remove_from_cart),

    # Cart
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.view_cart, name='view_cart'),

    # Order
    path('order/', views.place_order, name='place_order'),
    
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('signup/',views.signup, name='signup'),
]