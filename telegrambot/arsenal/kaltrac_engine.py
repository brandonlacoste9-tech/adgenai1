
import json
import os
import datetime
from pathlib import Path

class KaltracEngine:
    """
    Maximus Imperial Fitness & Calorie Command (v1.0)
    Sovereign health tracking for the Founding 50 and the Empire.
    """
    
    def __init__(self, data_db="kaltrac_fit_data.json"):
        self.data_db = data_db
        self.history = self.load_data()

    def load_data(self):
        if os.path.exists(self.data_db):
            with open(self.data_db, "r") as f:
                return json.load(f)
        return []

    def save_data(self):
        with open(self.data_db, "w") as f:
            json.dump(self.history, f, indent=4)

    def log_calories(self, user_name, calories, food_item, macros=None):
        """Log a nutritional entry"""
        entry = {
            "timestamp": str(datetime.datetime.now()),
            "user_name": user_name,
            "calories": calories,
            "food_item": food_item,
            "macros": macros or {"prot": 0, "carb": 0, "fat": 0},
            "status": "Logged"
        }
        self.history.append(entry)
        self.save_data()
        print(f"🍏 KALTRAC: {user_name} logged {calories} kcal ({food_item}).")
        return entry

    def log_workout(self, user_name, duration_min, workout_type):
        """Log a physical training session"""
        entry = {
            "timestamp": str(datetime.datetime.now()),
            "user_name": user_name,
            "duration": duration_min,
            "workout_type": workout_type,
            "type": "WORKOUT"
        }
        self.history.append(entry)
        self.save_data()
        print(f"💪 KALTRAC: {user_name} completed {duration_min} min of {workout_type}.")
        return entry

if __name__ == "__main__":
    tracker = KaltracEngine()
    tracker.log_calories("Maximus", 600, "Imperial Steak (RBQ Standard)", {"prot": 50, "carb": 5, "fat": 40})
    tracker.log_workout("Maximus", 45, "Imperial Heavy Lifting")
