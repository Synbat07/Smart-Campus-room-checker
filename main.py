"""Demo runner for the Smart Campus Room Availability Checker (fictional data)."""

from datetime import datetime

from room_checker import Booking, RoomChecker

# Fixed "now" so the demo output is the same on every run.
NOW = datetime(2030, 1, 15, 8, 0)

BOOKINGS = [
    Booking("A101", datetime(2030, 1, 15, 10, 0), datetime(2030, 1, 15, 11, 0)),
    Booking("A102", datetime(2030, 1, 15, 14, 0), datetime(2030, 1, 15, 15, 30)),
]
BLOCKED_ROOMS = {"B202"}  # fictional maintenance closure

SCENARIOS = [
    ("Free room, 60 minutes", "A103", datetime(2030, 1, 15, 9, 0), 60),
    ("Boundary: 120 minutes", "A103", datetime(2030, 1, 15, 9, 0), 120),
    ("Too long: 121 minutes", "A103", datetime(2030, 1, 15, 9, 0), 121),
    ("Zero duration", "A103", datetime(2030, 1, 15, 9, 0), 0),
    ("Overlaps booking", "A101", datetime(2030, 1, 15, 10, 30), 30),
    ("Adjacent to booking", "A101", datetime(2030, 1, 15, 11, 0), 30),
    ("Blocked room", "B202", datetime(2030, 1, 15, 9, 0), 30),
    ("Start in the past", "A103", datetime(2030, 1, 15, 7, 0), 30),
]


def main():
    checker = RoomChecker(BOOKINGS, BLOCKED_ROOMS)
    before = checker.bookings
    for title, room, start, minutes in SCENARIOS:
        result = checker.check(room, start, minutes, now=NOW)
        status = "AVAILABLE  " if result.available else "UNAVAILABLE"
        print(f"{title:<24} -> {status} | {result.message}")
    print("Bookings unchanged:", checker.bookings == before)


if __name__ == "__main__":
    main()
