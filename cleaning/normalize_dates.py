from datetime import datetime

def normalize_date(date):
    if len(date) == 4:
        return f"{date}-01-01"
    return datetime.strptime(date, "%Y-%m-%d").isoformat()