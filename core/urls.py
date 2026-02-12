from django.urls import path 
from core.views import *

app_name = 'core'

urlpatterns = [
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('games/',games,name='games'),
    path('games-detail/<int:id>',games_detail,name='games_detail'),
    
]