"""Regression tests for duration boundaries and booking immutability."""

from datetime import datetime

from room_checker import Booking, RoomChecker

NOW = datetime(2030, 1, 15, 8, 0)
START = datetime(2030, 1, 15, 9, 0)
BOOKING = Booking(
    "A101",
    datetime(2030, 1, 15, 10, 0),
    datetime(2030, 1, 15, 11, 0),
)


def test_121_minutes_is_rejected_with_clear_duration_feedback():
    checker = RoomChecker()

    result = checker.check("A103", START, 121, now=NOW)

    assert result.available is False
    assert result.message == (
        "Booking duration must be between 1 and 120 minutes. "
        "You requested 121 minutes."
    )


def test_120_minutes_is_accepted_for_an_available_room():
    checker = RoomChecker()

    result = checker.check("A103", START, 120, now=NOW)

    assert result.available is True


def test_zero_minutes_is_rejected_with_clear_duration_feedback():
    checker = RoomChecker()

    result = checker.check("A103", START, 0, now=NOW)

    assert result.available is False
    assert result.message == (
        "Booking duration must be between 1 and 120 minutes. "
        "You requested 0 minutes."
    )


def test_rejected_duration_requests_do_not_change_existing_bookings():
    checker = RoomChecker([BOOKING])
    bookings_before = checker.bookings

    checker.check("A103", START, 0, now=NOW)
    checker.check("A103", START, 121, now=NOW)

    assert checker.bookings == bookings_before == (BOOKING,)
