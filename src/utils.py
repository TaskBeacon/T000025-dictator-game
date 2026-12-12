"""Allocation rules and running totals. BlockUnit owns all scheduling."""

from dataclasses import dataclass


@dataclass
class Controller:
    allocations: dict
    stakes: dict
    timeout_label: str
    self_total: int = 0
    other_total: int = 0

    @classmethod
    def from_dict(cls, config):
        allocations = config["allocation_profiles"]
        stakes = config["stake_levels"]
        # The localized instructions and menu specify these three shares.
        shares = {"generous": 0.3, "equal": 0.5, "selfish": 0.9}
        if set(allocations) != set(shares) or any(
            allocations[k]["self_ratio"] != ratio for k, ratio in shares.items()
        ):
            raise ValueError("Allocation ratios must match the displayed 30/50/90 percent menu")
        labels = [allocations[k]["label"] for k in shares] + [config["timeout_label"]]
        if not all(isinstance(v, str) and v.strip() for v in labels) or len(set(labels)) != 4:
            raise ValueError("Missing or duplicate allocation labels")
        values = [stakes[k] for k in ("low_stake", "medium_stake", "high_stake")]
        if (len(stakes) != 3 or any(type(x) is not int or x <= 0 or x % 10 for x in values)
                or not values[0] < values[1] < values[2]):
            raise ValueError("Stakes must be increasing positive multiples of ten")
        return cls(allocations, stakes, config["timeout_label"])

    def validate_settings(self, settings):
        if list(settings.key_list) != ["f", "space", "j"]:
            raise ValueError("Decision keys must match the instructions")
        if (len(settings.conditions) != 3 or set(settings.conditions) != set(self.stakes)
                or settings.trials_per_block % 3 or settings.condition_weights is not None):
            raise ValueError("Expected three balanced stake levels")

    def register_decision(self, condition, choice):
        stake = self.stakes[condition]
        timed_out = choice == "timeout"
        applied_choice = "equal" if timed_out else choice
        profile = self.allocations[applied_choice]
        self_amount = round(stake * profile["self_ratio"])
        other_amount = stake - self_amount
        self.self_total += self_amount
        self.other_total += other_amount
        return {
            "stake": stake, "choice": choice, "applied_choice": applied_choice,
            "choice_label": self.timeout_label if timed_out else profile["label"],
            "timed_out": timed_out, "self_ratio": profile["self_ratio"],
            "self_amount": self_amount, "other_amount": other_amount,
            "self_total": self.self_total, "other_total": self.other_total,
        }


def summarize_choices(rows):
    valid = [row["choice"] for row in rows if not row["timed_out"]]
    n = len(valid)
    return {
        "valid_count": n, "timeout_count": len(rows) - n,
        **{f"{key}_rate": f"{valid.count(key) / n:.1%}" if n else "—"
           for key in ("generous", "equal", "selfish")},
    }
