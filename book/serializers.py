from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    like_count = serializers.SerializerMethodField()

    class Meta:
        model = Book 
        fields = ["id", "comment", "title", "author", "description", "like_count",   "price"]  # <-- like_count əlavə edildi

    def get_like_count(self, obj):
        return obj.book_likes.count()
