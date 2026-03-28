import random
from database import SessionLocal
import models

db = SessionLocal()

action_types = ["view", "click", "like", "purchase"]
weights = [0.7, 0.2, 0.07, 0.03]

categories = ["movie", "sports", "music", "book", "tech"]

def create_dummy_data(n=1000):
    for _ in range(n):
        user_id = random.randint(1, 50)
        target_id = random.randint(100, 120)
        category = random.choice(categories)

        action_type = random.choices(action_types, weights)[0]

        log = models.UserActionLog(
            user_id = user_id,
            action_type = action_type,
            target_id = target_id,
            category = category
        )
        db.add(log)

    db.commit()
    db.close()
if __name__== "__main__":
    create_dummy_data(3000)