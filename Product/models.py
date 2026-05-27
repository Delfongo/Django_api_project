from django.db import models

# Create your models here.

class Product(models.Model):
    product_id = models.PositiveBigIntegerField(
        unique=True, null=True, blank=True, editable=False
    )
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2) 
    description = models.TextField(blank=True, null=True) 
    quantity = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True) # زمان ثبت محصول (خودکار)

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)

        if is_new and self.product_id != self.pk:
            self.product_id = self.pk
            Product.objects.filter(pk=self.pk).update(product_id=self.pk)

    def __str__(self):
        return self.name
