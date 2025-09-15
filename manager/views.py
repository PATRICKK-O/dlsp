from django.shortcuts import render

def manage_courses(request):
  return render(request, 'manage_courses.html')

def manage_learners(request):
  return render(request, 'manage_learners.html')
