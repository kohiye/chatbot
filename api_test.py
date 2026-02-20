import requests

API_DOMAIN = "https://nominatim.openstreetmap.org/search?"
API_REST = "&format=json&limit=1"

FORECAST_PRE = "http://www.7timer.info/bin/civil.php?"
FORECAST_POST = "&ac=0&lang=en&unit=metric&output=internal&tzshift=0"

key = "d3cf127b87324f4fa40143600252305"

CURRENT_PRE = f"http://api.weatherapi.com/v1/current.json?key={key}&aqi=no&"
#http://api.weatherapi.com/v1/current.json?key=d3cf127b87324f4fa40143600252305&q=Kemerovo&aqi=no

IMAGE_PRE = "https://www.7timer.info/bin/astro.php?"
IMAGE_POST = "&ac=0&lang=en&unit=metric&output=internal&tzshift=0"

#export function getCurrentWeather(json){
#    return new CurrentWeather(json.current.temp_c, json.current.feelslike_c, json.current.condition.icon, json.current.condition.text);
#}
# const url = `http://api.weatherapi.com/v1/forecast.json?key=${key}&q=${location}&days=3&aqi=no&alerts=no`

def geocode(location_name:str):
    request = API_DOMAIN + f"q={location_name.replace(" ", "%")}" + API_REST
    r:requests.Response = requests.get(request, headers={'User-Agent': 'A little telegram bot.'})
    data = r.json()[0]
    return float(data['lat']), float(data['lon'])

def fetch_forecast(coords : tuple[float, float]):
    request = FORECAST_PRE + f"lon={coords[1]}&lat={coords[0]}" + FORECAST_POST
    r:requests.Response = requests.get(request, headers={'User-Agent': 'A little telegram bot.'})
    data = r.json()
    print(data)

def fetch_current(coords : tuple[float, float]):
    request = CURRENT_PRE + f"q={coords[0]},{coords[1]}"
    r:requests.Response = requests.get(request, headers={'User-Agent': 'A little telegram bot.'})
    data = r.json()
    return f'''
    Current weather in {data['location']['name']}:
    temperature: {data['current']['temp_c']}°C;
    condition: {data['current']['condition']['text']};
    wind speed: {data['current']['wind_kph']} km/h ; direction: {data['current']['wind_dir']};
    pressure: {data['current']['pressure_mb']} mb;
    humidity: {data['current']['humidity']}%;
    '''
