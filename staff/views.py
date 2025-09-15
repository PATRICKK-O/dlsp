from django.shortcuts import render

# Create your views here.
def courses(request):
  return render(request, 'courses.html')

def mycourses(request):
  return render(request, 'mycourses.html')

def progress(request):
  return render(request, 'progress.html')