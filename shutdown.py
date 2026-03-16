# shutdown.py

# Decorator for logging
def shutdown_log(func):
    def wrapper(power):
        print("Authorization Started")
        result = func(power)
        print("Authorization Completed")
        return result
    return wrapper


@shutdown_log
def signal_shutdown(power):
    """
    Recursively prints the current signal strength until power reaches 0.
    Returns total recursive calls.
    """
    print("Current Signal Strength:", power)

    if power == 0:
        return 1  # base case counts as 1 call

    return 1 + signal_shutdown(power - 1)  # recursive call + count itself