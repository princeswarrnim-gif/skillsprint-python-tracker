
import csv
import os


class StorageManager:

    @staticmethod
    def save_sessions(sessions, filename="skillsprint/data/sessions.csv"):
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        with open(filename, mode="w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "date",
                "topic",
                "difficulty",
                "time_spent",
                "mistakes"
            ])

            for session in sessions:
                writer.writerow([
                    session.date,
                    session.topic,
                    session.difficulty,
                    session.time_spent,
                    session.mistakes
                ])

        print("Sessions saved successfully!")

    @staticmethod
    def load_sessions(filename="skillsprint/data/sessions.csv"):
        if not os.path.exists(filename):
            return []

        loaded_data = []

        with open(filename, mode="r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                loaded_data.append({
                    "date": row["date"],
                    "topic": row["topic"],
                    "difficulty": row["difficulty"],
                    "time_spent": int(row["time_spent"]),
                    "mistakes": int(row["mistakes"])
                })

        return loaded_data
