
from django.forms import ModelForm

from .models import Products
from django import forms

class AddProducts(ModelForm):

    class Meta:
        model = Products
        fields = [
            'name', 'category', 'price', 'quantity', 'description', 'expirydate', 'image'
        ]

        widgets = {
            'name' : forms.TextInput(
                attrs = {
                    'placeholder' : 'Entrez le nom du produit',
                    'class' : 'form-control'
                }
            ),
            'category' : forms.Select(
                attrs = {
                    'class' : 'form-control'
                }
            ),
            'price' : forms.NumberInput(
                attrs= {
                    'placeholder' : 'Entrez le prix du produit',
                    'class' : 'form-control'
                }
            ),
            'quantity' : forms.NumberInput(
                attrs= {
                    'placeholder' : 'Entrez la quantité',
                    'class' : 'form-control'
                }
            ),
            'description' : forms.Textarea(
                attrs= {
                    'placeholder' : 'Description',
                    'class' : 'form-control',
                    'rows' : 4
                }
            ),
            'expirydate' : forms.DateInput(
                attrs= {
                    'placeholder' : 'Date d expiration',
                    'class' : 'form-control',
                    'type' : 'date'
                }
            ),
            'image' : forms.FileInput(
                attrs= {
                    'class' : 'form-control-file'
                }
            ),
        }

        def __init__(self, *args, **kwargs):
            
            super(AddProducts, self).__init__(*args, **kwargs)

            self.fields['name'].error_messages = {
                'required' : 'le nom est obligatoire',
                'invalid' : 'ajouter le nom du produit'
            }
            self.fields['category'].error_messages = {
                'required' : 'la catégorie est obligatoire',
                'invalid' : 'ajouter la catégorie du produit'
            }
            self.fields['price'].error_messages = {
                'required' : 'le prix est obligatoire',
                'invalid' : 'ajouter le prix du produit'
            }
            self.fields['quantity'].error_messages = {
                'required' : 'la quantité est obligatoire',
                'invalid' : 'ajouter la quantité du produit'
            }
            self.fields['expirydate'].error_messages = {
                'required' : 'la date est obligatoire',
                'invalid' : 'ajouter la date d expiration du produit'
            }