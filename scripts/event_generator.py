# event_generator.py - UPDATED

import json
import random
import time
import uuid
from datetime import datetime, timedelta
from azure.eventhub import EventHubProducerClient, EventData

class OTTEventGenerator:
    def __init__(self, connection_string):
        self.producer = EventHubProducerClient.from_connection_string(
            connection_string,
            eventhub_name="clickstream"
        )
        
        self.event_types = ["play", "pause", "stop", "buffering", "seek", "login", "logout"]
        self.device_types = ["mobile", "tablet", "smart_tv", "web", "console"]
        self.content_catalog = self._generate_content_catalog()
        self.active_sessions = {}
        
    def _generate_content_catalog(self):
        """Generate realistic content catalog with proper naming"""
        catalog = []
        
        # === MOVIES - Popular titles ===
        movies = [
            ("Inception", "Sci-Fi", 8880000),
            ("The Dark Knight", "Action", 9120000),
            ("Interstellar", "Sci-Fi", 10140000),
            ("Parasite", "Thriller", 7920000),
            ("Joker", "Drama", 7320000),
            ("Avengers: Endgame", "Action", 10860000),
            ("The Shawshank Redemption", "Drama", 8520000),
            ("Pulp Fiction", "Crime", 9240000),
            ("The Matrix", "Sci-Fi", 8160000),
            ("Forrest Gump", "Drama", 8520000),
            ("The Godfather", "Crime", 10500000),
            ("Gladiator", "Action", 9300000),
            ("Titanic", "Romance", 11640000),
            ("The Lion King", "Animation", 5280000),
            ("Toy Story", "Animation", 4860000),
        ]
        
        for i, (title, genre, duration) in enumerate(movies, start=1):
            catalog.append({
                "id": f"movie_{i}",
                "title": title,  # Direct title, no formatting needed
                "content_name": title,  # For series, this will be the series name
                "type": "movie",
                "genre": genre,
                "duration_ms": duration,
                "season": None,
                "episode": None
            })
        
        # === TV SERIES - Popular shows ===
        series = [
            ("Stranger Things", "Sci-Fi", 4, 8),
            ("Breaking Bad", "Crime", 5, 13),
            ("Game of Thrones", "Fantasy", 8, 10),
            ("The Office", "Comedy", 9, 24),
            ("Friends", "Comedy", 10, 24),
            ("The Crown", "Drama", 6, 10),
            ("Money Heist", "Thriller", 5, 10),
            ("The Witcher", "Fantasy", 3, 8),
            ("Narcos", "Crime", 3, 10),
            ("Black Mirror", "Sci-Fi", 6, 6),
        ]
        
        series_id = 1
        for series_name, genre, num_seasons, episodes_per_season in series:
            for season in range(1, num_seasons + 1):
                for episode in range(1, episodes_per_season + 1):
                    catalog.append({
                        "id": f"series_{series_id}",
                        "title": f"{series_name} - S{season:02d}E{episode:02d}",  # "Stranger Things - S01E05"
                        "content_name": series_name,  # Just "Stranger Things"
                        "type": "series",
                        "genre": genre,
                        "duration_ms": random.randint(2400000, 3600000),  # 40-60 min
                        "season": season,
                        "episode": episode
                    })
                    series_id += 1
        
        return catalog
    
    def generate_event(self, user_id=None):
        """Generate a realistic clickstream event"""
        user_id = user_id or f"user_{random.randint(1, 1000)}"
        
        # Weighted event type selection
        event_type = random.choices(
            self.event_types,
            weights=[45, 15, 10, 10, 10, 5, 5]
        )[0]
        
        # Get or create session
        if event_type == "login" or user_id not in self.active_sessions:
            session_id = str(uuid.uuid4())
            self.active_sessions[user_id] = {
                "session_id": session_id,
                "content": random.choice(self.content_catalog),
                "position_ms": 0
            }
        
        session = self.active_sessions[user_id]
        content = session["content"]
        
        # Update playback position
        if event_type in ["play", "pause", "seek"]:
            if event_type == "seek":
                session["position_ms"] = random.randint(0, content["duration_ms"])
            else:
                session["position_ms"] = min(
                    session["position_ms"] + random.randint(5000, 30000),
                    content["duration_ms"]
                )
        
        # Clean up session
        if event_type in ["logout", "stop"]:
            self.active_sessions.pop(user_id, None)
        
        # Generate event with new fields
        event = {
            "event_id": str(uuid.uuid4()),
            "event_timestamp": datetime.utcnow().isoformat() + "Z",
            "event_type": event_type,
            "user_id": user_id,
            "session_id": session["session_id"],
            "content_id": content["id"],
            "content_title": content["title"],  # "Stranger Things - S01E05"
            "content_name": content["content_name"],  # "Stranger Things" (NEW)
            "content_type": content["type"],
            "genre": content["genre"],
            "season": content.get("season"),  # NEW - season number or None
            "episode": content.get("episode"),  # NEW - episode number or None
            "playback_position_ms": session["position_ms"] if event_type != "login" else 0,
            "duration_ms": content["duration_ms"],
            "bitrate_kbps": random.choice([800, 1200, 2500, 5000, 8000]),
            "device_type": random.choice(self.device_types),
            "device_os": random.choice(["iOS 17", "Android 14", "webOS 6.0", "Windows 11", "Xbox OS"]),
            "app_version": random.choice(["2.5.0", "2.5.1", "2.5.1"]),
            "geo_country": random.choice(["US", "UK", "IN", "BR", "JP"]),
            "geo_city": random.choice(["New York", "London", "Mumbai", "São Paulo", "Tokyo"]),
            "network_type": random.choice(["wifi", "5g", "4g", "ethernet"]),
            "buffering_duration_ms": random.randint(500, 5000) if event_type == "buffering" else 0,
            "cdn_node": f"cdn-node-{random.randint(1, 50)}",
            "ingestion_timestamp": datetime.utcnow().isoformat() + "Z"
        }
        print(f"Generated event: {event['event_type']} for {event['content_title']} at position {event['playback_position_ms']} ms")
        
        return event
    
    def send_events_continuously(self, events_per_batch=50, delay_seconds=10):
        """Send events continuously"""
        print("Starting OTT Event Generator...")
        print(f"Sending {events_per_batch} events every {delay_seconds} seconds")
        print(f"Content Catalog: {len(self.content_catalog)} titles")
        
        try:
            batch_count = 0
            while True:
                batch = self.producer.create_batch()
                
                for _ in range(events_per_batch):
                    event = self.generate_event()
                    batch.add(EventData(json.dumps(event)))
                
                self.producer.send_batch(batch)
                batch_count += 1
                print(f"Batch {batch_count}: Sent {events_per_batch} events at {datetime.now().strftime('%H:%M:%S')}")
                
                time.sleep(delay_seconds)
                
        except KeyboardInterrupt:
            print("\nStopping event generator...")
            self.producer.close()
        except Exception as e:
            print(f"Error: {e}")
            self.producer.close()

if __name__ == "__main__":
    CONNECTION_STRING = ""
    
    generator = OTTEventGenerator(CONNECTION_STRING)
    generator.send_events_continuously(events_per_batch=50, delay_seconds=10)