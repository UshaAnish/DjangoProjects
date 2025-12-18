from django import forms
from  admin_app .models import *
class RegisterForm(forms.Form):
    username = forms.CharField(max_length=150, label="USERNAME")
    email = forms.EmailField(label="EMAIL")
    password = forms.CharField(widget=forms.PasswordInput, label="PASSWORD")
    confirm_password = forms.CharField(widget=forms.PasswordInput, label="CONFIRM PASSWORD")
    phone = forms.CharField(max_length=15, required=False)
    address = forms.CharField(widget=forms.Textarea, required=False)

class AddCartForm(forms.ModelForm):
    class Meta:
        model = ProductTable
        fields = '__all__'# ✅ includes all fields: name, description, price, stock, etc.
        labels = {
            'name': 'Product Name',
            'description': 'Description',
            'price': 'Price',
            'stock': 'Stock'
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'})
         }

