import json

import pytest
from typer.testing import CliRunner

from vmware_pilot.cli import app

runner = CliRunner()
FACTS = {
    "live_patch_eligible": True,
    "maintenance_required": False,
    "reboot_required": False,
    "back_in_time_compatible": True,
}


def run_preview(mode=None, facts=None):
    args = ["host-readiness", "--facts-json", json.dumps(facts or {})]
    if mode is not None:
        args += ["--mode", mode]
    result = runner.invoke(app, args)
    assert result.exit_code == 0, result.output
    data = json.loads(result.output)
    assert data["executable"] is False
    assert data["execution_steps"] == []
    assert data["automatic_fallback"] is None
    return data


def test_positive_claims_stay_a_nonexecutable_preview():
    data = run_preview("live_patch", FACTS)
    assert data["facts"] == FACTS and data["blockers"] == []


def test_missing_claims_and_mode_are_explicit():
    data = run_preview()
    assert data["requested_mode"] is None
    assert set(data["missing_evidence"]) == set(FACTS)
    assert "mode_not_selected" in data["blockers"]


@pytest.mark.parametrize("value", [False, None, "true", 1])
def test_live_patch_requires_boolean_eligibility(value):
    data = run_preview("live_patch", {**FACTS, "live_patch_eligible": value})
    assert "live_patch_eligibility_not_confirmed" in data["blockers"]


def test_reboot_and_compatibility_conflicts_never_choose_a_fallback():
    data = run_preview(
        "live_patch", {**FACTS, "reboot_required": True, "back_in_time_compatible": False}
    )
    assert "live_patch_conflicts_with_reboot_requirement" in data["blockers"]
    assert "upgrade_compatibility_not_satisfied" in data["blockers"]


@pytest.mark.parametrize(
    "duplicate",
    [
        '"reboot_required":true,"reboot_required":false',
        '"reboot_required":true,"reboot_required":true',
        '"reboot_required":true,"reboot_\\u0072equired":false',
    ],
)
def test_duplicate_known_keys_are_rejected_without_echoing_claims(duplicate):
    result = runner.invoke(
        app, ["host-readiness", "--facts-json", "{" + duplicate + ',"other":"private-sentinel"}']
    )
    assert result.exit_code != 0
    assert "Known claims must not be repeated" in result.output
    assert "private-sentinel" not in result.output


@pytest.mark.parametrize("text", ["[]", "null", "broken", '"text"'])
def test_invalid_claim_containers_are_rejected(text):
    result = runner.invoke(app, ["host-readiness", "--facts-json", text])
    assert result.exit_code != 0
    assert "Claims must be" in result.output


def test_unknown_nested_claims_do_not_become_facts_or_output():
    data = run_preview("reboot_remediation", {**FACTS, "other": {"secret": "private-sentinel"}})
    assert data["facts"] == FACTS
    assert "private-sentinel" not in json.dumps(data)


def test_invalid_mode_is_rejected():
    result = runner.invoke(app, ["host-readiness", "--mode", "auto"])
    assert result.exit_code != 0
    assert "Mode must be live_patch or reboot_remediation" in result.output


def test_oversized_claims_are_rejected():
    result = runner.invoke(app, ["host-readiness", "--facts-json", " " * 16385])
    assert result.exit_code != 0
    assert "Claims JSON is too large" in result.output
