# Asset and port crosswalk

One row per typed interface of the execution graph, with its asset class (`inventory.md`, section 1A), its permitted producers, its exact readers and their operations, the roles on each side, its scope, whether it is required, and how it is admitted and invalidated. The rows are rendered from the reviewed catalogue (`catalogue.py`), which `workflow.py` checks against the graph exactly and both ways, and the checker also verifies that this file names exactly the catalogue's interfaces. A missing, extra or wrongly classified port is a planning defect.

Admission and identity, for every row: an instance enters a reader only under its own admission or certificate for that exact purpose and scope, with its immutable content identity, producer instance, family and lineage checked by the production gate (`shared-rules.md`, section 2E, item 7). Invalidation, for every row: a revoked admission, a changed producer artifact or lock, or a changed item universe invalidates every unexecuted reader of that instance and needs explicit adjudication of evidence already produced (`inventory.md`, section 1A, independent states).

## 1. Typed interfaces

| Port | Class: subtype | Made by | Readers (operations) | Roles: makers to readers | Scope | Required |
|---|---|---|---|---|---|---|
| ADMIT_D | D splits: admitted D panel, per family | B2.screen, SCREEN, SCREEN.static | A1.4 (fwd, kl, pilotV, readD, teacherQ); A2.3 (fwd, kl, readD, teacherQ); A2.3.boole (fwd, kl, readD, teacherQ); A2.4swap (fwd, interv, readD, teacherQ); A4.1Lf (fwd, kl, pilotV, readD, teacherQ); B11.qwen (dict, fwd, interv, readD); B11.relboole (dict, fwd, interv, readD); B11.relprism (dict, fwd, interv, readD); B12 (fwd, readD); B2; B3 (fwd, readD, teacherQ); B4.basis (dict, fwd, readD); B4d (fwd, readD, teacherQ); B4d.boole (fwd, readD, teacherQ); B4p (fwd, readD, teacherQ); B5native (fwd, readD, teacherQ); B5overlay (dict, fwd, readD); B6model (fwd, labelModel, readD); B6native (fwd, readD); B7cov (fwd, readD); B7sem (fwd, readD); B8.confirm (fwd, interv, readD); B8.first (dict, fwd, interv, readD); B8.roletest (fwd, interv, readD); B8.site (dict, fwd, interv, readD); B9 (fwd, interv, readD); CHILD.qwen.disc (dict, fwd, interv, readD); CHILD.qwen.discmodel (fwd, labelModel, readD); CHILD.qwen.joint (fwd, interv, readD); CHILD.qwen.roletest (fwd, interv, readD); CHILD.qwen.sites (fwd, interv, readD); CHILD.qwen.struct (fwd, readD); CHILD.relboole.disc (dict, fwd, interv, readD); CHILD.relboole.discmodel (fwd, labelModel, readD); CHILD.relboole.joint (fwd, interv, readD); CHILD.relboole.roletest (fwd, interv, readD); CHILD.relboole.sites (fwd, interv, readD); CHILD.relboole.struct (fwd, readD); CHILD.relprism.disc (dict, fwd, interv, readD); CHILD.relprism.discmodel (fwd, labelModel, readD); CHILD.relprism.joint (fwd, interv, readD); CHILD.relprism.roletest (fwd, interv, readD); CHILD.relprism.sites (fwd, interv, readD); CHILD.relprism.struct (fwd, readD) | steward_priv to dev | qwen | required by every reader |
| ADMIT_D.lfm2 | D splits: admitted D panel, per family | SCREEN, SCREEN.static | B11.lfm2 (dict, fwd, interv, readD_lfm2); B13.lfm2.disc (dict, fwd, interv, readD_lfm2); B13.lfm2.discmodel (fwd, labelModel, readD_lfm2); B13.lfm2.joint (fwd, interv, readD_lfm2); B13.lfm2.roletest (fwd, interv, readD_lfm2); B13.lfm2.sites (fwd, interv, readD_lfm2); B13.lfm2.struct (fwd, readD_lfm2); CHILD.lfm2.disc (dict, fwd, interv, readD_lfm2); CHILD.lfm2.discmodel (fwd, labelModel, readD_lfm2); CHILD.lfm2.joint (fwd, interv, readD_lfm2); CHILD.lfm2.roletest (fwd, interv, readD_lfm2); CHILD.lfm2.sites (fwd, interv, readD_lfm2); CHILD.lfm2.struct (fwd, readD_lfm2) | steward_priv to fmap_lfm2 | lfm2 | required by every reader |
| ADMIT_D.lfm3 | D splits: admitted D panel, per family | SCREEN, SCREEN.static | B11.lfm3 (dict, fwd, interv, readD_lfm3); B13.lfm3.disc (dict, fwd, interv, readD_lfm3); B13.lfm3.discmodel (fwd, labelModel, readD_lfm3); B13.lfm3.joint (fwd, interv, readD_lfm3); B13.lfm3.roletest (fwd, interv, readD_lfm3); B13.lfm3.sites (fwd, interv, readD_lfm3); B13.lfm3.struct (fwd, readD_lfm3); CHILD.lfm3.disc (dict, fwd, interv, readD_lfm3); CHILD.lfm3.discmodel (fwd, labelModel, readD_lfm3); CHILD.lfm3.joint (fwd, interv, readD_lfm3); CHILD.lfm3.roletest (fwd, interv, readD_lfm3); CHILD.lfm3.sites (fwd, interv, readD_lfm3); CHILD.lfm3.struct (fwd, readD_lfm3) | steward_priv to fmap_lfm3 | lfm3 | required by every reader |
| ADMIT_ENG | Engineering fixtures: LFM2-350M engineering set | SCREEN.static | A5.check350 (fwdFix, trainE) | steward_priv to dev | lfm2 | required by every reader |
| ADMIT_PROMPTS | Prompt pool and admitted prompt batches: admitted prompts, per family | SCREEN, SCREEN.static | A1.5gen (genTeacher, teacherQ); ONGEN.conf (genStudent); ONGEN.early (genStudent); ONGEN.late (genStudent); ONGEN.race (genStudent); ONGEN.recconf.boole (genStudent); ONGEN.recconf.prism (genStudent); ONGEN.repfresh.T4 (genStudent); ONGEN.repfresh.T8 (genStudent); ONGEN.repreplay.T4 (genStudent); ONGEN.repreplay.T8 (genStudent) | steward_priv to dev, replicator | qwen | required by every reader |
| ADMIT_PROMPTS.lfm2 | Prompt pool and admitted prompt batches: admitted prompts, per family | SCREEN, SCREEN.static | A5.lfm2.gen (genTeacher_lfm2, teacher_lfm2); ONGEN.lfm2 (genStudent); ONGEN.repfresh.T5a (genStudent); ONGEN.repreplay.T5a (genStudent) | steward_priv to dev, replicator | lfm2 | required by every reader |
| ADMIT_PROMPTS.lfm3 | Prompt pool and admitted prompt batches: admitted prompts, per family | SCREEN, SCREEN.static | A5.lfm3.gen (genTeacher_lfm3, teacher_lfm3); ONGEN.lfm3 (genStudent); ONGEN.repfresh.T5b (genStudent); ONGEN.repreplay.T5b (genStudent) | steward_priv to dev, replicator | lfm3 | required by every reader |
| ADMIT_TGEN | Teacher response cache and targets: admitted generated batch and cache | A1.5desc | A1.5 (readT, teacherQ, train) | steward_priv to dev | qwen | required by every reader |
| ADMIT_TRAW | Source corpus and admitted raw text: admitted raw text, per family | SCREEN, SCREEN.static | RAW_ASM | steward_priv to dev | qwen | required by every reader |
| ADMIT_TRAW.lfm2 | Source corpus and admitted raw text: admitted raw text, per family | SCREEN, SCREEN.static | RAW_ASM.lfm2 | steward_priv to dev | lfm2 | required by every reader |
| ADMIT_TRAW.lfm3 | Source corpus and admitted raw text: admitted raw text, per family | SCREEN, SCREEN.static | RAW_ASM.lfm3 | steward_priv to dev | lfm3 | required by every reader |
| ADMIT_VAUDIT.1 | Selection and audit panels: reserve audit panel | V_ALLOC.1 | A4.4audit (auditV, fwd, teacherQ) | steward_priv to reserve_audit | qwen | required by every reader |
| ADMIT_VPILOT | Selection and audit panels: reserve pilot V_pilot | SCREEN, SCREEN.static | A1.4 (fwd, kl, pilotV, readD, teacherQ); A2.4 (fwd, pack, pilotV, teacherQ); A4.1Lf (fwd, kl, pilotV, readD, teacherQ) | steward_priv to dev | qwen | required by every reader |
| ADMIT_VSELECT.1 | Selection and audit panels: selection panel | V_ALLOC.1 | V_READY | steward_priv to dev | qwen | required by every reader |
| ADMIT_VSELECT.2 | Selection and audit panels: selection panel | V_ALLOC.2 | A4.7sel (fwd, kl, selVfresh, teacherQ); F1s.v2 | steward_priv to dev | qwen | required by every reader |
| ANCHOR_F | Score artifacts and anchors: registered anchor | T2score.cov | F-rungs; QUAL; T8 | evaluator to adjudicator | qwen, formula | required by every reader |
| ANCHOR_R.boole | Score artifacts and anchors: registered anchor | A3.anchor.boole | R-rungs.boole | evaluator to adjudicator | qwen, boole | required by every reader |
| ANCHOR_R.prism | Score artifacts and anchors: registered anchor | A1.3rel.prism | R-rungs.prism | evaluator to adjudicator | qwen, prism | required by every reader |
| ARM_CKPT | Packed file or checkpoint: arm checkpoint | A4.4arm0, A4.4armN, A4.4armRaw | A4.4 (fwd, kl, selV, teacherQ); A4.4cut (fwd, kl, selV, teacherQ) | dev to dev | qwen, formula | required by every reader |
| BASIS | Dictionary or feature asset: per-site basis certificate | B4.basis | B4d (fwd, readD, teacherQ); B4d.boole (fwd, readD, teacherQ); B4p (fwd, readD, teacherQ); B5overlay (dict, fwd, readD) | dev to dev | qwen | required by every reader |
| CALIB_T | Calibration T: admitted calibration text, per family | SCREEN, SCREEN.static | A4.1cov (calT, fwd, pack, teacherQ); A4.2 (calT, fwd, pack, teacherQ); A4.startgen (calT, fwd, pack, teacherQ) | steward_priv to dev | qwen | required by every reader |
| CALIB_T.lfm2 | Calibration T: admitted calibration text, per family | SCREEN, SCREEN.static | A5.lfm2.floor (calT_lfm2, fwd, pack, teacher_lfm2) | steward_priv to dev | lfm2 | required by every reader |
| CALIB_T.lfm3 | Calibration T: admitted calibration text, per family | SCREEN, SCREEN.static | A5.lfm3.floor (calT_lfm3, fwd, pack, teacher_lfm3) | steward_priv to dev | lfm3 | required by every reader |
| CHILD_ROLE_HYP.lfm2 | Map certificates: child role hypothesis | CHILD.lfm2.disc, CHILD.lfm2.discmodel | CHILD.lfm2.roletest (fwd, interv, readD_lfm2) | fmap_lfm2 to fmap_lfm2 | lfm2 | required by every reader |
| CHILD_ROLE_HYP.lfm3 | Map certificates: child role hypothesis | CHILD.lfm3.disc, CHILD.lfm3.discmodel | CHILD.lfm3.roletest (fwd, interv, readD_lfm3) | fmap_lfm3 to fmap_lfm3 | lfm3 | required by every reader |
| CHILD_ROLE_HYP.qwen | Map certificates: child role hypothesis | CHILD.qwen.disc, CHILD.qwen.discmodel | CHILD.qwen.roletest (fwd, interv, readD) | dev to dev | qwen | required by every reader |
| CHILD_ROLE_HYP.relboole | Map certificates: child role hypothesis | CHILD.relboole.disc, CHILD.relboole.discmodel | CHILD.relboole.roletest (fwd, interv, readD) | dev to dev | qwen | required by every reader |
| CHILD_ROLE_HYP.relprism | Map certificates: child role hypothesis | CHILD.relprism.disc, CHILD.relprism.discmodel | CHILD.relprism.roletest (fwd, interv, readD) | dev to dev | qwen, prism | required by every reader |
| CHILD_ROLE_RESULT.lfm2 | Map certificates: child role-test result | CHILD.lfm2.roletest | CHILD.lfm2.role | fmap_lfm2 to fmap_lfm2 | lfm2 | required by every reader |
| CHILD_ROLE_RESULT.lfm3 | Map certificates: child role-test result | CHILD.lfm3.roletest | CHILD.lfm3.role | fmap_lfm3 to fmap_lfm3 | lfm3 | required by every reader |
| CHILD_ROLE_RESULT.qwen | Map certificates: child role-test result | CHILD.qwen.roletest | CHILD.qwen.role | dev to dev | qwen | required by every reader |
| CHILD_ROLE_RESULT.relboole | Map certificates: child role-test result | CHILD.relboole.roletest | CHILD.relboole.role | dev to dev | qwen | required by every reader |
| CHILD_ROLE_RESULT.relprism | Map certificates: child role-test result | CHILD.relprism.roletest | CHILD.relprism.role | dev to dev | qwen, prism | required by every reader |
| CKPT.conf | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A4.5train, INIT.conf | ONGEN.conf (genStudent) | dev to dev | qwen, formula | required by every reader |
| CKPT.early | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A3.3early, INIT.early | ONGEN.early (genStudent) | dev to dev | qwen, prism | required by every reader |
| CKPT.late | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A3.3late, INIT.late | ONGEN.late (genStudent) | dev to dev | qwen, prism | required by every reader |
| CKPT.lfm2 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A5.lfm2.conv, INIT.lfm2 | ONGEN.lfm2 (genStudent) | dev to dev | lfm2, formula | required by every reader |
| CKPT.lfm3 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A5.lfm3.conv, INIT.lfm3 | ONGEN.lfm3 (genStudent) | dev to dev | lfm3, formula | required by every reader |
| CKPT.race | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A4.4arm0, A4.4armN, A4.4armRaw, A4.6, A4.6einit, A4.7, INIT.race | ONGEN.race (genStudent) | dev to dev | qwen, formula | required by every reader |
| CKPT.recconf.boole | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A3.confirm.boole, INIT.recconf.boole | ONGEN.recconf.boole (genStudent) | dev to dev | qwen, boole | required by every reader |
| CKPT.recconf.prism | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A3.confirm.prism, INIT.recconf.prism | ONGEN.recconf.prism (genStudent) | dev to dev | qwen, prism | required by every reader |
| CKPT.repfresh.T4 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A6.fresh.T4, INIT.repfresh.T4 | ONGEN.repfresh.T4 (genStudent) | replicator to replicator | qwen, formula | required by every reader |
| CKPT.repfresh.T5a | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A6.fresh.T5a, INIT.repfresh.T5a | ONGEN.repfresh.T5a (genStudent) | replicator to replicator | lfm2, formula | required by every reader |
| CKPT.repfresh.T5b | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A6.fresh.T5b, INIT.repfresh.T5b | ONGEN.repfresh.T5b (genStudent) | replicator to replicator | lfm3, formula | required by every reader |
| CKPT.repfresh.T8 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A6.fresh.T8, INIT.repfresh.T8 | ONGEN.repfresh.T8 (genStudent) | replicator to replicator | qwen, formula | required by every reader |
| CKPT.repreplay.T4 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A6.replay.T4, INIT.repreplay.T4 | ONGEN.repreplay.T4 (genStudent) | replicator to replicator | qwen, formula | required by every reader |
| CKPT.repreplay.T5a | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A6.replay.T5a, INIT.repreplay.T5a | ONGEN.repreplay.T5a (genStudent) | replicator to replicator | lfm2, formula | required by every reader |
| CKPT.repreplay.T5b | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A6.replay.T5b, INIT.repreplay.T5b | ONGEN.repreplay.T5b (genStudent) | replicator to replicator | lfm3, formula | required by every reader |
| CKPT.repreplay.T8 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is the verified initializer) | A6.replay.T8, INIT.repreplay.T8 | ONGEN.repreplay.T8 (genStudent) | replicator to replicator | qwen, formula | required by every reader |
| CLAIM_CAND.lfm2 | Experiment registry: frozen confirmation cohort | A5.lfm2.conv | H_CONFIRM.lfm2 (scoreH_lfm2) | dev to H | lfm2 | required by every reader |
| CLAIM_CAND.lfm3 | Experiment registry: frozen confirmation cohort | A5.lfm3.conv | H_CONFIRM.lfm3 (scoreH_lfm3) | dev to H | lfm3 | required by every reader |
| CLAIM_CAND.qwen | Experiment registry: frozen confirmation cohort | A3.confirm.boole, A3.confirm.prism, A4.5train | H_CONFIRM.qwen (scoreH_qwen) | dev to H | qwen | required by every reader |
| FIRST_QUAL | Score artifacts and anchors: first-qualified record, adjudicator-private | QUAL | F2 | adjudicator to declass | qwen, formula | required by every reader |
| FIXTURE | Engineering fixtures: admitted synthetic and public fixtures | SCREEN.static, SYNTH_FIX | A1.1 (fwdFix); A1.2c (fwdFix); A2.3pre (fwdFix, teacherQ); A2.3pre.boole (fwdFix, teacherQ); A5.check350 (fwdFix, trainE); A5.lfm2.pin (fwdFix); A5.lfm3.pin (fwdFix); B3.parity (fwdFix) | dev, steward_priv to dev | shared | required by every reader |
| GUIDED_CAND | Packed file or checkpoint: map-guided candidate | A4.6, A4.6einit | A4.6sel (fwd, kl, selV, teacherQ) | dev to dev | qwen, formula | required by every reader |
| PARENT_ARCHIVE.lfm2 | Path replay and trace: sealed parent generations | B13.lfm2.gen | B13.lfm2.paths (audit_lfm2, fwd, interv) | evaluator to auditor | lfm2 | required by every reader |
| PARENT_ARCHIVE.lfm3 | Path replay and trace: sealed parent generations | B13.lfm3.gen | B13.lfm3.paths (audit_lfm3, fwd, interv) | evaluator to auditor | lfm3 | required by every reader |
| PARENT_ARCHIVE.qwen | Path replay and trace: sealed parent generations | A1.3parent | B10parent (auditQ, fwd, interv) | evaluator to auditor | qwen | required by every reader |
| PARENT_ATLAS | Native rebuild, atlas and certificates: partial parent atlas | ATLAS | B10model.qwen (auditQ, fwd, interv); B10model.relboole (auditQ, fwd, interv); B10model.relprism (auditQ, fwd, interv); B11.qwen (dict, fwd, interv, readD); B11.relboole (dict, fwd, interv, readD); B11.relprism (dict, fwd, interv, readD) | dev to auditor, dev | qwen | required by every reader |
| PARENT_ATLAS.lfm2 | Native rebuild, atlas and certificates: partial parent atlas | B13.lfm2.atlas | B10model.lfm2 (audit_lfm2, fwd, interv); B11.lfm2 (dict, fwd, interv, readD_lfm2) | fmap_lfm2 to auditor, fmap_lfm2 | lfm2 | required by every reader |
| PARENT_ATLAS.lfm3 | Native rebuild, atlas and certificates: partial parent atlas | B13.lfm3.atlas | B10model.lfm3 (audit_lfm3, fwd, interv); B11.lfm3 (dict, fwd, interv, readD_lfm3) | fmap_lfm3 to auditor, fmap_lfm3 | lfm3 | required by every reader |
| PARENT_PATHS | Path replay and trace: parent per-item paths | B10parent | B10model.qwen (auditQ, fwd, interv); B10model.relboole (auditQ, fwd, interv); B10model.relprism (auditQ, fwd, interv) | auditor to auditor | qwen | required by every reader |
| PARENT_PATHS.lfm2 | Path replay and trace: parent per-item paths | B13.lfm2.paths | B10model.lfm2 (audit_lfm2, fwd, interv) | auditor to auditor | lfm2 | required by every reader |
| PARENT_PATHS.lfm3 | Path replay and trace: parent per-item paths | B13.lfm3.paths | B10model.lfm3 (audit_lfm3, fwd, interv) | auditor to auditor | lfm3 | required by every reader |
| PILOT_PAIR | Model weights: legal fixed comparator file | A1.2import.prism, A4.1cov, RTN | A1.4 (fwd, kl, pilotV, readD, teacherQ) | dev to dev | qwen | required by every reader |
| PRED_F | Score artifacts and anchors: sealed predecessor | A4.5score, T2score.cov | F-rungs; QUAL; T8 | evaluator to adjudicator | qwen, formula | required by every reader |
| PRED_R.boole | Score artifacts and anchors: sealed predecessor | A3.anchor.boole, A3.score.boole | R-rungs.boole | evaluator to adjudicator | qwen, boole | required by every reader |
| PRED_R.prism | Score artifacts and anchors: sealed predecessor | A1.3rel.prism, A3.score.prism | R-rungs.prism | evaluator to adjudicator | qwen, prism | required by every reader |
| PROXY_ADMIT | Proxy small-model data: admitted proxy corpus | SCREEN.static | A4.3 (trainP) | steward_priv to dev | shared | required by an optional step only |
| RECIPE_SEL | Experiment registry: selected recipe version | A4.4, A4.6sel, A4.7sel | A4.5train (pack, readTD, teacherQ, trainF); INIT.conf; REQ.a45 | dev to control, dev | qwen, formula | required by every reader |
| REC_CAND.boole | Packed file or checkpoint: recovery candidate | A3.4, A3.4b | A3.sel.boole (fwd, kl, selV, teacherQ) | dev to dev | qwen, boole | required by every reader |
| REC_CAND.prism | Packed file or checkpoint: recovery candidate | A3.1, A3.2, A3.3early, A3.3late | A3.sel.prism (fwd, kl, selV, teacherQ) | dev to dev | qwen, prism | required by every reader |
| REC_CKPT1.boole | Experiment registry: selected stage-1 checkpoint certificate | A3.ckptsel.boole | A3.4b (pack, readTD, teacherQ, train) | dev to dev | qwen, boole | required by every reader |
| REC_CKPT1.prism | Experiment registry: selected stage-1 checkpoint certificate | A3.ckptsel.prism | A3.2 (pack, readTD, teacherQ, train) | dev to dev | qwen, prism | required by every reader |
| REC_CKPT2.prism | Experiment registry: selected stage-2 checkpoint certificate | A3.ckptsel.prism2 | A3.3late (pack, readTD, teacherQ, train); INIT.late | dev to dev | qwen, prism | required by every reader |
| REC_SEL.boole | Experiment registry: selected recovery recipe | A3.sel.boole | A3.confirm.boole (pack, readTD, teacherQ, trainF); INIT.recconf.boole | dev to dev | qwen, boole | required by every reader |
| REC_SEL.prism | Experiment registry: selected recovery recipe | A3.sel.prism | A3.confirm.prism (pack, readTD, teacherQ, trainF); INIT.recconf.prism | dev to dev | qwen, prism | required by every reader |
| RELEASED_FILE.boole | Model weights: released comparator outside the strict format | A1.2import.boole | B11.relboole (dict, fwd, interv, readD); CHILD.relboole.struct (fwd, readD) | dev to dev | qwen | required by every reader |
| RELEASED_FILE.prism | Model weights: released comparator outside the strict format | A1.2import.prism | B11.relprism (dict, fwd, interv, readD); CHILD.relprism.struct (fwd, readD) | dev to dev | qwen, prism | required by every reader |
| REPL_TARGET.T4 | Replication input: award package to the replicator only | T4 | A6.fresh.T4 (pack, readTD, teacherQ, trainF); A6.replay.T4 (pack, readTD, teacherQ, trainF); INIT.repfresh.T4; INIT.repreplay.T4 | adjudicator to replicator | qwen, formula | required by every reader |
| REPL_TARGET.T5a | Replication input: award package to the replicator only | T5a | A6.fresh.T5a (pack, readTD, teacher_lfm2, trainF); A6.replay.T5a (pack, readTD, teacher_lfm2, trainF); INIT.repfresh.T5a; INIT.repreplay.T5a | adjudicator to replicator | lfm2, formula | required by every reader |
| REPL_TARGET.T5b | Replication input: award package to the replicator only | T5b | A6.fresh.T5b (pack, readTD, teacher_lfm3, trainF); A6.replay.T5b (pack, readTD, teacher_lfm3, trainF); INIT.repfresh.T5b; INIT.repreplay.T5b | adjudicator to replicator | lfm3, formula | required by every reader |
| REPL_TARGET.T8 | Replication input: award package to the replicator only | T8 | A6.fresh.T8 (pack, readTD, teacherQ, trainF); A6.replay.T8 (pack, readTD, teacherQ, trainF); INIT.repfresh.T8; INIT.repreplay.T8 | adjudicator to replicator | qwen, formula | required by every reader |
| ROLE_HYP | Map certificates: role hypothesis | B6model, B6native, B8.first, B8.site | B8.roletest (fwd, interv, readD) | dev to dev | qwen | required by every reader |
| ROLE_HYP.lfm2 | Map certificates: role hypothesis | B13.lfm2.disc, B13.lfm2.discmodel | B13.lfm2.roletest (fwd, interv, readD_lfm2) | fmap_lfm2 to fmap_lfm2 | lfm2 | required by every reader |
| ROLE_HYP.lfm3 | Map certificates: role hypothesis | B13.lfm3.disc, B13.lfm3.discmodel | B13.lfm3.roletest (fwd, interv, readD_lfm3) | fmap_lfm3 to fmap_lfm3 | lfm3 | required by every reader |
| ROLE_RESULT | Map certificates: role-test result | B8.roletest | B8.role | dev to dev | qwen | required by every reader |
| ROLE_RESULT.lfm2 | Map certificates: role-test result | B13.lfm2.roletest | B13.lfm2.role | fmap_lfm2 to fmap_lfm2 | lfm2 | required by every reader |
| ROLE_RESULT.lfm3 | Map certificates: role-test result | B13.lfm3.roletest | B13.lfm3.role | fmap_lfm3 to fmap_lfm3 | lfm3 | required by every reader |
| R_SCORE.lfm2 | Score artifacts and anchors: R score record keyed by claim, cohort and lineage | A5.lfm2.score | BROAD_CLAIM.lfm2 | evaluator to adjudicator | lfm2 | required by every reader |
| R_SCORE.lfm3 | Score artifacts and anchors: R score record keyed by claim, cohort and lineage | A5.lfm3.score | BROAD_CLAIM.lfm3 | evaluator to adjudicator | lfm3 | required by every reader |
| R_SCORE.qwen | Score artifacts and anchors: R score record keyed by claim, cohort and lineage | A3.score.boole, A3.score.prism, A4.5score | BROAD_CLAIM.qwen | evaluator to adjudicator | qwen | required by every reader |
| SELECTED_SET | Experiment registry: locked compared set, to the reserve auditor | A4.4 | A4.4audit (auditV, fwd, teacherQ) | dev to reserve_audit | qwen, formula | required by every reader |
| STAGE1.boole | Packed file or checkpoint: recovery stage-1 checkpoint | A3.4 | A3.ckptsel.boole (fwd, kl, selV, teacherQ) | dev to dev | qwen, boole | required by every reader |
| STAGE1.prism | Packed file or checkpoint: recovery stage-1 checkpoint | A3.1 | A3.ckptsel.prism (fwd, kl, selV, teacherQ) | dev to dev | qwen, prism | required by every reader |
| STAGE2.prism | Packed file or checkpoint: recovery stage-2 checkpoint | A3.2 | A3.ckptsel.prism2 (fwd, kl, selV, teacherQ) | dev to dev | qwen, prism | required by every reader |
| STAGE_CERT | Experiment registry: stage certificate | A4.4cut | A4.4armN (pack, readTD, teacherQ, train) | dev to dev | qwen, formula | required by an optional step only |
| START_CAND | Model weights: legal start candidate | A4.1cov, A4.2, A4.startP6, A4.startgen, RTN | A4.4arm0 (pack, readTD, teacherQ, train); A4.4armRaw (pack, readTD, train); A4.startsel (fwd, kl, selV, teacherQ); INIT.race | dev to dev | qwen, formula | required by every reader |
| START_SEL | Experiment registry: selected start certificate | A4.startsel | A4.6 (pack, readTD, teacherQ, train) | dev to dev | qwen, formula | required by every reader |
| TDATA.conf.onpol | Training data port: screened on-policy batches of one training context | ONDESC.conf | A4.5train (pack, readTD, teacherQ, trainF) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.conf.raw | Training data port: admitted raw text of one training context | RAW_ASM | A4.5train (pack, readTD, teacherQ, trainF) | dev to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.conf.teacher | Training data port: admitted teacher targets of one training context | A1.5desc | A4.5train (pack, readTD, teacherQ, trainF) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.early.onpol | Training data port: screened on-policy batches of one training context | ONDESC.early | A3.3early (pack, readTD, teacherQ, train) | steward_priv to dev | qwen, prism | required when the reader's registered objective uses this component |
| TDATA.late.onpol | Training data port: screened on-policy batches of one training context | ONDESC.late | A3.3late (pack, readTD, teacherQ, train) | steward_priv to dev | qwen, prism | required when the reader's registered objective uses this component |
| TDATA.lfm2.onpol | Training data port: screened on-policy batches of one training context | ONDESC.lfm2 | A5.lfm2.conv (pack, readTD, teacher_lfm2, trainF) | steward_priv to dev | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.lfm2.raw | Training data port: admitted raw text of one training context | RAW_ASM.lfm2 | A5.lfm2.conv (pack, readTD, teacher_lfm2, trainF) | dev to dev | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.lfm2.teacher | Training data port: admitted teacher targets of one training context | A5.lfm2.desc | A5.lfm2.conv (pack, readTD, teacher_lfm2, trainF) | steward_priv to dev | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.lfm3.onpol | Training data port: screened on-policy batches of one training context | ONDESC.lfm3 | A5.lfm3.conv (pack, readTD, teacher_lfm3, trainF) | steward_priv to dev | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.lfm3.raw | Training data port: admitted raw text of one training context | RAW_ASM.lfm3 | A5.lfm3.conv (pack, readTD, teacher_lfm3, trainF) | dev to dev | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.lfm3.teacher | Training data port: admitted teacher targets of one training context | A5.lfm3.desc | A5.lfm3.conv (pack, readTD, teacher_lfm3, trainF) | steward_priv to dev | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.race.onpol | Training data port: screened on-policy batches of one training context | ONDESC.race | A4.4arm0 (pack, readTD, teacherQ, train); A4.4armN (pack, readTD, teacherQ, train); A4.6 (pack, readTD, teacherQ, train); A4.6einit (pack, readTD, teacherQ, train); A4.7 (pack, readTD, teacherQ, train) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.race.raw | Training data port: admitted raw text of one training context | RAW_ASM | A4.4arm0 (pack, readTD, teacherQ, train); A4.4armN (pack, readTD, teacherQ, train); A4.4armRaw (pack, readTD, train); A4.6 (pack, readTD, teacherQ, train); A4.6einit (pack, readTD, teacherQ, train); A4.7 (pack, readTD, teacherQ, train) | dev to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.race.teacher | Training data port: admitted teacher targets of one training context | A1.5desc | A4.4arm0 (pack, readTD, teacherQ, train); A4.4armN (pack, readTD, teacherQ, train); A4.6 (pack, readTD, teacherQ, train); A4.6einit (pack, readTD, teacherQ, train); A4.7 (pack, readTD, teacherQ, train) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.recconf.boole.onpol | Training data port: screened on-policy batches of one training context | ONDESC.recconf.boole | A3.confirm.boole (pack, readTD, teacherQ, trainF) | steward_priv to dev | qwen, boole | required when the reader's registered objective uses this component |
| TDATA.recconf.boole.raw | Training data port: admitted raw text of one training context | RAW_ASM | A3.confirm.boole (pack, readTD, teacherQ, trainF) | dev to dev | qwen, boole | required when the reader's registered objective uses this component |
| TDATA.recconf.boole.teacher | Training data port: admitted teacher targets of one training context | A1.5desc | A3.confirm.boole (pack, readTD, teacherQ, trainF) | steward_priv to dev | qwen, boole | required when the reader's registered objective uses this component |
| TDATA.recconf.prism.onpol | Training data port: screened on-policy batches of one training context | ONDESC.recconf.prism | A3.confirm.prism (pack, readTD, teacherQ, trainF) | steward_priv to dev | qwen, prism | required when the reader's registered objective uses this component |
| TDATA.recconf.prism.raw | Training data port: admitted raw text of one training context | RAW_ASM | A3.confirm.prism (pack, readTD, teacherQ, trainF) | dev to dev | qwen, prism | required when the reader's registered objective uses this component |
| TDATA.recconf.prism.teacher | Training data port: admitted teacher targets of one training context | A1.5desc | A3.confirm.prism (pack, readTD, teacherQ, trainF) | steward_priv to dev | qwen, prism | required when the reader's registered objective uses this component |
| TDATA.repfresh.T4.onpol | Training data port: screened on-policy batches of one training context | ONDESC.repfresh.T4 | A6.fresh.T4 (pack, readTD, teacherQ, trainF) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T4.raw | Training data port: admitted raw text of one training context | RAW_ASM | A6.fresh.T4 (pack, readTD, teacherQ, trainF) | dev to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T4.teacher | Training data port: admitted teacher targets of one training context | A1.5desc | A6.fresh.T4 (pack, readTD, teacherQ, trainF) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5a.onpol | Training data port: screened on-policy batches of one training context | ONDESC.repfresh.T5a | A6.fresh.T5a (pack, readTD, teacher_lfm2, trainF) | steward_priv to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5a.raw | Training data port: admitted raw text of one training context | RAW_ASM.lfm2 | A6.fresh.T5a (pack, readTD, teacher_lfm2, trainF) | dev to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5a.teacher | Training data port: admitted teacher targets of one training context | A5.lfm2.desc | A6.fresh.T5a (pack, readTD, teacher_lfm2, trainF) | steward_priv to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5b.onpol | Training data port: screened on-policy batches of one training context | ONDESC.repfresh.T5b | A6.fresh.T5b (pack, readTD, teacher_lfm3, trainF) | steward_priv to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5b.raw | Training data port: admitted raw text of one training context | RAW_ASM.lfm3 | A6.fresh.T5b (pack, readTD, teacher_lfm3, trainF) | dev to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5b.teacher | Training data port: admitted teacher targets of one training context | A5.lfm3.desc | A6.fresh.T5b (pack, readTD, teacher_lfm3, trainF) | steward_priv to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T8.onpol | Training data port: screened on-policy batches of one training context | ONDESC.repfresh.T8 | A6.fresh.T8 (pack, readTD, teacherQ, trainF) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T8.raw | Training data port: admitted raw text of one training context | RAW_ASM | A6.fresh.T8 (pack, readTD, teacherQ, trainF) | dev to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T8.teacher | Training data port: admitted teacher targets of one training context | A1.5desc | A6.fresh.T8 (pack, readTD, teacherQ, trainF) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T4.onpol | Training data port: screened on-policy batches of one training context | ONDESC.repreplay.T4 | A6.replay.T4 (pack, readTD, teacherQ, trainF) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T4.raw | Training data port: admitted raw text of one training context | RAW_ASM | A6.replay.T4 (pack, readTD, teacherQ, trainF) | dev to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T4.teacher | Training data port: admitted teacher targets of one training context | A1.5desc | A6.replay.T4 (pack, readTD, teacherQ, trainF) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5a.onpol | Training data port: screened on-policy batches of one training context | ONDESC.repreplay.T5a | A6.replay.T5a (pack, readTD, teacher_lfm2, trainF) | steward_priv to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5a.raw | Training data port: admitted raw text of one training context | RAW_ASM.lfm2 | A6.replay.T5a (pack, readTD, teacher_lfm2, trainF) | dev to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5a.teacher | Training data port: admitted teacher targets of one training context | A5.lfm2.desc | A6.replay.T5a (pack, readTD, teacher_lfm2, trainF) | steward_priv to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5b.onpol | Training data port: screened on-policy batches of one training context | ONDESC.repreplay.T5b | A6.replay.T5b (pack, readTD, teacher_lfm3, trainF) | steward_priv to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5b.raw | Training data port: admitted raw text of one training context | RAW_ASM.lfm3 | A6.replay.T5b (pack, readTD, teacher_lfm3, trainF) | dev to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5b.teacher | Training data port: admitted teacher targets of one training context | A5.lfm3.desc | A6.replay.T5b (pack, readTD, teacher_lfm3, trainF) | steward_priv to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T8.onpol | Training data port: screened on-policy batches of one training context | ONDESC.repreplay.T8 | A6.replay.T8 (pack, readTD, teacherQ, trainF) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T8.raw | Training data port: admitted raw text of one training context | RAW_ASM | A6.replay.T8 (pack, readTD, teacherQ, trainF) | dev to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T8.teacher | Training data port: admitted teacher targets of one training context | A1.5desc | A6.replay.T8 (pack, readTD, teacherQ, trainF) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.static.raw | Training data port: admitted raw text of one training context | RAW_ASM | A1.7 (readTD, teacherQ, train); A3.1 (pack, readTD, teacherQ, train); A3.2 (pack, readTD, teacherQ, train); A3.4 (pack, readTD, teacherQ, train); A3.4b (pack, readTD, teacherQ, train); A4.1Lr (pack, readTD, teacherQ, train); A4.4pilot (pack, readTD, teacherQ, train); A4.startP6 (pack, readTD, teacherQ, train) | dev to dev | qwen | required when the reader's registered objective uses this component |
| TDATA.static.teacher | Training data port: admitted teacher targets of one training context | A1.5desc | A1.7 (readTD, teacherQ, train); A3.1 (pack, readTD, teacherQ, train); A3.2 (pack, readTD, teacherQ, train); A3.4 (pack, readTD, teacherQ, train); A3.4b (pack, readTD, teacherQ, train); A4.1Lr (pack, readTD, teacherQ, train); A4.4pilot (pack, readTD, teacherQ, train); A4.startP6 (pack, readTD, teacherQ, train) | steward_priv to dev | qwen | required when the reader's registered objective uses this component |
| X2_FILE | Model weights: strict converted or recovered file | A2.4, A3.1, A3.2, A3.3early, A3.3late, A3.4, A3.4b, A3.confirm.boole, A3.confirm.prism, A4.1Lr, A4.1cov, A4.2, A4.4arm0, A4.4armN, A4.4armRaw, A4.4pilot, A4.5train, A4.6, A4.6einit, A4.7, A4.startP6, A4.startgen, RTN | AUDITSCORE.qwen (score); B11.qwen (dict, fwd, interv, readD); CHILD.qwen.struct (fwd, readD) | dev to dev, evaluator | qwen | required by every reader |
| X2_FILE.lfm2 | Model weights: strict converted or recovered file | A5.lfm2.conv, A5.lfm2.floor | AUDITSCORE.lfm2 (score_lfm2); B11.lfm2 (dict, fwd, interv, readD_lfm2); CHILD.lfm2.struct (fwd, readD_lfm2) | dev to evaluator, fmap_lfm2 | lfm2 | required by every reader |
| X2_FILE.lfm3 | Model weights: strict converted or recovered file | A5.lfm3.conv, A5.lfm3.floor | AUDITSCORE.lfm3 (score_lfm3); B11.lfm3 (dict, fwd, interv, readD_lfm3); CHILD.lfm3.struct (fwd, readD_lfm3) | dev to evaluator, fmap_lfm3 | lfm3 | required by every reader |
| X5 | Score artifacts and anchors: sealed per-item archive | A3.anchor.boole, A3.score.boole, A3.score.prism, A4.5score, AUDITSCORE.qwen, T2score.cov, T2score.rtn | B10model.qwen (auditQ, fwd, interv) | evaluator to auditor | qwen | required by every reader |
| X5.lfm2 | Score artifacts and anchors: sealed per-item archive | A5.lfm2.floorscore, A5.lfm2.score, AUDITSCORE.lfm2 | B10model.lfm2 (audit_lfm2, fwd, interv) | evaluator to auditor | lfm2 | required by every reader |
| X5.lfm3 | Score artifacts and anchors: sealed per-item archive | A5.lfm3.floorscore, A5.lfm3.score, AUDITSCORE.lfm3 | B10model.lfm3 (audit_lfm3, fwd, interv) | evaluator to auditor | lfm3 | required by every reader |
| X5.relboole | Score artifacts and anchors: released file's sealed archive | A1.3rel.boole | B10model.relboole (auditQ, fwd, interv) | evaluator to auditor | qwen | required by every reader |
| X5.relprism | Score artifacts and anchors: released file's sealed archive | A1.3rel.prism | B10model.relprism (auditQ, fwd, interv) | evaluator to auditor | qwen, prism | required by every reader |

