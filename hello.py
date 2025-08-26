from fastapi import FastAPI
weather_data = {
    "new york": {"temperature": 20, "condition": "Sunny"},
    "london": {"temperature": 15, "condition": "Cloudy"},
    "mumbai": {"temperature": 30, "condition": "Humid"},
    "tokyo": {"temperature": 18, "condition": "Rainy"},
}

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, Weather API!"}


from fastapi import HTTPException

@app.get("/weather/{city}")
def get_weather(city: str):
    city_lower = city.lower()
    if city_lower in weather_data:
        return {
            "city": city.title(),
            "temperature": weather_data[city_lower]["temperature"],
            "condition": weather_data[city_lower]["condition"],
        }
    else:
        raise HTTPException(status_code=404, detail="City not found")

