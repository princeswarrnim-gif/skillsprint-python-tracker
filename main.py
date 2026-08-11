
from tracker import PracticeSession, SkillSprintTracker


def main():
    tracker = SkillSprintTracker()

    tracker.add_session(PracticeSession("Loops", "Easy", 30, 2, "2026-08-10"))
    tracker.add_session(PracticeSession("OOP", "Medium", 45, 4, "2026-08-10"))
    tracker.add_session(PracticeSession("OOP", "Hard", 60, 5, "2026-08-11"))
    tracker.add_session(PracticeSession("File Handling", "Medium", 40, 1, "2026-08-11"))

    print("\\n===== DASHBOARD =====")
    tracker.show_summary()

    print("\\n===== ALL PRACTICE SESSIONS =====")
    tracker.show_all_sessions()

    tracker.save_to_csv()


if __name__ == "__main__":
    main()
