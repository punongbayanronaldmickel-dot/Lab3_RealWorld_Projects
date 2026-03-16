# media_engine.py

# Decorator
def monitor(func):
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = func(*args, **kwargs)
        print("Processing Completed")
        return result
    return wrapper


# Generator
def play_count_stream(limit):
    for i in range(limit):
        if i % 2 == 0:
            yield i ** 2


@monitor
def process_stream(limit):

    plays = []
    total = 0
    count = 0

    for value in play_count_stream(limit):
        plays.append(value)
        total += value
        count += 1

    return plays, total, count