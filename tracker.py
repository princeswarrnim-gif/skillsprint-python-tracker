
from storage import StorageManager


class PracticeSession:
    def __init__(self, topic, difficulty, time_spent, mistakes, date):
        self.topic = topic
        self.difficulty = difficulty
        self.time_spent = time_spent
        self.mistakes = mistakes
        self.date = date

    def show_details(self):
        print(f"Topic      : {self.topic}")
        print(f"Difficulty : {self.difficulty}")
        print(f"Time Spent : {self.time_spent} minutes")
        print(f"Mistakes   : {self.mistakes}")
        print(f"Date       : {self.date}")


class SkillSprintTracker:
    def __init__(self):
        self.sessions = []

    def add_session(self, session):
        self.sessions.append(session)
        print("Session added successfully!")

    def show_all_sessions(self):
        if not self.sessions:
            print("No sessions are available")
            return

        print("=== ALL PRACTICE SESSIONS ===")

        for index, session in enumerate(self.sessions, start=1):
            print(f"\\nSession {index}")
            session.show_details()

    def total_time(self):
        total = 0

        for session in self.sessions:
            total += session.time_spent

        return total

    def average_time(self):
        if not self.sessions:
            return 0

        total = self.total_time()
        average = total / len(self.sessions)

        return round(average, 2)

    def session_count(self):
        return len(self.sessions)

    def most_practiced_topic(self):
        if not self.sessions:
            return None

        topic_counts = {}

        for session in self.sessions:
            topic = session.topic

            if topic in topic_counts:
                topic_counts[topic] += 1
            else:
                topic_counts[topic] = 1

        return max(topic_counts, key=topic_counts.get)

    def topic_wise_count(self):
        topic_counts = {}

        for session in self.sessions:
            topic = session.topic

            if topic in topic_counts:
                topic_counts[topic] += 1
            else:
                topic_counts[topic] = 1

        return topic_counts

    def weak_topics(self):
        if not self.sessions:
            return {}

        mistake_totals = {}

        for session in self.sessions:
            topic = session.topic

            if topic in mistake_totals:
                mistake_totals[topic] += session.mistakes
            else:
                mistake_totals[topic] = session.mistakes

        sorted_topics = dict(
            sorted(
                mistake_totals.items(),
                key=lambda item: item[1],
                reverse=True
            )
        )

        return sorted_topics

    def save_to_csv(self):
        StorageManager.save_sessions(self.sessions)

    def load_from_csv(self):
        loaded_data = StorageManager.load_sessions()

        self.sessions = []

        for data in loaded_data:
            session = PracticeSession(
                data["topic"],
                data["difficulty"],
                data["time_spent"],
                data["mistakes"],
                data["date"]
            )

            self.sessions.append(session)

    def show_summary(self):
        print("===== SKILLSPRINT SUMMARY =====")
        print(f"Total Sessions      : {self.session_count()}")
        print(f"Total Study Time    : {self.total_time()} minutes")
        print(f"Average Session Time: {self.average_time()} minutes")
        print(f"Most Practiced Topic: {self.most_practiced_topic()}")

        weak = self.weak_topics()

        if weak:
            weakest_topic = next(iter(weak))
            print(f"Weakest Topic       : {weakest_topic}")

        print("================================")
