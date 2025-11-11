from django.db import models
from django.utils import timezone

class Comment(models.Model):
    comment = models.TextField(null=True,  blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.comment
    
class Book(models.Model):
    comment = models.ForeignKey(Comment,  on_delete=models.CASCADE,  null=True,  blank=True)
    author = models.CharField(max_length=50)
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    has_stock = models.BooleanField(default=False)
    image = models.ImageField(upload_to="book_image/",  null=True,  blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.author 
    
class Like(models.Model):
    book = models.ForeignKey(Book,  on_delete=models.CASCADE,  related_name="book_likes")

    def __str__(self):
        return str(self.book)
