"""Local host-remediation planning evidence; never an executable workflow."""


def preview_host_readiness(requested_mode, supplied_facts):
    """Inputs are local normalized claims, not invented vendor response fields.

    No endpoint, task submission, credentials, execution steps or fallback.
    This preview cannot be converted to an executable Workflow by this helper.
    """
    if requested_mode not in (None, "live_patch", "reboot_remediation"):
        raise ValueError("Unsupported planning mode")
    data = supplied_facts if isinstance(supplied_facts, dict) else {}
    keys = (
        "live_patch_eligible",
        "maintenance_required",
        "reboot_required",
        "back_in_time_compatible",
    )
    facts = {k: data.get(k) if type(data.get(k)) is bool else None for k in keys}
    missing = [k for k, v in facts.items() if v is None]
    blockers = []
    if requested_mode is None:
        blockers.append("mode_not_selected")
    if requested_mode == "live_patch" and facts["live_patch_eligible"] is not True:
        blockers.append("live_patch_eligibility_not_confirmed")
    if requested_mode == "live_patch" and facts["reboot_required"] is True:
        blockers.append("live_patch_conflicts_with_reboot_requirement")
    if facts["back_in_time_compatible"] is False:
        blockers.append("upgrade_compatibility_not_satisfied")
    return {
        "requested_mode": requested_mode,
        "facts": facts,
        "missing_evidence": missing,
        "blockers": blockers,
        "executable": False,
        "execution_steps": [],
        "automatic_fallback": None,
        "scope": "supplied_claims_preview_only_not_live_verification",
    }
