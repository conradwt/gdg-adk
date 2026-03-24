import os
from dotenv import load_dotenv

load_dotenv()  # reads variables from a .env file and sets them in os.environ

import datetime
from zoneinfo import ZoneInfo
import requests
from geopy.geocoders import Nominatim
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from us_cities import get_timezone_for_city

# Initialize geocoder
geolocator = Nominatim(user_agent="gdg_weather_agent")

def get_weather(city: str, state: str = None) -> dict:
    """Retrieves the current weather report for a specified US city using NWS API.

    Args:
        city (str): The name of the city for which to retrieve the weather report.
        state (str, optional): The state abbreviation or full name (e.g., 'NY' or 'New York').
                              If provided, helps with disambiguation.

    Returns:
        dict: status and result or error msg.
    """
    if not state:
        return {
            "status": "error",
            "error_message": (
                f"Please specify the state for {city} (e.g., 'New York, NY')."
            ),
        }

    location_str = f"{city}, {state}"

    try:
        # Step 1: Geocode the city/state to coordinates
        location = geolocator.geocode(location_str)
        if not location:
            return {
                "status": "error",
                "error_message": f"Could not find location: {location_str}",
            }

        # Step 2: Get NWS grid point for the coordinates
        points_url = f"https://api.weather.gov/points/{location.latitude},{location.longitude}"
        points_response = requests.get(points_url, timeout=10)
        points_response.raise_for_status()

        points_data = points_response.json()

        # Check if the location is within NWS coverage
        if "properties" not in points_data or "forecast" not in points_data.get("properties", {}):
            return {
                "status": "error",
                "error_message": f"Location {location_str} is not covered by National Weather Service.",
            }

        forecast_url = points_data["properties"]["forecast"]

        # Step 3: Get the actual forecast
        forecast_response = requests.get(forecast_url, timeout=10)
        forecast_response.raise_for_status()

        forecast_data = forecast_response.json()

        if "properties" not in forecast_data or "periods" not in forecast_data["properties"]:
            return {
                "status": "error",
                "error_message": f"Could not retrieve weather data for {location_str}.",
            }

        # Get the current/first period forecast
        current_period = forecast_data["properties"]["periods"][0]

        return {
            "status": "success",
            "report": (
                f"The weather in {location_str} is {current_period['shortForecast']}. "
                f"Temperature: {current_period['temperature']}°{current_period['temperatureUnit']}."
            ),
        }

    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "error_message": f"Error fetching weather data: {str(e)}",
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"An error occurred: {str(e)}",
        }


def get_current_time(city: str, state: str = None) -> dict:
    """Returns the current time in a specified US city.

    Args:
        city (str): The name of the city for which to retrieve the current time.
        state (str, optional): The state abbreviation or full name (e.g., 'NY' or 'New York').
                              If provided, helps with disambiguation.

    Returns:
        dict: status and result or error msg.
    """
    if not state:
        return {
            "status": "error",
            "error_message": (
                f"Please specify the state for {city} (e.g., 'New York, NY' or 'New York, NY')."
            ),
        }

    tz_identifier = get_timezone_for_city(city, state)

    if not tz_identifier:
        return {
            "status": "error",
            "error_message": (
                f"Sorry, I don't have timezone information for {city}, {state}."
            ),
        }

    tz = ZoneInfo(tz_identifier)
    now = datetime.datetime.now(tz)
    report = (
        f'The current time in {city}, {state} is {now.strftime("%Y-%m-%d %H:%M:%S %Z%z")}'
    )
    return {"status": "success", "report": report}

# Define the LM Studio model as a LiteLlm instance
# The model name here doesn't matter much as long as
# LM Studio has one loaded.
local_model = LiteLlm(
    model="openai/google/gemma-3-27b",
    api_base="http://localhost:1234/v1",
    api_key="not-needed"  # LM Studio doesn't require a real key
)

root_agent = Agent(
    name="weather_time_agent",
    model=local_model,
    description=(
        "Agent to answer questions about the time and weather in any US city and state."
    ),
    instruction=(
        "You are a helpful agent who can answer user questions about the time and weather in any US city. "
        "Both get_weather and get_current_time tools require the city name and state. "
        "When users ask about a city, always request or infer the state if not provided. "
        "You support all US states and major US cities."
    ),
    tools=[get_weather, get_current_time],
)
