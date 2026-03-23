import datetime

def format_timestamp(ts: datetime.datetime):
    return ts.strftime("%Y-%m-%d %H:%M:%S")

def log_message(user_id: str, message: str, role: str):
    # Log information locally or through external loggers
    pass
