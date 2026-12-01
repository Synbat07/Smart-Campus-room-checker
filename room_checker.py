"""Smart Campus Room Availability Checker.

All data used with this module is fictional.
The checker only reads the booking list: it never adds, removes or edits bookings (AC5).
"""

from dataclasses import dataclass
from datetime import datetime, timedelta

MAX_DURATION_MINUTES = 120


@dataclass(frozen=True)
class Booking:
    room: str
    start: datetime
    end: datetime


@dataclass(frozen=True)
class Result:
    available: bool
    message: str


def _duration_message(duration_minutes):
    """Feedback shown when the requested duration is outside 1..120 minutes."""
    return (
        "Booking duration must be between 1 and 120 minutes. "
        f"You requested {duration_minutes} minutes."
    )


class RoomChecker:
    def __init__(self, bookings=None, blocked_rooms=None):
        # Stored as immutable collections so a check can never change them.
        self._bookings = tuple(bookings or ())
        self._blocked_rooms = frozenset(blocked_rooms or ())

    @property
    def bookings(self):
        return self._bookings

    def check(self, room, start, duration_minutes, now=None):
        """Return a Result telling whether `room` is free for the requested slot."""
        now = now or datetime.now()

        # AC6: understandable feedback for invalid input.
        if not isinstance(room, str) or not room.strip():
            return Result(False, "Room name is required.")
        if not isinstance(start, datetime):
            return Result(False, "Start time is invalid. Please provide a date and time.")
        if isinstance(duration_minutes, bool) or not isinstance(duration_minutes, int):
            return Result(False, "Duration must be a whole number of minutes.")

        # AC2: duration is > 0 and <= 120 minutes.
        if duration_minutes <= 0 or duration_minutes > MAX_DURATION_MINUTES:
            return Result(False, _duration_message(duration_minutes))

        # AC1: start time is in the future.
        if start <= now:
            return Result(False, "Start time must be in the future.")

        # AC4: blocked room is unavailable.
        if room in self._blocked_rooms:
            return Result(False, f"Room {room} is blocked and unavailable.")

        # AC3: overlapping bookings are unavailable (touching intervals are allowed).
        end = start + timedelta(minutes=duration_minutes)
        for booking in self._bookings:
            if booking.room == room and start < booking.end and end > booking.start:
                return Result(False, f"Room {room} is already booked for this time.")

        return Result(
            True,
            f"Room {room} is available from {start:%H:%M} to {end:%H:%M} on {start:%Y-%m-%d}.",
        )
