from django.shortcuts import render, redirect

# Create your views here.
from .dependencies import get_weather_service
from django.http import JsonResponse


def index(request):
    """_summary_

    Home page with search form.
    Args:
        request (_type_): _description_
    """
    return render(request, 'weather/index.html')

def weather_detail(request, city):
    """_summary_

    Display weather for specific city.
    Args:
        request (_type_): _description_
        city (_type_): _description_
    """
    service = get_weather_service() #creates new weather service object
    records = service.get_weather_by_city(city)
    
    context = {
        'city' : city,
        'records' : records,
    } #dictionary that passes data to template, keys become variable names
    return render(request, 'weather/weather_detail.html', context)

def history(request):
    """_summary_

    Display all weather records.
    Args:
        request (_type_): _description_
    """
    service = get_weather_service()
    records = service.get_all_weather_records()
    
    context = {'records' : records}
    return render(request, 'weather/history.html', context)

def fetch_weather(request):
    """_summary_

    Trigger weather fetch for cities.
    Writes data then redirects. 
    Args:
        request (_type_): _description_
    """
    if request.method == 'POST':
        city = request.POST.get('city')
        service = get_weather_service()
        service.fetch_and_store_weather([city]) #calls an external weather api for that city
        return redirect('weather:detail', city=city) #redirects to detail page to show the fetched weather data

    return redirect('weather:index')

