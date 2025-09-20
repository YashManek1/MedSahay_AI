import googlemaps
from datetime import datetime
from app.core.config import settings

class MapsService:
    def __init__(self):
        self.gmaps = googlemaps.Client(key=settings.google_maps_api_key)

    def get_travel_time(self, origin: str, destination: str) -> int:
        try:
            now = datetime.now()
            directions_result = self.gmaps.directions(origin, destination, mode="driving", departure_time=now)
            duration_in_minutes = directions_result[0]['legs'][0]['duration_in_traffic']['value'] / 60
            return int(duration_in_minutes)
        except Exception as e:
            print(f"Error fetching travel time: {e}")
            return 30 # Fallback