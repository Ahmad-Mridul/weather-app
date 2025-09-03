from django.shortcuts import render
import json
import urllib.request

# Create your views here.
def weather(request):
    context = {}  # Initialize context outside the if-else block

    if request.method == 'POST':
        city = request.POST.get('city')  # Use get() to avoid KeyError if 'city' is not provided

        if city:  # Check if city is provided
            try:
                res = urllib.request.urlopen(f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid=5270be8286d146392d0dff7256e57202').read()
                json_data = json.loads(res)

                context = {
                    'code': str(json_data['sys']['country']),
                    'coordinate': str(json_data['coord']['lon']) + " " + str(json_data['coord']['lat']),
                    'temp': str(json_data['main']['temp']),
                    'pressure': str(json_data['main']['pressure']),
                    'humidity': str(json_data['main']['humidity']),
                }
            except Exception as e:
                context['error'] = f"Error fetching weather data: {str(e)}"
        else:
            context['error'] = 'Please enter a city name.'

    return render(request, 'weather.html', context)
