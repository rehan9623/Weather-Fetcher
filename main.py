import requests

# Function to get weather data
def get_weather(city, api_key):
    """Fetch weather data for a given city using OpenWeatherMap API"""
    base_url = "http://api.openweathermap.org/data/2.5/weather"

    
    # Parameters for the API
    params = {
        "q": city,        # City name
        "appid": api_key, # API key
        "units": "metric" # Get temperature in Celsius
    }

    # Make the request
    response = requests.get(base_url, params=params)

    # Check if city was found
    if response.status_code == 200:
        data = response.json()
        # Extract key information
        weather = {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "description": data["weather"][0]["description"].title(),
            "humidity": data["main"]["humidity"],
            "wind_speed": data["wind"]["speed"]
        }
        return weather
    elif response.status_code == 404:
        return {"error": "City not found. Please check the name and try again."}
    else:
        return {"error": f"API request failed with status code {response.status_code}"}


# --- Main Program ---
API_KEY = "f6de5717b303fc83c96d39108353cf3b"  # Replace with your actual key

print("🌦 Welcome to the Weather App 🌦")
while True:
    city = input("\nEnter city name (or type 'exit' to quit): ").strip()
    
    if city.lower() == "exit":
        print("👋 Thanks for using the Weather App. Goodbye!")
        break

    weather_info = get_weather(city, API_KEY)

    # Display results
    if "error" in weather_info:
        print(f"❌ Error: {weather_info['error']}")
    else:
        print(f"\nWeather in {weather_info['city']}:")
        print(f"🌡 Temperature: {weather_info['temperature']}°C")
        print(f"☁ Condition: {weather_info['description']}")
        print(f"💧 Humidity: {weather_info['humidity']}%")
        print(f"🌬 Wind Speed: {weather_info['wind_speed']} m/s")
