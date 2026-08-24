# Live Weather Dashboard

A simple live weather dashboard built using Python and Streamlit. The application fetches current weather data from the Open-Meteo API and displays it in an interactive dashboard.

## Features

- Select different cities from a dropdown
- Displays live temperature
- Displays wind speed
- Displays humidity
- Shows the time of the weather reading
- Caches weather data for 10 minutes
- Includes error handling for API and internet issues
- No API key required

## Technologies Used

- Python
- Streamlit
- Requests
- Open-Meteo API

## 📸 How It Works

User selects a city

↓

The app gets the city's latitude and longitude

↓

Python sends a request to the Open-Meteo API

↓

The API returns weather data in JSON format

↓

The app extracts the required data

↓

Streamlit displays the weather information

## Project Structure

```text
Live-Weather-Dashboard/
│
├── 10_weather_solution.py
└── README.md
