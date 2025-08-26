from fastapi import FastAPI, HTTPException, Query
import httpx

app = FastAPI()
API_KEY = "c9e6479feea8c91d03a5d207836059f9"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

@app.get("/weather/")
async def get_weather(city: str = Query(..., description="City name")):
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    async with httpx.AsyncClient() as client:
        response = await client.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail=data.get("message", "Error fetching weather"))

    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "weather": data["weather"][0]["description"],
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"],
    }
