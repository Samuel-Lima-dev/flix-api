from django.contrib import admin
from django.urls import path
from genres.views import GenreListCreateView, GenreRetrieveUpdateDestroyView
from actors.views import ActorListCreateView, ActorRetrieveUpdateDestroyView
from movies.views import MovieListCreateView, MovieRetrieveUpdateDestroyView
from reviews.views import ReviewListCreateView, ReviewRetrieveUpdateDestroyView

urlpatterns = [
    path('admin/', admin.site.urls),

    path('genre/', GenreListCreateView.as_view(), name='genre-create-list'),
    path('genre/detail/<int:pk>', GenreRetrieveUpdateDestroyView.as_view(), name='genre-detail-view' ),

    path('actor/', ActorListCreateView.as_view(), name='actor-create-list'),
    path('actor/detail/<int:pk>', ActorRetrieveUpdateDestroyView.as_view(), name='actor-detail-view'),

    path('movie/', MovieListCreateView.as_view(), name='movie-create-list'),
    path('movie/detail/<int:pk>', MovieRetrieveUpdateDestroyView.as_view(), name='movie-detail-view'),

    path('review/', ReviewListCreateView.as_view(), name='reviews-create-list'),
    path('review/detail/<int:pk>', ReviewRetrieveUpdateDestroyView.as_view(), name='review-detail-view'),

    
]
