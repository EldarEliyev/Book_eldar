from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Book,  Like
from .serializers import BookSerializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi


@swagger_auto_schema(
    method="post",
    operation_description="Kitaba like elave edir ve ya silir.",
    responses={200: openapi.Response("Like status",  schema=openapi.Schema(type=openapi.TYPE_OBJECT,  properties={"message": openapi.Schema(type=openapi.TYPE_STRING), "like_count": openapi.Schema(type=openapi.TYPE_INTEGER)}))}
)

@api_view(["POST"])
def toggle_like(request, pk):
    book_item = get_object_or_404(Book, pk=pk)
    like = Like.objects.filter(book=book_item).first()

    if like:
        like.delete()
        message = "Like removed"
    else:
        Like.objects.create(book=book_item)
        message = "Like added successfully Book"
    return Response({"message": message,  "like_count": book_item.book_likes.count()})

@swagger_auto_schema(
    method="get",
    operation_description="Butun kitablari siyahi seklinde qaytarir.",
    responses={200: BookSerializer(many=True)}
)
@api_view(["GET"])
def book_list(request):
    book = Book.objects.all()
    serializer = BookSerializer(book, many=True)
    return Response(serializer.data)

@swagger_auto_schema(
    method="post",
    operation_description="Yeni kitab yaradir.",
    request_body=BookSerializer,
    responses={201: BookSerializer}
)

@api_view(["POST"])
def create_book(request):
    serializer = BookSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,  status=status.HTTP_201_CREATED)
    return Response(serializer.errors,  status=status.HTTP_400_BAD_REQUEST)

@swagger_auto_schema(
    method="get",
    operation_description="Kitabin detallarini gosterir.",
    responses={200: BookSerializer,  404: "Not found"}
)

@api_view(["GET"])
def book_detail(request, pk):
    book_item = get_object_or_404(Book,  pk=pk)
    serializer = BookSerializer(book_item)
    return Response(serializer.data)

@swagger_auto_schema(
    method="put",
    operation_description="Kitabi tam yenileyir.",
    request_body=BookSerializer,
    responses={200: BookSerializer}
)

@api_view(["PUT"])
def update_book(request,  pk):
    book_item = get_object_or_404(Book,  pk=pk)
    serializer = BookSerializer(book_item,  data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors,  status=status.HTTP_400_BAD_REQUEST)


@swagger_auto_schema(
    method="patch",
    operation_description="Kitabi qismən yeniləyir.",
    request_body=BookSerializer,
    responses={200: BookSerializer}
)
@api_view(["PATCH"])
def partial_update_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    serializer = BookSerializer(book, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@swagger_auto_schema(
    method="delete",
    operation_description="Xəbəri silir.",
    responses={204: "Deleted"}
)
@api_view(["DELETE"])
def delete_book(request, pk):
    book_item = get_object_or_404(Book, pk=pk)
    book_item.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)



@swagger_auto_schema(
    method="get",
    manual_parameters=[
        openapi.Parameter(
            "keyword", openapi.IN_PATH, description="Axtaris sozu", type=openapi.TYPE_STRING
        ),
    ],
    operation_description="Basliga gore axtaris aparir.",
    responses={200: BookSerializer(many=True)}
)

@api_view(["GET"])
def search_book(request, keyword):
    book_item = Book.objects.filter(title__icontains=keyword)
    serializer = BookSerializer(book_item,  many=True)
    return Response(serializer.data)



@swagger_auto_schema(
    method="get",
    operation_description="Ən son kitabi qaytarir.",
    responses={200: BookSerializer}
)
@api_view(["GET"])
def book_latest(request):
    news_item = Book.objects.order_by("-created_at").first()
    if news_item:
        serializer = BookSerializer(news_item)
        return Response(serializer.data)
    return Response({"detail": "No news found."}, status=status.HTTP_404_NOT_FOUND)



@swagger_auto_schema(
    method="get",
    operation_description="kitabin ümumi sayini qaytarir.",
    responses={200: openapi.Response("Count", schema=openapi.Schema(type=openapi.TYPE_OBJECT, properties={
        "count": openapi.Schema(type=openapi.TYPE_INTEGER)
    }))}
)
@api_view(["GET"])
def news_count(request):
    count = Book.objects.count()
    return Response({"count": count})


@swagger_auto_schema(
    method="delete",
    operation_description="Butun xeberleri silir.",
    responses={204: "All news deleted."}
)
@api_view(["DELETE"])
def delete_all_news(request):
    Book.objects.all().delete()
    return Response(status=status.HTTP_204_NO_CONTENT)

