from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    description = models.TextField(blank=True, default='')
    genre = models.CharField(max_length=100, blank=True, default='')
    isbn = models.CharField(max_length=20, blank=True, default='')
    publisher_id = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.title