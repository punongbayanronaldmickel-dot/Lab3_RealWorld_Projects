# main.py

from access_control import compute_access_level, validate_access
from media_engine import process_stream
from shutdown import signal_shutdown   # import Exercise 2

# =======================
# Inputs
# =======================
SEED_NUM = 7
FAVORITE_ARTIST = "TAYLOR SWIFT"

CONTROL_NUM = max(1, SEED_NUM)

# =======================
# Exercise 1: Access Control
# =======================
print("===== EXERCISE 1: ACCESS CONTROL =====")

artist_length = len(FAVORITE_ARTIST)

access_level = compute_access_level(CONTROL_NUM, FAVORITE_ARTIST)
decision = validate_access(access_level, CONTROL_NUM)
threshold = CONTROL_NUM * 5

print("CONTROL_NUM Used:", CONTROL_NUM)
print("FAVORITE_ARTIST Length:", artist_length)
print("Computed Access Level:", access_level)
print("Threshold Applied:", threshold)
print("Final Authorization Decision:", decision)

# =======================
# Exercise 2: Recursive Signal Shutdown
# =======================
print("\n===== EXERCISE 2: RECURSIVE SIGNAL SHUTDOWN =====")

power = CONTROL_NUM + len(FAVORITE_ARTIST)  # Initialize power
total_calls = signal_shutdown(power)        # Run recursive shutdown

print("CONTROL_NUM Used:", CONTROL_NUM)
print("Initial Signal Strength:", power)
print("Base Case Condition: Power == 0")
print("Total Recursive Calls:", total_calls)

# =======================
# Exercise 3: Media Stream Engine
# =======================
print("\n===== EXERCISE 3: MEDIA STREAM ENGINE =====")

limit = CONTROL_NUM + len(FAVORITE_ARTIST)
plays, total, count = process_stream(limit)

print("CONTROL_NUM Used:", CONTROL_NUM)
print("FAVORITE_ARTIST Used:", FAVORITE_ARTIST)
print("Computed Stream Limit:", limit)
print("Generated Play Counts:", plays)
print("Total Plays:", total)
print("Number of Records Processed:", count)