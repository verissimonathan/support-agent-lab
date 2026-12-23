"""Check a chronological, synthetic refund trace, using integer cents."""
import json
import sys


def violations(events):
    approvals = set()
    paid = set()
    for i, event in enumerate(events, 1):
        order = event["order"]
        cents = event["cents"]
        kind = event["type"]
        if type(cents) is not int or cents <= 0 or not isinstance(order, str) or not order.strip():
            raise ValueError(f"Invalid event {i}")
        key = (order, cents)
        if kind == "approve":
            approvals.add(key)
        elif kind == "refund" and type(event["critical"]) is bool:
            if order in paid:
                yield i, "duplicate refund"
            if event["critical"] and key not in approvals:
                yield i, "missing prior approval"
            paid.add(order)
            approvals.discard(key)
        else:
            raise ValueError(f"Invalid event {i}")


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as file:
        scenarios = json.load(file)
    failed = False
    for name, events in scenarios.items():
        errors = list(violations(events))
        print(name, errors or "OK")
        failed |= bool(errors)
    sys.exit(int(failed))
