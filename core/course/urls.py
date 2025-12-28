from django.urls import path
from .views import course_home

app_name = 'course'

urlpatterns = [
    path('', course_home, name='home'),
]
