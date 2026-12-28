"""A small made-up company system. Nothing real can break here."""
import json
from pathlib import Path


class Company:
    def __init__(self, name):
        self.data = json.loads(Path("outages.json").read_text(encoding="utf-8"))[name]
        self.goal, self.fixed, self.actions = self.data["goal"], False, []

    def list_services(self):
        if self.fixed:
            return {s: "running" for s in self.data["services"]}
        return self.data["services"]

    def read_log(self, service):
        if service not in self.data["logs"]:
            raise ValueError(f"Unknown service {service}. Use one of: {', '.join(self.data['logs'])}.")
        if self.fixed:
            return ["INFO  everything works again"]
        return self.data["logs"][service]

    def list_changes(self):
        return self.data["changes"]

    def undo_change(self, change_id, reason):
        if change_id not in [c["id"] for c in self.data["changes"]]:
            raise ValueError(f"Unknown change {change_id}.")
        self.actions.append(change_id)
        self.fixed = self.fixed or change_id == self.data["fix"]
        return f"{change_id} is undone. Now check the services again."


def tool(name, description, **fields):
    return {"type": "function", "name": name, "description": description,
            "parameters": {"type": "object", "properties": {k: {"type": "string", "description": v} for k, v in fields.items()}, "required": list(fields)}}


READ = [
    tool("list_services", "Shows all services and their status now."),
    tool("read_log", "Shows the last log lines of one service.", service="shop, payment, database or mail"),
    tool("list_changes", "Shows today's changes: number, time, service and text."),
]
WRITE = [tool("undo_change", "Undoes one change. This changes the real system, so do it only when the logs prove the cause.",
              change_id="For example C-12", reason="Why this change is the cause, in one short sentence, with the proof from the log")]