## 2. Requirements outside the graph's ports, per model-executing task

Every task below also needs: the pinned executable stack of its operations (runtime source and build, numerical libraries, dependency lock, kernel and device configuration; inventory class: runtime, codec and executable build), validated before the task's first invocation; the registered device class and its operating system identity; the principal of its role, verified by the gate; its campaign authorization, resting directly on D1, D2 and the installed gate (GATE_READY); for a training task, its temporary training state (optimizer, sampler and random state, restart artifacts), kept with the run and never published; and its retention class for registered evidence and disposable logs. A task with no model operation needs only its script runtime and role principal.

| Task | Role | Operations | Campaign | Floor | Initializer or base artifact |
|---|---|---|---|---|---|
| A1.1 | dev | fwdFix | RA_ref | none | none |
| A1.2c | dev | fwdFix | RA_ref | none | none |
| A1.3parent | evaluator | score | RA_eval | none | none |
| A1.3rel.boole | evaluator | score | RA_eval | none | none |
| A1.3rel.prism | evaluator | score | RA_eval | none | none |
| A1.3tern | evaluator | score | RA_eval | none | none |
| A1.4 | dev | fwd, kl, pilotV, readD, teacherQ | RA_pilot | none | none |
| A1.5 | dev | readT, teacherQ, train | RA_pilot | none | none |
| A1.5desc | steward_priv | embed | RA_data | none | none |
| A1.5gen | dev | genTeacher, teacherQ | RA_data | none | none |
| A1.7 | dev | readTD, teacherQ, train | RA_pilot | none | none |
| A2.3 | dev | fwd, kl, readD, teacherQ | RA_diag | none | none |
| A2.3.boole | dev | fwd, kl, readD, teacherQ | RA_diag | none | none |
| A2.3pre | dev | fwdFix, teacherQ | RA_ref | none | none |
| A2.3pre.boole | dev | fwdFix, teacherQ | RA_ref | none | none |
| A2.4 | dev | fwd, pack, pilotV, teacherQ | RA_diag | none | none |
| A2.4swap | dev | fwd, interv, readD, teacherQ | RA_diag | B3 | none |
| A3.1 | dev | pack, readTD, teacherQ, train | RA_recovery | none | none |
| A3.2 | dev | pack, readTD, teacherQ, train | RA_recovery | none | REC_CKPT1.prism |
| A3.3early | dev | pack, readTD, teacherQ, train | RA_recovery | none | none |
| A3.3late | dev | pack, readTD, teacherQ, train | RA_recovery | none | REC_CKPT2.prism |
| A3.4 | dev | pack, readTD, teacherQ, train | RA_recovery | none | none |
| A3.4b | dev | pack, readTD, teacherQ, train | RA_recovery | none | REC_CKPT1.boole |
| A3.anchor.boole | evaluator | score | RA_eval | none | none |
| A3.ckptsel.boole | dev | fwd, kl, selV, teacherQ | RA_recovery | none | none |
| A3.ckptsel.prism | dev | fwd, kl, selV, teacherQ | RA_recovery | none | none |
| A3.ckptsel.prism2 | dev | fwd, kl, selV, teacherQ | RA_recovery | none | none |
| A3.confirm.boole | dev | pack, readTD, teacherQ, trainF | RA_recovery | none | REC_SEL.boole |
| A3.confirm.prism | dev | pack, readTD, teacherQ, trainF | RA_recovery | none | REC_SEL.prism |
| A3.score.boole | evaluator | score | RA_eval | none | none |
| A3.score.prism | evaluator | score | RA_eval | none | none |
| A3.sel.boole | dev | fwd, kl, selV, teacherQ | RA_recovery | none | none |
| A3.sel.prism | dev | fwd, kl, selV, teacherQ | RA_recovery | none | none |
| A4.1Lf | dev | fwd, kl, pilotV, readD, teacherQ | RA_diag | none | none |
| A4.1Lr | dev | pack, readTD, teacherQ, train | RA_race | none | none |
| A4.1cov | dev | calT, fwd, pack, teacherQ | RA_diag | none | none |
| A4.2 | dev | calT, fwd, pack, teacherQ | RA_race | none | none |
| A4.3 | dev | trainP | RA_pilot | none | none |
| A4.4 | dev | fwd, kl, selV, teacherQ | RA_race | none | none |
| A4.4arm0 | dev | pack, readTD, teacherQ, train | RA_race | none | START_CAND |
| A4.4armN | dev | pack, readTD, teacherQ, train | RA_race | none | STAGE_CERT |
| A4.4armRaw | dev | pack, readTD, train | RA_race | none | START_CAND |
| A4.4audit | reserve_audit | auditV, fwd, teacherQ | RA_race | none | none |
| A4.4cut | dev | fwd, kl, selV, teacherQ | RA_race | none | none |
| A4.4pilot | dev | pack, readTD, teacherQ, train | RA_race | none | none |
| A4.5score | evaluator | score | RA_eval | none | none |
| A4.5train | dev | pack, readTD, teacherQ, trainF | RA_race | none | RECIPE_SEL |
| A4.6 | dev | pack, readTD, teacherQ, train | RA_race | none | START_SEL |
| A4.6einit | dev | pack, readTD, teacherQ, train | RA_race | none | none |
| A4.6sel | dev | fwd, kl, selV, teacherQ | RA_race | none | none |
| A4.7 | dev | pack, readTD, teacherQ, train | RA_race | none | none |
| A4.7sel | dev | fwd, kl, selVfresh, teacherQ | RA_race | none | none |
| A4.startP6 | dev | pack, readTD, teacherQ, train | RA_race | none | none |
| A4.startgen | dev | calT, fwd, pack, teacherQ | RA_race | none | none |
| A4.startsel | dev | fwd, kl, selV, teacherQ | RA_race | none | START_CAND |
| A5.check350 | dev | fwdFix, trainE | RA_transfer | none | F2 |
| A5.lfm2.conv | dev | pack, readTD, teacher_lfm2, trainF | RA_transfer | none | F2 |
| A5.lfm2.desc | steward_priv | embed | RA_data | none | none |
| A5.lfm2.floor | dev | calT_lfm2, fwd, pack, teacher_lfm2 | RA_transfer | none | F2 |
| A5.lfm2.floorscore | evaluator | score_lfm2 | RA_eval | none | none |
| A5.lfm2.gen | dev | genTeacher_lfm2, teacher_lfm2 | RA_data | none | F2 |
| A5.lfm2.parent | evaluator | scoreParent_lfm2 | RA_eval | none | F2 |
| A5.lfm2.pin | dev | fwdFix | RA_ref | none | none |
| A5.lfm2.score | evaluator | score_lfm2 | RA_eval | none | none |
| A5.lfm3.conv | dev | pack, readTD, teacher_lfm3, trainF | RA_transfer | none | F2 |
| A5.lfm3.desc | steward_priv | embed | RA_data | none | none |
| A5.lfm3.floor | dev | calT_lfm3, fwd, pack, teacher_lfm3 | RA_transfer | none | F2 |
| A5.lfm3.floorscore | evaluator | score_lfm3 | RA_eval | none | none |
| A5.lfm3.gen | dev | genTeacher_lfm3, teacher_lfm3 | RA_data | none | F2 |
| A5.lfm3.parent | evaluator | scoreParent_lfm3 | RA_eval | none | F2 |
| A5.lfm3.pin | dev | fwdFix | RA_ref | none | none |
| A5.lfm3.score | evaluator | score_lfm3 | RA_eval | none | none |
| A6.fresh.T4 | replicator | pack, readTD, teacherQ, trainF | RA_repl | none | REPL_TARGET.T4 |
| A6.fresh.T5a | replicator | pack, readTD, teacher_lfm2, trainF | RA_repl | none | REPL_TARGET.T5a |
| A6.fresh.T5b | replicator | pack, readTD, teacher_lfm3, trainF | RA_repl | none | REPL_TARGET.T5b |
| A6.fresh.T8 | replicator | pack, readTD, teacherQ, trainF | RA_repl | none | REPL_TARGET.T8 |
| A6.freshscore.T4 | evaluator | score | RA_eval | none | none |
| A6.freshscore.T5a | evaluator | score_lfm2 | RA_eval | none | none |
| A6.freshscore.T5b | evaluator | score_lfm3 | RA_eval | none | none |
| A6.freshscore.T8 | evaluator | score | RA_eval | none | none |
| A6.replay.T4 | replicator | pack, readTD, teacherQ, trainF | RA_repl | none | REPL_TARGET.T4 |
| A6.replay.T5a | replicator | pack, readTD, teacher_lfm2, trainF | RA_repl | none | REPL_TARGET.T5a |
| A6.replay.T5b | replicator | pack, readTD, teacher_lfm3, trainF | RA_repl | none | REPL_TARGET.T5b |
| A6.replay.T8 | replicator | pack, readTD, teacherQ, trainF | RA_repl | none | REPL_TARGET.T8 |
| A6.replayscore.T4 | evaluator | score | RA_eval | none | none |
| A6.replayscore.T5a | evaluator | score_lfm2 | RA_eval | none | none |
| A6.replayscore.T5b | evaluator | score_lfm3 | RA_eval | none | none |
| A6.replayscore.T8 | evaluator | score | RA_eval | none | none |
| AUDITSCORE.lfm2 | evaluator | score_lfm2 | RA_eval | none | none |
| AUDITSCORE.lfm3 | evaluator | score_lfm3 | RA_eval | none | none |
| AUDITSCORE.qwen | evaluator | score | RA_eval | none | none |
| B10model.lfm2 | auditor | audit_lfm2, fwd, interv | RA_map | CHILD.lfm2.struct | none |
| B10model.lfm3 | auditor | audit_lfm3, fwd, interv | RA_map | CHILD.lfm3.struct | none |
| B10model.qwen | auditor | auditQ, fwd, interv | RA_map | CHILD.qwen.struct | none |
| B10model.relboole | auditor | auditQ, fwd, interv | RA_map | CHILD.relboole.struct | none |
| B10model.relprism | auditor | auditQ, fwd, interv | RA_map | CHILD.relprism.struct | none |
| B10parent | auditor | auditQ, fwd, interv | RA_map | B3 | none |
| B11.lfm2 | fmap_lfm2 | dict, fwd, interv, readD_lfm2 | RA_map | CHILD.lfm2.struct | none |
| B11.lfm3 | fmap_lfm3 | dict, fwd, interv, readD_lfm3 | RA_map | CHILD.lfm3.struct | none |
| B11.qwen | dev | dict, fwd, interv, readD | RA_map | CHILD.qwen.struct | none |
| B11.relboole | dev | dict, fwd, interv, readD | RA_map | CHILD.relboole.struct | none |
| B11.relprism | dev | dict, fwd, interv, readD | RA_map | CHILD.relprism.struct | none |
| B12 | dev | fwd, readD | RA_map | none | none |
| B13.lfm2.disc | fmap_lfm2 | dict, fwd, interv, readD_lfm2 | RA_map | B13.lfm2.struct | none |
| B13.lfm2.discmodel | fmap_lfm2 | fwd, labelModel, readD_lfm2 | RA_map | B13.lfm2.struct | none |
| B13.lfm2.gen | evaluator | audit_gen_lfm2 | RA_eval | none | none |
| B13.lfm2.joint | fmap_lfm2 | fwd, interv, readD_lfm2 | RA_map | B13.lfm2.struct | none |
| B13.lfm2.paths | auditor | audit_lfm2, fwd, interv | RA_map | B13.lfm2.struct | none |
| B13.lfm2.roletest | fmap_lfm2 | fwd, interv, readD_lfm2 | RA_map | B13.lfm2.struct | none |
| B13.lfm2.sites | fmap_lfm2 | fwd, interv, readD_lfm2 | RA_map | B13.lfm2.struct | none |
| B13.lfm2.struct | fmap_lfm2 | fwd, readD_lfm2 | RA_map | none | none |
| B13.lfm3.disc | fmap_lfm3 | dict, fwd, interv, readD_lfm3 | RA_map | B13.lfm3.struct | none |
| B13.lfm3.discmodel | fmap_lfm3 | fwd, labelModel, readD_lfm3 | RA_map | B13.lfm3.struct | none |
| B13.lfm3.gen | evaluator | audit_gen_lfm3 | RA_eval | none | none |
| B13.lfm3.joint | fmap_lfm3 | fwd, interv, readD_lfm3 | RA_map | B13.lfm3.struct | none |
| B13.lfm3.paths | auditor | audit_lfm3, fwd, interv | RA_map | B13.lfm3.struct | none |
| B13.lfm3.roletest | fmap_lfm3 | fwd, interv, readD_lfm3 | RA_map | B13.lfm3.struct | none |
| B13.lfm3.sites | fmap_lfm3 | fwd, interv, readD_lfm3 | RA_map | B13.lfm3.struct | none |
| B13.lfm3.struct | fmap_lfm3 | fwd, readD_lfm3 | RA_map | none | none |
| B2.screen | steward_priv | embed | RA_data | none | none |
| B3 | dev | fwd, readD, teacherQ | RA_ref | none | none |
| B3.parity | dev | fwdFix | RA_ref | none | none |
| B4.basis | dev | dict, fwd, readD | RA_map | B3 | none |
| B4d | dev | fwd, readD, teacherQ | RA_map | none | none |
| B4d.boole | dev | fwd, readD, teacherQ | RA_map | none | none |
| B4p | dev | fwd, readD, teacherQ | RA_map | none | none |
| B5native | dev | fwd, readD, teacherQ | RA_map | none | none |
| B5overlay | dev | dict, fwd, readD | RA_map | B3 | none |
| B6model | dev | fwd, labelModel, readD | RA_map | B3 | none |
| B6native | dev | fwd, readD | RA_map | B3 | none |
| B7cov | dev | fwd, readD | RA_map | none | none |
| B7sem | dev | fwd, readD | RA_map | none | none |
| B8.confirm | dev | fwd, interv, readD | RA_map | B3 | none |
| B8.first | dev | dict, fwd, interv, readD | RA_map | B3 | none |
| B8.roletest | dev | fwd, interv, readD | RA_map | B3 | none |
| B8.site | dev | dict, fwd, interv, readD | RA_map | B3 | none |
| B9 | dev | fwd, interv, readD | RA_map | B3 | none |
| CHILD.lfm2.disc | fmap_lfm2 | dict, fwd, interv, readD_lfm2 | RA_map | CHILD.lfm2.struct | none |
| CHILD.lfm2.discmodel | fmap_lfm2 | fwd, labelModel, readD_lfm2 | RA_map | CHILD.lfm2.struct | none |
| CHILD.lfm2.joint | fmap_lfm2 | fwd, interv, readD_lfm2 | RA_map | CHILD.lfm2.struct | none |
| CHILD.lfm2.roletest | fmap_lfm2 | fwd, interv, readD_lfm2 | RA_map | CHILD.lfm2.struct | none |
| CHILD.lfm2.sites | fmap_lfm2 | fwd, interv, readD_lfm2 | RA_map | CHILD.lfm2.struct | none |
| CHILD.lfm2.struct | fmap_lfm2 | fwd, readD_lfm2 | RA_map | none | none |
| CHILD.lfm3.disc | fmap_lfm3 | dict, fwd, interv, readD_lfm3 | RA_map | CHILD.lfm3.struct | none |
| CHILD.lfm3.discmodel | fmap_lfm3 | fwd, labelModel, readD_lfm3 | RA_map | CHILD.lfm3.struct | none |
| CHILD.lfm3.joint | fmap_lfm3 | fwd, interv, readD_lfm3 | RA_map | CHILD.lfm3.struct | none |
| CHILD.lfm3.roletest | fmap_lfm3 | fwd, interv, readD_lfm3 | RA_map | CHILD.lfm3.struct | none |
| CHILD.lfm3.sites | fmap_lfm3 | fwd, interv, readD_lfm3 | RA_map | CHILD.lfm3.struct | none |
| CHILD.lfm3.struct | fmap_lfm3 | fwd, readD_lfm3 | RA_map | none | none |
| CHILD.qwen.disc | dev | dict, fwd, interv, readD | RA_map | CHILD.qwen.struct | none |
| CHILD.qwen.discmodel | dev | fwd, labelModel, readD | RA_map | CHILD.qwen.struct | none |
| CHILD.qwen.joint | dev | fwd, interv, readD | RA_map | CHILD.qwen.struct | none |
| CHILD.qwen.roletest | dev | fwd, interv, readD | RA_map | CHILD.qwen.struct | none |
| CHILD.qwen.sites | dev | fwd, interv, readD | RA_map | CHILD.qwen.struct | none |
| CHILD.qwen.struct | dev | fwd, readD | RA_map | none | none |
| CHILD.relboole.disc | dev | dict, fwd, interv, readD | RA_map | CHILD.relboole.struct | none |
| CHILD.relboole.discmodel | dev | fwd, labelModel, readD | RA_map | CHILD.relboole.struct | none |
| CHILD.relboole.joint | dev | fwd, interv, readD | RA_map | CHILD.relboole.struct | none |
| CHILD.relboole.roletest | dev | fwd, interv, readD | RA_map | CHILD.relboole.struct | none |
| CHILD.relboole.sites | dev | fwd, interv, readD | RA_map | CHILD.relboole.struct | none |
| CHILD.relboole.struct | dev | fwd, readD | RA_map | none | none |
| CHILD.relprism.disc | dev | dict, fwd, interv, readD | RA_map | CHILD.relprism.struct | none |
| CHILD.relprism.discmodel | dev | fwd, labelModel, readD | RA_map | CHILD.relprism.struct | none |
| CHILD.relprism.joint | dev | fwd, interv, readD | RA_map | CHILD.relprism.struct | none |
| CHILD.relprism.roletest | dev | fwd, interv, readD | RA_map | CHILD.relprism.struct | none |
| CHILD.relprism.sites | dev | fwd, interv, readD | RA_map | CHILD.relprism.struct | none |
| CHILD.relprism.struct | dev | fwd, readD | RA_map | none | none |
| H_CONFIRM.lfm2 | H | scoreH_lfm2 | RA_eval | none | none |
| H_CONFIRM.lfm3 | H | scoreH_lfm3 | RA_eval | none | none |
| H_CONFIRM.qwen | H | scoreH_qwen | RA_eval | none | none |
| H_SCREEN.lfm2 | steward_priv | embed | RA_data | none | none |
| H_SCREEN.lfm3 | steward_priv | embed | RA_data | none | none |
| H_SCREEN.qwen | steward_priv | embed | RA_data | none | none |
| ONDESC.conf | steward_priv | embed | RA_data | none | none |
| ONDESC.early | steward_priv | embed | RA_data | none | none |
| ONDESC.late | steward_priv | embed | RA_data | none | none |
| ONDESC.lfm2 | steward_priv | embed | RA_data | none | none |
| ONDESC.lfm3 | steward_priv | embed | RA_data | none | none |
| ONDESC.race | steward_priv | embed | RA_data | none | none |
| ONDESC.recconf.boole | steward_priv | embed | RA_data | none | none |
| ONDESC.recconf.prism | steward_priv | embed | RA_data | none | none |
| ONDESC.repfresh.T4 | steward_priv | embed | RA_data | none | none |
| ONDESC.repfresh.T5a | steward_priv | embed | RA_data | none | none |
| ONDESC.repfresh.T5b | steward_priv | embed | RA_data | none | none |
| ONDESC.repfresh.T8 | steward_priv | embed | RA_data | none | none |
| ONDESC.repreplay.T4 | steward_priv | embed | RA_data | none | none |
| ONDESC.repreplay.T5a | steward_priv | embed | RA_data | none | none |
| ONDESC.repreplay.T5b | steward_priv | embed | RA_data | none | none |
| ONDESC.repreplay.T8 | steward_priv | embed | RA_data | none | none |
| ONGEN.conf | dev | genStudent | RA_race | none | none |
| ONGEN.early | dev | genStudent | RA_recovery | none | none |
| ONGEN.late | dev | genStudent | RA_recovery | none | none |
| ONGEN.lfm2 | dev | genStudent | RA_transfer | none | none |
| ONGEN.lfm3 | dev | genStudent | RA_transfer | none | none |
| ONGEN.race | dev | genStudent | RA_race | none | none |
| ONGEN.recconf.boole | dev | genStudent | RA_recovery | none | none |
| ONGEN.recconf.prism | dev | genStudent | RA_recovery | none | none |
| ONGEN.repfresh.T4 | replicator | genStudent | RA_repl | none | none |
| ONGEN.repfresh.T5a | replicator | genStudent | RA_repl | none | none |
| ONGEN.repfresh.T5b | replicator | genStudent | RA_repl | none | none |
| ONGEN.repfresh.T8 | replicator | genStudent | RA_repl | none | none |
| ONGEN.repreplay.T4 | replicator | genStudent | RA_repl | none | none |
| ONGEN.repreplay.T5a | replicator | genStudent | RA_repl | none | none |
| ONGEN.repreplay.T5b | replicator | genStudent | RA_repl | none | none |
| ONGEN.repreplay.T8 | replicator | genStudent | RA_repl | none | none |
| SCREEN | steward_priv | embed | RA_data | none | none |
| T2score.cov | evaluator | score | RA_eval | none | none |
| T2score.rtn | evaluator | score | RA_eval | none | none |
| T6_CMP | evaluator | score | RA_eval | none | none |
| T6_CMP.lfm2 | evaluator | score_lfm2 | RA_eval | none | F2 |
| T6_CMP.lfm3 | evaluator | score_lfm3 | RA_eval | none | F2 |
