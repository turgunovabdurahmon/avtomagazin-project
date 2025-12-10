from django.db import models

# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=225, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



class Products(models.Model):
    name = models.CharField(max_length=225, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    image = models.ImageField(upload_to="products/")
    star = models.IntegerField(default=5)
    created_at = models.DateTimeField(auto_now_add=True)



    def __str__(self):
        return self.name



