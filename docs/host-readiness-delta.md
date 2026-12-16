# Host-readiness candidate delta

Base: `d320ebd9fc28429f2a45ba560248babf02e116ea` (main).
Candidate: `pilot-readiness-duplicate-v1/VMware-Pilot`.

| Area | Current main / applied delta |
| --- | --- |
| Local preview | Absent; reuse the four-claim helper and CLI from the latest candidate. |
| Duplicate claims | Reuse rejection of repeated known top-level JSON keys, including escaped aliases. |
| Regression | Add CLI checks for positive/missing/invalid claims, conflicts, ignored fields and duplicate keys. |
| Versions | Retain current 2.5.1 fields and release pins; omit candidate 2.5.2 bumps. |
| LCM catalog | Already delivered through PR48; keep the current snapshot. |
| Remote execution and security | No connector, executor, Policy, confirmation or audit changes. |
| Documentation | Add the source-only preview and parameter contract in English and Chinese. |

The preview consumes supplied claims, not vendor response fields. Actual host
eligibility, maintenance/reboot facts and Back In Time compatibility require
external evidence. Aria 9.1.2 environment/API/BOM verification remains open in
the wider task. This delivery adds the existing Pilot candidate only.
