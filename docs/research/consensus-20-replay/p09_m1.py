"""p09 probe 1: p09 F1 and F3: unknown or misspelt keys, members and vocabularies in the catalogue and the oracle tables.
Usage: python3 -I -B p09_m1.py REPO (or the plans folder). Each case must print "refused" with
named errors; exits 1 if any case is ACCEPTED or ends in an EXCEPTION. Writes nothing."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import p09_mutants as M
W = M.setup(sys.argv[1])
run = M.run
TA = lambda W: W.CAT["TASK_ASSETS"]
run("TASK_ASSETS extra unknown key", lambda W: TA(W).__setitem__("BOGUS", (("A1.1",), False, "development evidence")))
run("TASK_ASSETS subject unknown name", lambda W: TA(W).__setitem__("B3", (("A1.1","ADMIT_D","ZZZ"), False, "development evidence")))
run("SIGNATURES extra key", lambda W: W.CAT["SIGNATURES"].__setitem__("BOGUS", W.CAT["SIGNATURES"]["B3"]))
run("INTERFACES extra key", lambda W: W.CAT["INTERFACES"].__setitem__("BOGUS", W.CAT["INTERFACES"]["ADMIT_D"]))
run("INTERFACES reader bogus need", lambda W: W.CAT["INTERFACES"].__setitem__("ADMIT_D", (W.CAT["INTERFACES"]["ADMIT_D"][0], W.CAT["INTERFACES"]["ADMIT_D"][1], W.CAT["INTERFACES"]["ADMIT_D"][2][:-1] + (("B2","zz"),))))
run("COMPOSITES extra key", lambda W: W.CAT["COMPOSITES"].__setitem__("BOGUS", (("all", ("A1.1",)),)))
run("COMPOSITES unknown member", lambda W: W.CAT["COMPOSITES"].__setitem__("F0", (("all", ("ZZZ",)),)))
run("STARTS extra key", lambda W: W.CAT["STARTS"].__setitem__("INIT.BOGUS", (("RTN","pass"),)))
run("RECIPE_BINDINGS extra key", lambda W: W.CAT["RECIPE_BINDINGS"].__setitem__("BOGUS", "F2"))
run("OUTPUT_CLASSES extra", lambda W: W.CAT["OUTPUT_CLASSES"].__setitem__("bogus_kind", ("Manifest","x")))
run("RELEASES extra", lambda W: W.CAT["RELEASES"].__setitem__("BOGUS", ("receipt", ("A1.1",), ("B3",))))
run("OPERAND_CONTRACT unknown key", lambda W: W.OPERAND_CONTRACT.__setitem__("BOGUS", {"A1.1": "subject"}))
run("OPERAND_CONTRACT bogus role", lambda W: W.OPERAND_CONTRACT.__setitem__("B4.basis", {"A1.1": "bogus"}))
run("OPERAND_ROLES unknown key", lambda W: W.OPERAND_ROLES.__setitem__("BOGUS", {"A1.1": "comparison file"}))
run("COMPARISON_SUBJECTS unknown key", lambda W: W.COMPARISON_SUBJECTS.__setitem__("BOGUS", {"A1.1"}))
run("DIRECT_OPERANDS unknown key", lambda W: W.DIRECT_OPERANDS.__setitem__("BOGUS", ("A1.1",)))
run("REFERENCE_BY_OP unknown node", lambda W: W.REFERENCE_BY_OP.__setitem__("teacherQ", "ZZZ"))
run("ON_REFERENCE unknown", lambda W: W.ON_REFERENCE.add("ZZZ"))
run("COMPOSITE_FORMS unknown key", lambda W: W.COMPOSITE_FORMS.__setitem__("ZZZ", (("all", {"A1.1"}),)))
run("ASSET_MODELS bogus family", lambda W: W.ASSET_MODELS.__setitem__("screen embedding model", ("zz", "embed")))
run("SCREENED unknown batch", lambda W: W.SCREENED.__setitem__("A1.5desc", "ZZZ"))
run("OP_CAMPAIGN unknown op", lambda W: W.OP_CAMPAIGN.__setitem__("zzz", {"RA_eval"}))
run("OP_CAMPAIGN unknown RA", lambda W: W.OP_CAMPAIGN.__setitem__("score", {"RA_eval","RA_zz"}))
run("FLOW unknown role", lambda W: W.FLOW.__setitem__("dev", W.FLOW["dev"]+["zz"]))
run("PORT_RECIPIENT_ROLES unknown role", lambda W: W.PORT_RECIPIENT_ROLES["receipt"].add("zz"))
run("KEY_DOMAIN tuple->list", lambda W: W.KEY_DOMAIN.__setitem__("A5.lfm2.conv", ["F2","F2"]))
run("CONSUME_EXEMPT unknown", lambda W: W.CONSUME_EXEMPT.__setitem__("ADMIT_D", ["B2","ZZZ"]))
# the real exemption kept, so the only cause left is the unknown operation, which the refusal must name
r = run("REQUIRE_EXCEPT bad op added, table kept", lambda W: W.REQUIRE_EXCEPT.add(("zz", "A1.3parent", "RULER_INTEGRITY_CORE")))
if not any("names the unknown operation zz" in x for x in r):
    M.BAD.append("REQUIRE_EXCEPT bad op not named"); print("NOT NAMED REQUIRE_EXCEPT bad op :: the refusal does not name zz")
run("DICTIONARY_HANDLES unknown", lambda W: W.DICTIONARY_HANDLES.add("ZZZ"))
run("CANDIDATE_OPS remove pack", lambda W: W.CANDIDATE_OPS.discard("pack"))
M.finish()
