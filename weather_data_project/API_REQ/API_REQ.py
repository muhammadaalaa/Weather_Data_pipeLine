import requests

# api_KEY = '2af05036bd0288b41bed0eb98eb8ee0c'
api_url = f"http://api.weatherstack.com/current?access_key=1f5a7c0561db046012770ea0ef26c11c&query=New%20York"
# api_url = f"http://api.weatherstack.com/current?access_key=1f5a7c0561db046012770ea0ef26c11c&query=Egypt"

def fetch_weather_data(api_url):
    try:
        response =requests.get(api_url)
        response.raise_for_status()  # Raise an error for bad responses
        print('api response received')
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None


data = fetch_weather_data(api_url)
print(data)

# def mock_featch_Data():
#     #  return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2025-12-09 15:47', 'localtime_epoch': 1765295220, 'utc_offset': '-5.0'}, 'current': {'observation_time': '08:47 PM', 'temperature': -1, 'weather_code': 113, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0001_sunny.png'], 'weather_descriptions': ['Sunny'], 'astro': {'sunrise': '07:09 AM', 'sunset': '04:28 PM', 'moonrise': '09:53 PM', 'moonset': '11:17 AM', 'moon_phase': 'Waning Gibbous', 'moon_illumination': 78}, 'air_quality': {'co': '243.85', 'no2': '49.15', 'o3': '28', 'so2': '8.35', 'pm2_5': '10.15', 'pm10': '10.85', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 14, 'wind_degree': 189, 'wind_dir': 'S', 'pressure': 1020, 'precip': 0, 'humidity': 31, 'cloudcover': 0, 'feelslike': -5, 'uv_index': 0, 'visibility': 16, 'is_day': 'yes'}}
#      return fetch_weather_data(api_url)