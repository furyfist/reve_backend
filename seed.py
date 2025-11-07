# File: backend/seed.py
import random
from models import SessionLocal, User

# Bounding box for Delhi-NCR
DELHI_LAT_RANGE = (28.4, 28.9)
DELHI_LNG_RANGE = (76.8, 77.4)

# ---
# 1. DEFINE ALL 8 HOTSPOTS AND INTERESTS
# ---
HOTSPOTS = {
    "art":    {"lat_range": (28.52, 28.56), "lng_range": (77.18, 77.22)},
    "tech":   {"lat_range": (28.48, 28.51), "lng_range": (77.05, 77.09)},
    "jazz":   {"lat_range": (28.62, 28.64), "lng_range": (77.21, 77.23)},
    "sports": {"lat_range": (28.57, 28.59), "lng_range": (77.23, 77.25)},
    "food":   {"lat_range": (28.64, 28.66), "lng_range": (77.22, 77.24)},
    "music":  {"lat_range": (28.54, 28.56), "lng_range": (77.23, 77.25)},
    "travel": {"lat_range": (28.64, 28.66), "lng_range": (77.20, 77.22)},
    "books":  {"lat_range": (28.68, 28.70), "lng_range": (77.20, 77.22)}
}
HOTSPOT_INTERESTS = list(HOTSPOTS.keys())

# ---
# 2. HELPER FUNCTIONS
# ---
def get_random_coords_in_box(box):
    lat = random.uniform(box["lat_range"][0], box["lat_range"][1])
    lng = random.uniform(box["lng_range"][0], box["lng_range"][1])
    return lat, lng

def get_random_coords_in_delhi():
    lat = random.uniform(DELHI_LAT_RANGE[0], DELHI_LAT_RANGE[1])
    lng = random.uniform(DELHI_LNG_RANGE[0], DELHI_LNG_RANGE[1])
    return lat, lng

# ---
# 3. MAIN SEEDING LOGIC (90/10 RULE)
# ---
db = SessionLocal()
db.query(User).delete() # Clear old data

print("Generating 10,000 users with 8 high-contrast 90/10 hotspots...")

TOTAL_USERS = 10000
USERS_PER_INTEREST = TOTAL_USERS // len(HOTSPOT_INTERESTS) # 1250 users per interest
HOTSPOT_COUNT = int(USERS_PER_INTEREST * 0.90) # 90% = 1125 users
SCATTERED_COUNT = USERS_PER_INTEREST - HOTSPOT_COUNT # 10% = 125 users

users_to_add = []

# Loop over each interest to create its users
for interest in HOTSPOT_INTERESTS:
    hotspot_box = HOTSPOTS[interest]
    
    # 1. Create the 90% (1125) users INSIDE the hotspot
    for _ in range(HOTSPOT_COUNT):
        lat, lng = get_random_coords_in_box(hotspot_box)
        users_to_add.append(User(
            latitude=lat,
            longitude=lng,
            interests=interest # User ONLY has this one interest
        ))
        
    # 2. Create the 10% (125) users SCATTERED randomly
    for _ in range(SCATTERED_COUNT):
        lat, lng = get_random_coords_in_delhi()
        users_to_add.append(User(
            latitude=lat,
            longitude=lng,
            interests=interest # User ONLY has this one interest
        ))

# Add all 10,000 users in one batch
db.bulk_save_objects(users_to_add)
db.commit()

print(f"Database seeded with {len(users_to_add)} users.")
db.close()