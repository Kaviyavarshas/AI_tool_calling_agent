from datetime import datetime


def get_current_datetime():
    """
    Returns the current date and time.
    """
    now = datetime.now()

    return now.strftime("%A, %d %B %Y, %I:%M:%S %p")