"""Baseline tests for AC1-AC6 (fictional data only)."""

from datetime import datetime

import pytest

from room_checker import Booking, RoomChecker

NOW = datetime(2030, 1, 15, 8, 0)
BOOKING = Booking("A101", datetime(2030, 1, 15, 10, 0), datetime(2030, 1, 15, 11, 0))


@pytest.fixture
def checker():
    return RoomChecker([BOOKING], blocked_rooms={"B202"})


def at(hour, minute=0):
    return datetime(2030, 1, 15, hour, minute)


# AC1: start time is in the future
def test_ac1_future_start_is_accepted(checker):
    assert checker.check("A103", at(9), 60, now=NOW).available is True


def test_ac1_past_start_is_rejected(checker):
    result = checker.check("A103", at(7), 60, now=NOW)
    assert result.available is False
    assert "future" in result.message


# AC2: duration is > 0 and <= 120 minutes
def test_ac2_duration_0_is_rejected(checker):
    result = checker.check("A103", at(9), 0, now=NOW)
    assert result.available is False and result.message


def test_ac2_duration_120_is_accepted(checker):
    assert checker.check("A103", at(9), 120, now=NOW).available is True


def test_ac2_duration_121_is_rejected(checker):
    result = checker.check("A103", at(9), 121, now=NOW)
    assert result.available is False and result.message


# AC3: overlapping bookings are unavailable
def test_ac3_overlap_is_unavailable(checker):
    result = checker.check("A101", at(10, 30), 30, now=NOW)
    assert result.available is False
    assert "booked" in result.message


def test_ac3_adjacent_after_booking_is_available(checker):
    assert checker.check("A101", at(11), 30, now=NOW).available is True


def test_ac3_adjacent_before_booking_is_available(checker):
    assert checker.check("A101", at(9), 60, now=NOW).available is True


# AC4: blocked room is unavailable
def test_ac4_blocked_room_is_unavailable(checker):
    result = checker.check("B202", at(9), 30, now=NOW)
    assert result.available is False
    assert "blocked" in result.message


# AC5: result is clear; bookings remain unchanged
def test_ac5_bookings_unchanged_after_checks(checker):
    before = checker.bookings
    checker.check("A103", at(9), 60, now=NOW)
    checker.check("A101", at(10, 30), 30, now=NOW)
    checker.check("A103", at(9), 121, now=NOW)
    assert checker.bookings == before == (BOOKING,)


# AC6: invalid inputs show understandable feedback
@pytest.mark.parametrize(
    "room, start, duration",
    [
        ("", at(9), 30),
        ("A103", "09:00", 30),
        ("A103", at(9), "30"),
        ("A103", at(9), None),
        ("A103", at(9), True),
    ],
)
def test_ac6_invalid_input_has_message(checker, room, start, duration):
    result = checker.check(room, start, duration, now=NOW)
    assert result.available is False
    assert len(result.message) > 10
