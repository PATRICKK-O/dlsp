from django.urls import path
from . import views

urlpatterns = [
  path('', views.courses, name='courses'),
  path('mycourses/', views.mycourses, name='mycourses'),
  path('progress/', views.progress, name='progress')
]