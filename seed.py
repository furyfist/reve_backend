import random
from models import SessionLocal, User
# list of interests
INTEREST_LIST = ["art", "tech", "jazz", "sports", "food", "music", "travel", "books"]

# Bounding box for approx delhi area
LAT_RANGE = (28.4, 28.8)
LNG_RANGE = (76.8, 77.3)

db = SessionLocal()

# Clear old data (optional)
db.query(User).delete()

print("Generating 10,000 fake users...")

users_to_add = []
for i in range(10000):
    lat = random.uniform(LAT_RANGE[0], LAT_RANGE[1])
    lng = random.uniform(LNG_RANGE[0], LNG_RANGE[1])
    
    num_interests = random.randint(2, 3)
    user_interests = random.sample(INTEREST_LIST, num_interests)
    
    fake_user = User(
        latitude=lat,
        longitude=lng,
        interests=",".join(user_interests) # e.g., "art,tech"
    )
    users_to_add.append(fake_user)

# All users in one batch
db.bulk_save_objects(users_to_add)
db.commit()

print("Database seeded with 10,000 users.")
db.close()