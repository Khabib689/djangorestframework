from django.db import models

# Create your models here.
class Mahsulotlar(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    in_stock = models.BooleanField()


    def str(self):
        return self.name

    class Meta:
        verbose_name = 'mahsulot'
        verbose_name_plural = 'mahsulotlar'