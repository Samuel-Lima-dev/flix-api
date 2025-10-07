from django.urls import path
from . import views

urlpatterns = [
    path('actor/', views.ActorListCreateView.as_view(), name='genre-create-list'),
    path('actor/detail/<int:pk>', views.ActorRetrieveUpdateDestroyView.as_view(), name='actor-detail-view')
]