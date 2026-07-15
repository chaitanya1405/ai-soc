import random

# A handful of cities with (latitude, longitude). Enough to make
# "impossible travel" meaningful without a real GeoIP database.
CITIES = [
    ("Chicago", 41.88, -87.63),
    ("New York", 40.71, -74.01),
    ("San Francisco", 37.77, -122.42),
    ("London", 51.51, -0.13),
    ("Frankfurt", 50.11, 8.68),
    ("Singapore", 1.35, 103.82),
    ("Sydney", -33.87, 151.21),
    ("Tokyo", 35.68, 139.69),
    ("Mumbai", 19.08, 72.88),
    ("Sao Paulo", -23.55, -46.63),
]


def random_city() -> dict:
    name, lat, lon = random.choice(CITIES)
    return {"city": name, "lat": lat, "lon": lon}


def city_by_name(name: str) -> dict:
    for n, lat, lon in CITIES:
        if n == name:
            return {"city": n, "lat": lat, "lon": lon}
    return random_city()
