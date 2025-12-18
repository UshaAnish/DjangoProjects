from django.contrib import admin
from .models import*
# Register your models here.
admin.site.register(UserTable)
admin.site.register(ProductTable)
admin.site.register(OrderTable)
admin.site.register(OrderItem)
