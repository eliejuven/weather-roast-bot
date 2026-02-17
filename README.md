# weather-roast-bot

A Python CLI tool that:
- shows a weather summary for any city,
- roasts the weather (humorous insult),
- recommends what to wear.

## Features
- Uses [Open-Meteo](https://open-meteo.com/) (free, no API key needed)
- Works anywhere in the world
- Output includes:
  - Temperature (°C)
  - Windspeed (km/h)
  - Precipitation probability (if available)
  - A snarky roast of the weather
  - Outfit advice

## Usage

```bash
python3 weather_roast.py "City Name"
```
Examples:
```bash
python3 weather_roast.py Paris
python3 weather_roast.py "New York"
python3 weather_roast.py Tokyo
```

## Requirements
- Python 3.7+
- `requests` (install with `pip install requests`)

## Example Output
```
City: Paris
Temperature: 7°C
Windspeed: 12 km/h
Precipitation probability: 70%

Summary:
It's 7°C and windy at 12 km/h in Paris.

Roast:
Bundle up, it's chillier than your social life. Chance of rain: your optimism will be tested.

Outfit Recommendation:
Coat, sweater, and shoes that won't let your toes freeze. Don't forget an umbrella or raincoat!
```

---
MIT Licensed.