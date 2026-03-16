# access_control.py

# Decorator for logging
def audit_log(func):
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper

# Compute access level
def compute_access_level(control_num, artist):
    access_level = (control_num * 3) + len(artist)
    return access_level


# Validate access
@audit_log
def validate_access(level, control_num):
    threshold = control_num * 5

    if level >= threshold:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"