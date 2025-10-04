from rest_framework import generics
from .serializers import ReviewSerializer
from .models import Review

class ReviewListCreateView(generics.ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

class ReviewRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset =Review.objects.all()
    serializer_class = ReviewSerializer
