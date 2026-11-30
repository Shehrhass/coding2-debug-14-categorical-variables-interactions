"""Display your Homework 3 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "f4b2f7754f4972709f0204fd9313df43"
GRADE_HASH = "a51bb112c3901b763496af645824935514f83142f75cba910f43e362ee1c2137"

# Match the stored hash against each possible whole-number mark.
for mark in range(101):
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 3: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
