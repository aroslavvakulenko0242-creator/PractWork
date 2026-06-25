from datetime import datetime

class LogEntry:

    def __init__(self, timestamp: datetime, level: str, message: str):
        self.timestamp = timestamp
        self.level = level
        self.message = message

    def __repr__(self):
        return f"{self.timestamp} [{self.level}] {self.message}"