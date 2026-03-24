from django.urls import path
from . import views

app_name = 'weather' #namespace

urlpatterns = [
    path('', views.index, name='index'), #root of the app
    path('weather/<str:city>/', views.weather_detail, name='detail'), #dynamic URL for city weather
    path('history/', views.history, name='history'), #URL for weather history
    path('fetch/', views.fetch_weather, name='fetch'), #URL to trigger fetching weather data
]

