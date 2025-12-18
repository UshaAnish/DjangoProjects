"""
URL configuration for ecom_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from .import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('user_list',views.users,name="user"),
    path('product_list',views.products,name="product_list"),
    path('order_list',views.orders,name="order_list"),
    path('orderitem_list',views.items,name="orderitem"),
    path('admin_view',views.admin_view,name="admin_view"),
    path('user_dashboard', views.user_dashboard, name='user_dashboard'),
    path('base',views.base_page,name="base"),
    path('adminpanel/', views.admin_panel, name='admin_panel'),
    path('delete_product/<int:id>/', views.delete_product, name='delete_product'),
    path('update_order_status/<int:id>/', views.update_order_status, name='update_order_status'),
    path('delete_order/<int:id>/', views.delete_order, name='delete_order'),
    path('add_product/', views.add_product, name='add_product'),
    path('edit_product/<int:id>/', views.edit_product, name='edit_product'),
    path('delete_product/<int:id>/', views.delete_product, name='delete_product'),

]
