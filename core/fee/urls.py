from django.urls import path
from .views import fee_home

app_name = 'fee'

urlpatterns = [
    path('', fee_home, name='home'),
]
