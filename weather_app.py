"""
Simple Live Weather Dashboard

This Streamlit app shows the current temperature,
wind speed, and humidity for a selected city.

It uses the Open-Meteo API, which does not require
an API key.

Run the app using:
    python -m streamlit run 10_weather_solution.py
"""

import requests
import streamlit as st


# ---------------- API URL ----------------

URL = "https://api.open-meteo.com/v1/forecast"


# ---------------- CITIES ----------------
# City name: (latitude, longitude)

CITIES = {
    "Amritsar": (31.63, 74.87),
    "Chandigarh": (30.7333, 76.7794),
    "Bangalore": (12.9716, 77.5946),
    "Kolkata": (22.5726, 88.3639),
    "Jaipur": (26.9124, 75.7873),
    "Chennai": (13.0827, 80.2707),
    "Hyderabad": (17.3850, 78.4867),
}


# ---------------- FUNCTION ----------------

@st.cache_data(ttl=600)
def get_weather(latitude, longitude):
    """
    Get current weather data from the Open-Meteo API.

    The result is cached for 10 minutes.
    """

    try:
        response = requests.get(
            URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,wind_speed_10m,relative_humidity_2m"
            },
            timeout=10
        )

        # Check for API errors
        response.raise_for_status()

        # Convert JSON response into Python dictionary
        return response.json()

    except requests.exceptions.Timeout:
        st.error("Request timed out. Please check your internet.")
        return {}

    except requests.exceptions.ConnectionError as error:
        st.error(f"Could not connect to the weather API:{error}")
        return {}

    except Exception as error:
        st.error(f"Something went wrong: {error}")
        return {}


# ---------------- STREAMLIT UI ----------------

st.title("Live Weather Dashboard")

st.write("Select a city to see its current weather.")


# City dropdown
city = st.selectbox(
    "Select a city",
    list(CITIES.keys())
)


# Get latitude and longitude of selected city
latitude, longitude = CITIES[city]


# ---------------- API CALL ----------------

weather_data = get_weather(latitude, longitude)



# ---------------- DISPLAY WEATHER ----------------

if weather_data and "current" in weather_data:

    # Get current weather information
    current = weather_data["current"]

    # Create three columns
    col1, col2, col3 = st.columns(3)

    # Temperature
    with col1:
        st.metric(
            "Temperature",
            f"{current['temperature_2m']} °C"
        )

    # Wind speed
    with col2:
        st.metric(
            "Wind Speed",
            f"{current['wind_speed_10m']} km/h"
        )

    # Humidity
    with col3:
        st.metric(
            "Humidity",
            f"{current['relative_humidity_2m']}%"
        )

    # Timestamp
    st.caption(
        f"Reading taken at: {current['time']}"
    )

else:
    st.warning("No weather data available. Please try again.")