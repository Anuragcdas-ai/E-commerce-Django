from django.db import models

class Product(models.Model):
    title=models.CharField(max_length=100)
    selling_price=models.FloatField()
    discounted_price=models.FloatField()
    description=models.TextField()
    composition=models.TextField()
    prodapp=models.TextField(default='')
    category=models.CharField


