"""N22-01 removals for the disposable full-suite mutant runner; do not run on the actual checkout."""
edits = [
    (
        '                    closed_primary.update(request_work(req))\n',
        '                    pass\n',
    ),
    (
        '                return None, "its history dispatches request work after operational disposition at " + version\n',
        '                pass\n',
    ),
    (
        '            return None, "its history dispatches primary request work after an earlier disposition at " + version\n',
        '            pass\n',
    ),
]
refuses = [
    ["N22-01: a terminal-first closure never dispatches another primary subjob",
     "N22-01: a terminal-first closure also prevents later work"],
    ["N22-01: an issued history whose work follows its operational disposition"],
    ["N22-01: an issued history whose work follows its operational disposition"],
]
