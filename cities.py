CITIES = {
    "1": {
        "name": "Bhopal",
        "osmnx_name": "Bhopal, India",
        "disaster": "Industrial Gas Leak",
        "epicenter": (23.2710, 77.4269),
        "shelter": (23.231617855239058, 77.39958780035438),
        "danger_radius": 2000,
        "cache_file": "bhopal.graphml"
    },
   
    "2": {
    "name": "Mumbai",
    "osmnx_name": "Bandra, Mumbai, India",
    "disaster": "Coastal Flooding",
    "epicenter": (19.0457, 72.8191),
    "shelter": (19.0728, 72.8826),
    "danger_radius": 3000,
    "cache_file": "mumbai.graphml"
    },
    "3": {
        "name": "Shimla",
        "osmnx_name": "Shimla, Himachal Pradesh, India",
        "disaster": "Landslide",
        "epicenter": (31.1048, 77.1734),
        "shelter": (31.0980, 77.1800),
        "danger_radius": 1000,
        "cache_file": "shimla.graphml"
    },
    "4": {
        "name": "Chennai",
        "osmnx_name": "Adyar,Chennai, India",
        "disaster": "Cyclone + Flooding",
        "epicenter": (13.0827, 80.2707),
        "shelter": (13.0600, 80.2500),
        "danger_radius": 3000,
        "cache_file": "chennai.graphml"
    }
}

def get_city(choice):
    return CITIES.get(choice, None)