from django.db import models

class Recommendation(models.Model):
    customer_id = models.IntegerField()
    recommended_book_id = models.IntegerField()
    score = models.FloatField()  # Confidence score
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Recommendation for Customer {self.customer_id}"
    
    class Meta:
        ordering = ['-score']
