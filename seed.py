# File: backend/seed.py
import random
from models import SessionLocal, User

# Master list of all interests
INTEREST_LIST = ["art", "tech", "jazz", "sports", "food", "music", "travel", "books"]

# Bounding box for Delhi-NCR
DELHI_LAT_RANGE = (28.4, 28.9)
DELHI_LNG_RANGE = (76.8, 77.4)

# ---
# 1. DEFINE ALL 8 HOTSPOTS
# ---
HOTSPOTS = {
    # "Art" Hotspot -> South Delhi (e.g., Hauz Khas, Shahpur Jat)
    "art": {
        "lat_range": (28.52, 28.56),
        "lng_range": (77.18, 77.22)
    },
    
    # "Tech" Hotspot -> Gurgaon (e.g., Cyber Hub area)
    "tech": {
        "lat_range": (28.48, 28.51),
        "lng_range": (77.05, 77.09)
    },
    
    # "Jazz" Hotspot -> Central Delhi (Connaught Place)
    "jazz": {
        "lat_range": (28.62, 28.64), 
        "lng_range": (77.21, 77.23)
    },
    
    # "Sports" Hotspot -> South-Central (JLN Stadium / Lodhi)
    "sports": {
        "lat_range": (28.57, 28.59), 
        "lng_range": (77.23, 77.25)
    },

    # "Food" Hotspot -> Old Delhi (Chandni Chowk)
    "food": {
        "lat_range": (28.64, 28.66), 
        "lng_range": (77.22, 77.24)
    },

    # "Music" Hotspot -> South Delhi (GK 1 M-Block)
    "music": {
        "lat_range": (28.54, 28.56), 
        "lng_range": (77.23, 77.25)
    },

    # "Travel" Hotspot -> Central Delhi (Paharganj)
    "travel": {
        "lat_range": (28.64, 28.66), 
        "lng_range": (77.20, 77.22)
    },

    # "Books" Hotspot -> North Delhi (University North Campus)
    "books": {
        "lat_range": (28.68, 28.70), 
        "lng_range": (77.20, 77.22)
    }
}

# ---
# 2. HELPER FUNCTION TO CHECK IF A POINT IS IN A BOX
# ---
def is_in_box(lat, lng, box):
    return (box["lat_range"][0] <= lat <= box["lat_range"][1] and
            box["lng_range"][0] <= lng <= box["lng_range"][1])

# ---
# 3. MAIN SEEDING LOGIC
# ---
db = SessionLocal()
db.query(User).delete() # Clear old data

print("Generating 10,000 fake users with 8 HOTSPOTS (90% density)...")

users_to_add = []
for i in range(10000):
    
    lat = random.uniform(DELHI_LAT_RANGE[0], DELHI_LAT_RANGE[1])
    lng = random.uniform(DELHI_LNG_RANGE[0], DELHI_LNG_RANGE[1])
    user_interests = set()
    
    # Check for all hotspots
    for interest, box in HOTSPOTS.items():
        if is_in_box(lat, lng, box):
            # ---
            # THIS IS THE CHANGE (90% DENSITY)
            # ---
            if random.random() < 0.90: 
                user_interests.add(interest)

    # Add 1-2 other *random* interests
    num_random_interests = random.randint(1, 2)
    for _ in range(num_random_interests):
        user_interests.add(random.choice(INTEREST_LIST))

    if not user_interests:
        user_interests.add(random.choice(INTEREST_LIST))
        
    fake_user = User(
        latitude=lat,
        longitude=lng,
        interests=",".join(user_interests)
    )
    users_to_add.append(fake_user)

db.bulk_save_objects(users_to_add)
db.commit()

print("Database seeded with 10,000 users and new 90% hotspots.")
db.close()