"""The reviewer's J01-J10 and J21-J27 schedule cases, translated to the ordered-recipe fixtures.
Usage: python3 -I -B recipe_cases_v9.py <repo root>"""
from pathlib import Path
import sys, runpy
w = runpy.run_path(str(Path(sys.argv[1]).resolve() / "docs/plans/workflow.py"))
sim = w["simulate"]
def ex(name, want, **kw):
    try:
        s = sim(**kw); got = "ACCEPTED"
        extra = {k: s.recipes.get(k) for k in ("A4.5train", "A3.confirm.prism", "A5.lfm2.conv", "A6.fresh.T4", "A6.fresh.T8") if s.recipes.get(k)}
        extra.update({k: s.get(k, "NOT_RUN") for k in ("T3", "RACE_COMPLETE", "A4.5train", "A3.confirm.prism", "A4.4armRaw", "A4.4arm0")})
    except ValueError as e:
        got, extra = "REFUSED", str(e)[:150]
    print(("ok  " if got == want else "BAD ") + name, got, extra)
ex("J01 raw as a later race stage", "ACCEPTED", variants={"A4.4armN": "raw"})
ex("J02 staged KL+onpol confirmed as onpol only", "REFUSED", variants={"A4.4arm0": "kl", "A4.4armN": "onpol", "A4.5train": "onpol"}, selected={"A4.5train": "A4.4armN"})
ex("J02b the same, run with its whole recipe", "ACCEPTED", variants={"A4.4arm0": "kl", "A4.4armN": "onpol", "A4.5train": ("kl", "onpol")}, selected={"A4.5train": "A4.4armN"})
ex("J03 late Prism from KL+raw confirmed as onpol only", "REFUSED", variants={"A3.2": "kl_raw", "A3.confirm.prism": "onpol"}, selected={"A3.confirm.prism": "A3.3late"})
ex("J03b the same with its three-stage recipe", "ACCEPTED", variants={"A3.2": "kl_raw", "A3.confirm.prism": ("kl", "kl_raw", "onpol")}, selected={"A3.confirm.prism": "A3.3late"})
ex("J04 a free frozen value", "REFUSED", prior={"A4.5train": "kl_then_onpol"})
ex("J05 label-only recovery control", "ACCEPTED", variants={"A3.1": "teacher_answer_ce"})
ex("J06 forced valid score with its request blocked", "ACCEPTED", forced={"REQ.a45": "BLOCKED", "A4.5score": "PASS"})
ex("J07 map candidate with its own selector blocked", "REFUSED", forced={"A4.6sel": "BLOCKED"}, selected={"A4.5train": "A4.6"})
ex("J08 pilot infeasible though teacher targets admitted", "REFUSED", forced={"A4.4pilot": "UNAVAILABLE"}, variants={"A4.4arm0": "verified_ce"}, selected={"A4.5train": "A4.4arm0"})
ex("J09 KL+raw then on-policy", "ACCEPTED", variants={"A4.4arm0": "kl_raw", "A4.4armN": "onpol"}, selected={"A4.5train": "A4.4armN"})
ex("J10 pilot infeasible bare", "REFUSED", forced={"A4.4pilot": "UNAVAILABLE"})
ex("J21 raw text unavailable, raw arm infeasible with evidence", "ACCEPTED", forced={"RAW_ASM": "FAIL", "A4.4armRaw": "UNAVAILABLE"})
s = sim(forced={"RAW_ASM": "FAIL", "A4.4armRaw": "UNAVAILABLE"})
print(("ok  " if s.get("T3") is None and s.get("RACE_COMPLETE") == "PASS" else "BAD ") + "J21 reduced design: race closes, T3 not awarded", s.get("T3"), s.get("RACE_COMPLETE"))
ex("J22 early on-policy selected for Prism", "ACCEPTED", selected={"A3.confirm.prism": "A3.3early"})
ex("J23 staged recipe on a failed KL predecessor", "REFUSED", forced={"A4.4arm0": "FAIL"}, variants={"A4.4armN": "onpol", "A4.5train": ("kl", "onpol")}, selected={"A4.5train": "A4.4armN"})
ex("J24 plain candidate with the plain selector blocked", "REFUSED", forced={"A4.4": "BLOCKED"}, selected={"A4.5train": "A4.4arm0"})
v1 = sim(variants={"A4.4arm0": "kl"})
ex("J25 distinct T4 and T8 identities", "ACCEPTED", variants={"A4.4arm0": "verified_ce"}, selected={"A4.5train": "A4.4arm0"}, prior=v1, awards={"T8": "prior"})
ex("J25b a replica forced to another recipe than its award", "REFUSED", variants={"A4.4arm0": "verified_ce", "A6.fresh.T8": "verified_ce"}, selected={"A4.5train": "A4.4arm0"}, prior=v1, awards={"T8": "prior"})
ex("J26 terminal-first with the scorer blocked", "ACCEPTED", forced={"A4.5score": "BLOCKED"}, terminal_first={"DISP.a45": "owner_stop"})
ex("J27 A4.7 selected with no earlier schedule", "REFUSED", selected={"A4.5train": "A4.7"})
ex("J27b A4.7 selected from an earlier schedule", "ACCEPTED", selected={"A4.5train": "A4.7"}, prior=v1)
ex("X  T8 prior award but the earlier schedule never awarded T8", "REFUSED", prior=sim(forced={"T8": "FAIL"}), awards={"T8": "prior"})
