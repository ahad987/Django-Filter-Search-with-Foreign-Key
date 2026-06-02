from django.urls import path
from myApp.views import *

urlpatterns = [
    path('', home_page, name='home'),
    path('st/', std_page, name='student'),
]
