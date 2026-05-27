import requests


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_coordinates(city: str, timeout: int = 5):
    try:
        response = requests.get(
            GEOCODING_URL,
            params={"name": city, "count": 1},
            timeout=timeout
        )
        response.raise_for_status()
        data = response.json()

        results = data.get("results")
        if not results:
            return None

        return results[0]["latitude"], results[0]["longitude"]

    except (requests.RequestException, ValueError):
        return None


def get_weather(city: str, timeout: int = 5):

    """
    Recupera le condizioni meteo attuali per una determinata città utilizzando le API di Open-Meteo.

    La funzione esegue due passaggi:
    1. Geocodifica il nome della città per ottenere latitudine e longitudine.
    2. Richiede i dati meteo attuali per le coordinate ottenute.

    Parameters
    ----------
    city : str
        Nome della città per cui recuperare le informazioni meteo.
        Esempio: "Tokyo", "Milan", "New York".

    Returns
    -------
    dict
        Un dizionario contenente la risposta JSON dell'API Open-Meteo con i dati meteo attuali,
        oppure un dizionario con un campo "error" in caso di errore.
        
        Esempi di ritorno:
        - Successo:
            {
                "latitude": 35.6895,
                "longitude": 139.6917,
                "current_weather": {
                    "temperature": 18.3,
                    "windspeed": 5.2,
                    ...
                }
            }

        - Errore:
            {
                "error": "City not found or geocoding failed"
            }

    Examples
    --------
    >>> get_weather("Tokyo")
    {
        "latitude": 35.6895,
        "longitude": 139.6917,
        "current_weather": {
            "temperature": 18.3,
            "windspeed": 5.2
        }
    }

    Notes
    -----
    - La funzione dipende dalle API pubbliche di Open-Meteo.
    - È consigliato gestire eventuali errori di rete o risposte inattese.
    - In caso di città non trovata o errore API, viene restituito un dizionario con chiave "error".
    """

    coords = get_coordinates(city, timeout=timeout)

    if coords is None:
        return {
            "error": "City not found or geocoding failed"
        }

    lat, lon = coords

    try:
        response = requests.get(
            WEATHER_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "current_weather": "true"
            },
            timeout=timeout
        )
        response.raise_for_status()

        return response.json()

    except (requests.RequestException, ValueError):
        return {
            "error": "Weather service unavailable"
        }

def get_5day_forecast(city: str, timeout: int = 5):
    """
    Recupera una previsione meteo semplificata a 5 giorni per una città.

    Utilizza le API Open-Meteo:
    - Geocoding per ottenere lat/lon
    - Forecast giornaliero (max/min temperatura + weather code)

    Returns
    -------
    dict
        {
            "city": str,
            "forecast": [
                {
                    "date": str,
                    "temp_max": float,
                    "temp_min": float,
                    "weathercode": int
                },
                ...
            ]
        }
        oppure {"error": "..."}
    """

    coords = get_coordinates(city, timeout=timeout)

    if coords is None:
        return {"error": "City not found or geocoding failed"}

    lat, lon = coords

    try:
        response = requests.get(
            WEATHER_URL,
            params={
                "latitude": lat,
                "longitude": lon,
                "daily": "temperature_2m_max,temperature_2m_min,weathercode",
                "forecast_days": 5,
                "timezone": "auto"
            },
            timeout=timeout
        )
        response.raise_for_status()
        data = response.json()

        daily = data.get("daily", {})

        forecast = []
        for i in range(len(daily.get("time", []))):
            forecast.append({
                "date": daily["time"][i],
                "temp_max": daily["temperature_2m_max"][i],
                "temp_min": daily["temperature_2m_min"][i],
                "weathercode": daily["weathercode"][i]
            })

        return {
            "city": city,
            "forecast": forecast
        }

    except (requests.RequestException, ValueError, KeyError):
        return {"error": "Weather service unavailable"}

def print_5day_forecast(city: str):
    data = get_5day_forecast(city)

    if "error" in data:
        print(data["error"])
        return

    print(f"\nPrevisione meteo 5 giorni - {data['city']}\n")

    for day in data["forecast"]:
        print(
            f"{day['date']} | "
            f"Max: {day['temp_max']}°C | "
            f"Min: {day['temp_min']}°C | "
            f"Code: {day['weathercode']}"
        )

print_5day_forecast("Milano")ea