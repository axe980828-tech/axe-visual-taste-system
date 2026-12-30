# Machine-readable acceptance contract

Use when a task contains conflicting requirements, locked changes, high-risk handoff or reproducible evaluation. JSON structure:
- mode: create/adapt/critique/revise/prompt
- profile: axe/neutral/custom
- locked, changes, conditional, unknown: arrays of unique variable identifiers; no overlap.
- unknown: unresolved material variables (nonessential uncertainties can be disclosed separately); each makes release provisional.
- conditional_observations: object mapping each conditional variable to {status: PASS|FAIL|UNVERIFIED|NA, evidence: string}; NA means not exercised.
- observations: object mapping every locked variable to {status: PASS|FAIL|UNVERIFIED, evidence: string}.
- gates: mapping G1..G5 to {status: PASS|FAIL|UNVERIFIED|NA, evidence: string}.
- exceptions: list of {rule, higher_priority, decision, verification} strings; use [] if none.
- requested_checks: array of uniquely named checks, results: mapping each to {status: PASS|FAIL|UNVERIFIED, evidence: string}.
- proposed_release: ready/provisional/blocked.
G1 and G5 cannot be NA; G2 cannot be NA for a revision. Checker returns blocked on FAIL, provisional on any UNVERIFIED or unresolved unknown, ready otherwise. It cannot verify that a claim is true or that the list of locks is complete. Always inspect independent artifacts. Examples in the repository evaluation fixtures, not prerequisites for using the skill.
