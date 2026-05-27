# test_app.py
import pytest
from unittest.mock import patch, MagicMock
import requests

from app import get_coordinates, get_weather, get_5day_forecast, print_5day_forecast


# ==================== TESTS per get_coordinates ====================

def test_get_coordinates_success():
    with patch('requests.get') as mock_get:
        mock_get.return_value.json.return_value = {
            "results": [{"latitude": 45.4642, "longitude": 9.1900}]
        }
        mock_get.return_value.raise_for_status = MagicMock()
        
        lat, lon = get_coordinates("Milano")
        
        assert lat == 45.4642
        assert lon == 9.1900

def test_get_coordinates_city_not_found():
    with patch('requests.get') as mock_get:
        mock_get.return_value.json.return_value = {"results": []}
        mock_get.return_value.raise_for_status = MagicMock()
        
        result = get_coordinates("XYZNonExistent")
        assert result is None

def test_get_coordinates_request_exception():
    with patch('requests.get') as mock_get:
        mock_get.side_effect = requests.RequestException("Network error")
        
        result = get_coordinates("Milano")
        assert result is None

def test_get_coordinates_empty_string():
    with patch('requests.get') as mock_get:
        mock_get.return_value.json.return_value = {"results": []}
        mock_get.return_value.raise_for_status = MagicMock()
        
        result = get_coordinates("")
        assert result is None


# ==================== TESTS per get_weather ====================

def test_get_weather_success():
    with patch('requests.get') as mock_get:
        # Mock geocoding
        with patch('app.get_coordinates') as mock_geo:
            mock_geo.return_value = (45.4642, 9.1900)
            
            # Mock weather API
            mock_get.return_value.json.return_value = {
                "latitude": 45.4642,
                "longitude": 9.1900,
                "current_weather": {
                    "temperature": 18.3,
                    "windspeed": 5.2
                }
            }
            mock_get.return_value.raise_for_status = MagicMock()
            
            result = get_weather("Milano")
            
            assert "error" not in result
            assert result["current_weather"]["temperature"] == 18.3

def test_get_weather_city_not_found():
    with patch('app.get_coordinates') as mock_geo:
        mock_geo.return_value = None
        
        result = get_weather("XYZNonExistent")
        
        assert "error" in result
        assert result["error"] == "City not found or geocoding failed"

def test_get_weather_weather_service_unavailable():
    with patch('app.get_coordinates') as mock_geo:
        mock_geo.return_value = (45.4642, 9.1900)
        
        with patch('requests.get') as mock_get:
            mock_get.side_effect = requests.RequestException("Timeout")
            
            result = get_weather("Milano")
            
            assert "error" in result
            assert result["error"] == "Weather service unavailable"


# ==================== TESTS per get_5day_forecast ====================

def test_get_5day_forecast_success():
    with patch('app.get_coordinates') as mock_geo:
        mock_geo.return_value = (45.4642, 9.1900)
        
        with patch('requests.get') as mock_get:
            mock_get.return_value.json.return_value = {
                "daily": {
                    "time": ["2026-05-27", "2026-05-28", "2026-05-29", "2026-05-30", "2026-05-31"],
                    "temperature_2m_max": [22, 24, 20, 23, 25],
                    "temperature_2m_min": [14, 15, 13, 14, 16],
                    "weathercode": [1, 2, 3, 0, 1]
                }
            }
            mock_get.return_value.raise_for_status = MagicMock()
            
            result = get_5day_forecast("Milano")
            
            assert "error" not in result
            assert result["city"] == "Milano"
            assert len(result["forecast"]) == 5
            assert result["forecast"][0]["temp_max"] == 22

def test_get_5day_forecast_city_not_found():
    with patch('app.get_coordinates') as mock_geo:
        mock_geo.return_value = None
        
        result = get_5day_forecast("XYZNonExistent")
        
        assert "error" in result

def test_get_5day_forecast_service_unavailable():
    with patch('app.get_coordinates') as mock_geo:
        mock_geo.return_value = (45.4642, 9.1900)
        
        with patch('requests.get') as mock_get:
            mock_get.side_effect = requests.RequestException("Timeout")
            
            result = get_5day_forecast("Milano")
            
            assert "error" in result


# ==================== TESTS per print_5day_forecast ====================

def test_print_5day_forecast_success(capsys):
    with patch('app.get_5day_forecast') as mock_forecast:
        mock_forecast.return_value = {
            "city": "Milano",
            "forecast": [
                {"date": "2026-05-27", "temp_max": 22, "temp_min": 14, "weathercode": 1},
                {"date": "2026-05-28", "temp_max": 24, "temp_min": 15, "weathercode": 2}
            ]
        }
        
        print_5day_forecast("Milano")
        
        captured = capsys.readouterr()
        assert "Previsione meteo 5 giorni - Milano" in captured.out
        assert "2026-05-27" in captured.out

def test_print_5day_forecast_error(capsys):
    with patch('app.get_5day_forecast') as mock_forecast:
        mock_forecast.return_value = {"error": "City not found"}
        
        print_5day_forecast("XYZNonExistent")
        
        captured = capsys.readouterr()
        assert "City not found" in captured.out


# ==================== ESECUZIONE ====================

if __name__ == "__main__":
    pytest.main([__file__, "-v"])