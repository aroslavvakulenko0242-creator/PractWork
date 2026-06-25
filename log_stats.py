from collections import Counter
from models import LogEntry

class LogStats:
    def __init__(self, entries: list):
        self.entries = entries

    def count_by_level(self) -> dict:
        count = {"ERROR": 0, "WARNING": 0, "INFO": 0}
        for entry in self.entries:
            if entry.level == "ERROR":
                count["ERROR"] += 1
            elif entry.level == "WARNING":
                count["WARNING"] += 1
            elif entry.level == "INFO":
                count["INFO"] += 1
        return count

    def filter_by_time(self, start_dt, end_dt) -> list:
        sorted_entries = []
        for entry in self.entries:
            if start_dt <= entry.timestamp <= end_dt:
                sorted_entries.append(entry)
        sorted_entries.sort(key=lambda entry: entry.timestamp)
        return sorted_entries

    def frequency_per_hour(self, level="ERROR") -> float:
        filtered = [entry for entry in self.entries if entry.level == level]

        if not filtered:
            return 0.0

        min_dt = min(entry.timestamp for entry in filtered)
        max_dt = max(entry.timestamp for entry in filtered)

        time_delta = max_dt - min_dt
        hours = time_delta.total_seconds() / 3600.0

        if hours < 0.001:
            return float(len(filtered))

        return len(filtered) / hours