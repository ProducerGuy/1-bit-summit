"""N22-03 isolated code removals for the disposable full-suite runner."""
edits = [
    (
        '        if k in attempt_at and f in request_at and attempt_at[k] == request_at[f] and attempt_order[k] < request_order[f]:\n',
        '        if False:\n',
    ),
    (
        '                    return None, "its history retries a primary attempt before its request issued at " + version\n',
        '                    pass\n',
    ),
]
refuses = [
    ["N22-03: a request policy issued after its own same-version preparation fault"],
    ["N22-03: a history that claims a retry of a same-version pre-issue attempt"],
]
