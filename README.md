# Smart Campus Room Availability Checker

A small project that checks whether a campus room is available for a requested booking.
All data is fictional. No real students, rooms or credentials are used.

## Acceptance criteria

- AC1: start time is in the future.
- AC2: duration is > 0 and <= 120 minutes.
- AC3: overlapping bookings are unavailable.
- AC4: blocked room is unavailable.
- AC5: result is clear; bookings remain unchanged.
- AC6: invalid inputs show understandable feedback.

## Setup

Language / runtime: Python 3.10 or newer

```bash
git clone https://github.com/Synbat07/Smart-Campus-room-checker.git
cd Smart-Campus-room-checker
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Run tests

```bash
python -m pytest -v
```

## Team workflow

1. Create an issue with the problem, expected behavior and acceptance criteria.
2. Create a branch for one task (for example `fix/duration-feedback`).
3. Commit with a message that references the issue (for example `Fix #1: ...`).
4. Open a pull request into `main`; do not push directly to `main`.
5. A teammate reviews the diff and tests; the author does not self-approve.
6. Merge only after tests pass and a human reviewer approves.

## Safety rules

- No secrets, tokens or personal data in the repository.
- Fictional data only.
- AI-generated review findings must be verified against the code or a reproducible test before they are accepted.
