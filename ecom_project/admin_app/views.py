from django.shortcuts import render,redirect
from django.shortcuts import render
from .models import *

# Create your views here.
def base_page(request):
    return render(request, 'base.html')
def user_dashboard(request):
    return render(request, 'user_dashboard.html')
def users(request):
    user=UserTable.objects.all()
    return render(request,'user_list.html',{'us':user})
def products(request):
    products=ProductTable.objects.all()
    return render(request,'product_list.html',{'products':products})
def orders(request):
    orders=OrderTable.objects.select_related('user')
    return render(request,'order_list.html',{'orders':orders})
def items(request):
    items=OrderItem.objects.select_related('product').prefetch_related('order')
    return render(request,'orderitems_list.html',{'items':items})

def admin_view(request):
    user_t=UserTable.objects.all()
    order_t=OrderTable.objects.all()
    prod_t=ProductTable.objects.all()
    item_t=OrderItem.objects.all()

    return render(request,'admin_dashboard.html',{'us':user_t,'or':order_t,'pr':prod_t,'it':item_t})

def user_dashboard(request):
    return render(request, 'user_dashboard.html')

def update_order_status(request, id):
    order = OrderTable.objects.get(id=id)
    if request.method == "POST":
        order.status = request.POST['status']
        order.save()
        return redirect('order_list')
    return render(request, 'update_order.html', {'order': order})

def delete_order(request, id):
    OrderTable.objects.get(id=id).delete()
    return redirect('order_list')

def admin_panel(request):
    return render(request, 'admin_panel.html')

# def delete_product(request, id):
#     ProductTable.objects.get(id=id).delete()
#     return redirect('product_list')

def add_product(request):
    if request.method == "POST":
        ProductTable.objects.create(
            name=request.POST['name'],
            description=request.POST['description'],
            price=request.POST['price'],
            stock=request.POST['stock']
        )
        return redirect('product_list')
    return render(request, 'add_product.html')


def edit_product(request, id):
    product = ProductTable.objects.get(id=id)
    if request.method == "POST":
        product.name = request.POST['name']
        product.description = request.POST['description']
        product.price = request.POST['price']
        product.stock = request.POST['stock']
        product.save()
        return redirect('product_list')
    return render(request, 'edit_product.html', {'product': product})

def delete_product(request, id):
    ProductTable.objects.get(id=id).delete()
    return redirect('product_list')

def delete_order(request, id):
    OrderTable.objects.get(id=id).delete()
    return redirect('order_list')




