from pathlib import Path
import pytest
import yaml
from psyflow import TaskSettings, BlockUnit
from src.utils import Controller, summarize_choices


def config():
    return yaml.safe_load((Path(__file__).resolve().parents[1]/"config/config.yaml").read_text(encoding="utf8"))


def test_stakes_and_totals():
    cfg = config()
    controller = Controller.from_dict(cfg["controller"])
    settings = TaskSettings.from_dict(cfg["task"])
    controller.validate_settings(settings)
    for b in range(3):
        block = BlockUnit(block_id=f"block_{b}", block_idx=b, settings=settings, window=None, keyboard=None)
        block.generate_conditions()
        assert all(block.conditions.count(k) == 8 for k in controller.stakes)
    for level in settings.conditions:
        rows = [controller.register_decision(level, c) for c in ("generous","equal","selfish","timeout")]
        stake = controller.stakes[level]
        assert [r["self_amount"] for r in rows] == [round(stake*f) for f in (.3,.5,.9,.5)]
        assert all(r["other_amount"] + r["self_amount"] == stake for r in rows)
        assert rows[-1]["choice"] == "timeout" and rows[-1]["applied_choice"] == "equal"
        assert summarize_choices(rows)["equal_rate"] == "33.3%"
        assert summarize_choices(rows[-1:])["equal_rate"] == "—"
        assert summarize_choices(rows)["timeout_count"] == 1
    assert controller.self_total + controller.other_total == 240


@pytest.mark.parametrize("stake", [-5, 15, 30, 0, 10.5])
def test_reject_invalid_stakes(stake):
    cfg = config()["controller"]
    cfg["stake_levels"]["low_stake"] = stake
    with pytest.raises(ValueError):
        Controller.from_dict(cfg)
