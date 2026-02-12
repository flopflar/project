from django.shortcuts import render

from core.models import *

def home(request):
    news = News.objects.all()
    games = Games.objects.first()
    context = {
        'news': news,
        'games': games,
    }
    return render(request, 'index2.html',context)

def about(request):
    return render(request, 'index3.html')

def games(request):
    games = Games.objects.all()
    context = {

        'games': games,
        }
    return render(request, 'index4.html',context)
    
def games_detail(request,id):
    games = Games.objects.get(id=id)
    game = Games.objects.order_by('-id')[:3]

    context = {
        'games':games,
        'game':game
    }
    return render(request, 'games-page.html',context)





# Create your views here.
