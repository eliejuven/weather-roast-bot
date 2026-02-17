#!/usr/bin/env python3
"""
weather_roast.py
Get the weather for a city, roast it, and suggest an outfit.
"""
import sys
import requests

# --- Roast logic ---
def generate_roast(temp, wind, precip):
    jokes = []
    if temp < 0:
        jokes.append("Colder than your ex's heart.")
    elif temp < 10:
        jokes.append("Bundle up, it's chillier than your social life.")
    elif temp < 20:
        jokes.append("Not bad, but don't put away the jacket yet.")
    elif temp < 30:
        jokes.append("Comfortable – try not to sweat your problems today.")
    else:
        jokes.append("Hotter than your take on pineapple pizza.")
    
    if wind > 40:
        jokes.append("Windy enough to ruin any good hair day.")
    
    if precip is not None and precip > 60:
        jokes.append("Bring an umbrella, unless you enjoy existential sogginess.")
    elif precip is not None and precip > 30:
        jokes.append("Chance of rain: your optimism will be tested.")
    return " ".join(jokes)

# --- Outfit logic ---
def outfit_recommendation(temp, precip):
    if temp < 0:
        outfit = "Thermal everything, scarf, gloves, and the thickest coat you own."
    elif temp < 10:
        outfit = "Coat, sweater, and shoes that won't let your toes freeze."
    elif temp < 20:
        outfit = "Light sweater or jacket, jeans, maybe a hat."
    elif temp < 28:
        outfit = "T-shirt, maybe shorts, but keep a hoodie around."
    else:
        outfit = "Thin shirt, shorts, iced drink. Optional: portable fan."
    if precip is not None and precip > 40:
        outfit += " Don't forget an umbrella or raincoat!"
    return outfit

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 weather_roast.py 'City Name'")
        sys.exit(1)
    city = " ".join(sys.argv[1:]).strip()
    # 1. Geocoding
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
    geo_resp = requests.get(geo_url)
    if geo_resp.status_code != 200:
        print("Failed to contact geocoding API.")
        sys.exit(1)
    geo = geo_resp.json()
    try:
        lat = geo['results'][0]['latitude']
        lon = geo['results'][0]['longitude']
        resolved_name = geo['results'][0]['name']
    except Exception:
        print("Couldn't find that city. Try a more common name.")
        sys.exit(1)
    # 2. Weather
    weather_url = (
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
        "&current_weather=true&hourly=precipitation_probability&forecast_days=1&timezone=auto"
    )
    weather_resp = requests.get(weather_url)
    if weather_resp.status_code != 200:
        print("Failed to contact weather API.")
        sys.exit(1)
    weather = weather_resp.json()
    current = weather.get('current_weather', {})
    temp = current.get('temperature')
    wind = current.get('windspeed')
    precip = None
    # Try to get precipitation probability for the current hour, if available
    try:
        precip_idx = weather['hourly']['time'].index(current['time'])
        precip = weather['hourly']['precipitation_probability'][precip_idx]
    except Exception:
        pass
    print(f"City: {resolved_name}\nTemperature: {temp}°C\nWindspeed: {wind} km/h")
    if precip is not None:
        print(f"Precipitation probability: {precip}%")
    # Summary, roast, outfit
    print("")
    print("Summary:")
    print(f"It's {temp}°C and windy at {wind} km/h in {resolved_name}.")
    print("")
    print("Roast:")
    print(generate_roast(temp, wind, precip))
    print("")
    print("Outfit Recommendation:")
    print(outfit_recommendation(temp, precip))

if __name__ == "__main__":
    main()
