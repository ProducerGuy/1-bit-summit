"""Repair 22 port of historical p10_make_mutant.py edit 0.
The approved finite exact-request retry rule replaced its original two-clause guard.
This table removes the whole replacement guard, preserving the old mutation's intent.
The historical runner applies it to a disposable copy, never this repository.
"""
edits = [(
    '        if (inherited.get(k) != TECH or "DISP." + f in inherited or remaining[f] < requested_retries[f]\n'
    '                or (k, issued_faults.get(k)) not in policy[1] or "REQ." + f not in inherited\n'
    '                or attempt_at.get(k, -1) < request_at.get(f, len(history))):\n'
    '            raise PlanningRefusal("BAD_RETRY"',
    '        if False:\n            raise PlanningRefusal("BAD_RETRY"'),
]
refuses = [["Rejected fixture: FX-N20-02-01 ", "Rejected fixture: FX-N20-02-11 ",
            "P6: two finite authorized retries consume two exact job attempts"]]
