
import json
import random
from pathlib import Path
from datetime import datetime


class PersonalityEngine:

    def __init__(self, project_root):

        self.root = Path(project_root)

        self.config_path = self.root / "config" / "config.json"
        self.greetings_path = self.root / "config" / "greetings.json"
        self.history_path = self.root / "logs" / "history.json"

        with open(self.config_path, encoding="utf-8") as file:
            self.config = json.load(file)

        with open(self.greetings_path, encoding="utf-8") as file:
            self.greetings = json.load(file)

        self.history = self.load_history()

    def load_history(self):

        if not self.history_path.exists():
            return []

        try:
            with open(self.history_path, encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []

    def save_history(self, filename):

        self.history.append(filename)
        self.history = self.history[-5:]

        self.history_path.parent.mkdir(
            parents=True, exist_ok=True
        )

        with open(self.history_path, "w", encoding="utf-8") as file:
            json.dump(self.history, file, indent=4)

    def get_time_category(self):

        hour = datetime.now().hour

        if 5 <= hour < 12:
            return "morning"
        elif 12 <= hour < 17:
            return "afternoon"
        elif 17 <= hour < 21:
            return "evening"
        else:
            return "night"

    def choose_message(self):

        category = self.get_time_category()

        if random.random() < self.config["remarks_probability"]:
            category = "remarks"

        messages = self.greetings[category]

        if self.config["avoid_consecutive_repeats"]:

            candidates = [
                item for item in messages
                if item["file"] not in self.history
            ]

            if not candidates:
                candidates = messages
        else:
            candidates = messages

        selected = random.choices(
            candidates,
            weights=[item.get("weight", 1) for item in candidates],
            k=1
        )[0]

        self.save_history(selected["file"])

        return selected
