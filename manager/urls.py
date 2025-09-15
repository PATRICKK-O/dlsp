from django.urls import path
from . import views

urlpatterns = [
  path('', views.manage_courses, name='manage_courses'),
  path('learners/', views.manage_learners, name='manage_learners')
]