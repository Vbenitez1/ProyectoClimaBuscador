import requests


def obtener_clima(ciudad, api_key):
    url = "http://api.weatherapi.com/v1/forecast.json"

    params = {
        "key": api_key,
        "q": ciudad,
        "days": 3,
        "lang": "es"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        forecast = []

        for dia in data["forecast"]["forecastday"]:
            forecast.append({
                "fecha": dia["date"],
                "max": dia["day"]["maxtemp_c"],
                "min": dia["day"]["mintemp_c"],
                "icono": dia["day"]["condition"]["icon"],
                "descripcion": dia["day"]["condition"]["text"],
            })

        return {
            "ciudad": data["location"]["name"],
            "pais": data["location"]["country"],
            "temperatura": data["current"]["temp_c"],
            "descripcion": data["current"]["condition"]["text"],
            "icono": data["current"]["condition"]["icon"],
            "humedad": data["current"]["humidity"],
            "viento": data["current"]["wind_kph"],
            "sensacion": data["current"]["feelslike_c"],
            "fecha_hora": data["location"]["localtime"],
            "forecast": forecast,
            "error": None
        }

    except requests.exceptions.Timeout:
        return {
            "error": "La solicitud tardó demasiado."
        }

    except requests.exceptions.HTTPError:
        return {
            "error": "Ciudad inválida o error en API."
        }

    except requests.exceptions.RequestException:
        return {
            "error": "Error de conexión."
        }