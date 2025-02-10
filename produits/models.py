from django.db import models

class Categories(models.Model):
    name = models.CharField(max_length=300)

    def __str__(self):
        return self.name

class Products(models.Model):
    name = models.CharField(max_length=300)
    category = models.ForeignKey(Categories, on_delete=models.CASCADE)
    price = models.IntegerField()
    quantity = models.PositiveIntegerField(default=1)
    description = models.TextField()
    productdate = models.DateTimeField(auto_now_add=True)
    expirydate = models.DateField()
    image = models.ImageField(null=True, blank=True, upload_to='media/')

    class Meta:
        ordering = ['-productdate']

    def statut_quantity(self):
        if self.quantity == 0:
            return 'red'
        elif self.quantity <= 10:
            return 'orange'
        else:
            return 'green'
        
    def __str__(self):
        return self.name

class Customers(models.Model):
    name = models.CharField(max_length=250)
    
    def __str__(self):
        return self.name

class Sales(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    saledate = models.DateTimeField(auto_now_add=True)
    quantity = models.PositiveIntegerField(default=1)
    customer = models.CharField(max_length=250)
    amount = models.DecimalField(max_digits=13, decimal_places=2)

    def __str__(self):
        return self.product
    
class Receipts(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    customer = models.ForeignKey(Customers, on_delete=models.CASCADE)
    amount = models.ForeignKey(Sales, on_delete=models.CASCADE)
    cmddate = models.DateTimeField(auto_now_add=False)

    def __str__(self):
        return f"Le recu de {self.customer.customer}"
