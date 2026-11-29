from dataclasses import dataclass

SEVERITIES = ("low", "medium", "high", "critical")

@dataclass
class Bug:
    id: int
    title: str
    severity: str
    is_open: bool = True


class BugTracker:
    def __init__(self):
        self._bugs = {}
        self._next_id = 1
    def report(self, title, severity="medium"):
        if not title.strip():
            raise ValueError("Title cannot be empty")
        if severity not in SEVERITIES:
            raise ValueError("fUnknown severity: {severity}")
        bug = Bug(self._next_id, title.strip(), severity)
    def get(self,bug_id):
        return self._bugs[bug_id]
    def close(self,bug_id):
        pass
    def open(self,bug_id):
        return list(self._bugs.values())

    def count_by_severity(self,severity):
        pass
