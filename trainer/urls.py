from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('get_words/', views.get_words, name='get_words'),
]
