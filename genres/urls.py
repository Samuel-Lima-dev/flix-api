from django.urls import path
from . import views

urlpatterns = [
    path('genre/', views.GenreListCreateView.as_view(), name='genre-create-list'),
    path('genre/detail/<int:pk>', views.GenreRetrieveUpdateDestroyView.as_view(), name='genre-detail-view')
]