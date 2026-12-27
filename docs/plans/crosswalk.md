# Asset and port crosswalk

One row per typed interface of the execution graph, with its asset class (`inventory.md`, section 1A), its permitted producers, its exact readers with their operations and whether each needs it always or only under its registered objective or calibrated start, the roles on each side, its scope, and whether it is required. Section 2 gives each model-executing task's requirements outside the graph's ports. The file is the canonical rendering of the reviewed catalogue (`catalogue.py`): `workflow.py` checks the catalogue against the graph exactly and both ways, and this file against the rendering byte for byte. A missing, extra or wrongly classified row is a planning defect.

Admission and identity, for every row: an instance enters a reader only under its own admission or certificate for that exact purpose and scope, with its immutable content identity, producer instance, family and lineage checked by the production gate (`shared-rules.md`, section 2E, item 7). Invalidation, for every row: a revoked admission, a changed producer artifact or lock, or a changed item universe invalidates every unexecuted reader of that instance and needs explicit adjudication of evidence already produced (`inventory.md`, section 1A, independent states).

## 1. Typed interfaces

| Port | Class: subtype | Made by | Readers (operations; need) | Roles: makers to readers | Scope | Required |
|---|---|---|---|---|---|---|
| ADMIT_D | D splits: admitted D panel, per family | B2.screen, SCREEN, SCREEN.static | A1.4 (fwd, kl, pilotV, readD, teacherQ; always); A2.3 (fwd, interv, kl, readD, teacherQ; always); A2.3.boole (fwd, interv, kl, readD, teacherQ; always); A2.4swap (fwd, interv, readD, teacherQ; always); A4.1Lf.cov (fwd, interv, kl, pilotV, readD, teacherQ; always); A4.1Lf.rtn (fwd, interv, kl, pilotV, readD, teacherQ; always); A4.2 (calT, fwd, kl, pack, readD, teacherQ; always); A4.6signscreen (fwd, kl, readD, teacherQ; always); A4.Qscreen (fwd, kl, readD, teacherQ; always); B11.qwen (dict, fwd, interv, readD; always); B11.relboole (dict, fwd, interv, readD; always); B11.relprism (dict, fwd, interv, readD; always); B12 (fwd, readD; always); B2 (always); B3 (fwd, readD, teacherQ; always); B4.basis (dict, fwd, readD; always); B4d (fwd, readD, teacherQ; always); B4d.boole (fwd, readD, teacherQ; always); B4p (dict, fwd, readD, teacherQ; always); B5native (fwd, readD, teacherQ; always); B5overlay (dict, fwd, readD; always); B6model (fwd, labelModel, readD; always); B6native (fwd, readD; always); B7cov (fwd, readD; always); B7sem (fwd, readD; always); B7validate (fwd, interv, readD; always); B8.confirm (fwd, interv, readD; always); B8.first (fwd, interv, readD; always); B8.roletest (fwd, interv, readD; always); B8.site (fwd, interv, readD; always); B9 (fwd, interv, readD; always); CHILD.qwen.disc (fwd, interv, readD; always); CHILD.qwen.discmodel (fwd, labelModel, readD; always); CHILD.qwen.joint (fwd, interv, readD; always); CHILD.qwen.roletest (fwd, interv, readD; always); CHILD.qwen.sites (fwd, interv, readD; always); CHILD.qwen.struct (fwd, readD; always); CHILD.qwen.wirecheck (fwd, interv, readD; always); CHILD.relboole.disc (fwd, interv, readD; always); CHILD.relboole.discmodel (fwd, labelModel, readD; always); CHILD.relboole.joint (fwd, interv, readD; always); CHILD.relboole.roletest (fwd, interv, readD; always); CHILD.relboole.sites (fwd, interv, readD; always); CHILD.relboole.struct (fwd, readD; always); CHILD.relboole.wirecheck (fwd, interv, readD; always); CHILD.relprism.disc (fwd, interv, readD; always); CHILD.relprism.discmodel (fwd, labelModel, readD; always); CHILD.relprism.joint (fwd, interv, readD; always); CHILD.relprism.roletest (fwd, interv, readD; always); CHILD.relprism.sites (fwd, interv, readD; always); CHILD.relprism.struct (fwd, readD; always); CHILD.relprism.wirecheck (fwd, interv, readD; always) | steward_priv to dev | qwen | required by every reader |
| ADMIT_D.lfm2 | D splits: admitted D panel, per family | SCREEN, SCREEN.static | B11.lfm2 (dict, fwd, interv, readD_lfm2; always); B13.lfm2.disc (fwd, interv, readD_lfm2; always); B13.lfm2.discmodel (fwd, labelModel, readD_lfm2; always); B13.lfm2.joint (fwd, interv, readD_lfm2; always); B13.lfm2.roletest (fwd, interv, readD_lfm2; always); B13.lfm2.sites (fwd, interv, readD_lfm2; always); B13.lfm2.struct (fwd, readD_lfm2; always); B13.lfm2.wirecheck (fwd, interv, readD_lfm2; always); CHILD.lfm2.disc (fwd, interv, readD_lfm2; always); CHILD.lfm2.discmodel (fwd, labelModel, readD_lfm2; always); CHILD.lfm2.joint (fwd, interv, readD_lfm2; always); CHILD.lfm2.roletest (fwd, interv, readD_lfm2; always); CHILD.lfm2.sites (fwd, interv, readD_lfm2; always); CHILD.lfm2.struct (fwd, readD_lfm2; always); CHILD.lfm2.wirecheck (fwd, interv, readD_lfm2; always) | steward_priv to fmap_lfm2 | lfm2 | required by every reader |
| ADMIT_D.lfm3 | D splits: admitted D panel, per family | SCREEN, SCREEN.static | B11.lfm3 (dict, fwd, interv, readD_lfm3; always); B13.lfm3.disc (fwd, interv, readD_lfm3; always); B13.lfm3.discmodel (fwd, labelModel, readD_lfm3; always); B13.lfm3.joint (fwd, interv, readD_lfm3; always); B13.lfm3.roletest (fwd, interv, readD_lfm3; always); B13.lfm3.sites (fwd, interv, readD_lfm3; always); B13.lfm3.struct (fwd, readD_lfm3; always); B13.lfm3.wirecheck (fwd, interv, readD_lfm3; always); CHILD.lfm3.disc (fwd, interv, readD_lfm3; always); CHILD.lfm3.discmodel (fwd, labelModel, readD_lfm3; always); CHILD.lfm3.joint (fwd, interv, readD_lfm3; always); CHILD.lfm3.roletest (fwd, interv, readD_lfm3; always); CHILD.lfm3.sites (fwd, interv, readD_lfm3; always); CHILD.lfm3.struct (fwd, readD_lfm3; always); CHILD.lfm3.wirecheck (fwd, interv, readD_lfm3; always) | steward_priv to fmap_lfm3 | lfm3 | required by every reader |
| ADMIT_ENG | Calibration T: LFM2-350M engineering set | SCREEN.static | A5.check350 (fwdFix, trainE; always) | steward_priv to dev | lfm2 | required by every reader |
| ADMIT_PROMPTS | Prompt pool and admitted prompt batches: admitted prompts, per family | SCREEN, SCREEN.static | A1.5gen (genTeacher, teacherQ; always); ONGEN.a47 (genStudent; always); ONGEN.conf (genStudent; always); ONGEN.early (genStudent; always); ONGEN.late (genStudent; always); ONGEN.race (genStudent; always); ONGEN.recconf.prism (genStudent; always); ONGEN.repfresh.T4 (genStudent; always); ONGEN.repfresh.T8 (genStudent; always); ONGEN.repreplay.T4 (genStudent; always); ONGEN.repreplay.T8 (genStudent; always) | steward_priv to dev, replicator | qwen | required by every reader |
| ADMIT_PROMPTS.lfm2 | Prompt pool and admitted prompt batches: admitted prompts, per family | SCREEN, SCREEN.static | A5.lfm2.gen (genTeacher_lfm2, teacher_lfm2; always); ONGEN.lfm2 (genStudent; always); ONGEN.repfresh.T5a (genStudent; always); ONGEN.repreplay.T5a (genStudent; always) | steward_priv to dev, replicator | lfm2 | required by every reader |
| ADMIT_PROMPTS.lfm3 | Prompt pool and admitted prompt batches: admitted prompts, per family | SCREEN, SCREEN.static | A5.lfm3.gen (genTeacher_lfm3, teacher_lfm3; always); ONGEN.lfm3 (genStudent; always); ONGEN.repfresh.T5b (genStudent; always); ONGEN.repreplay.T5b (genStudent; always) | steward_priv to dev, replicator | lfm3 | required by every reader |
| ADMIT_TGEN | Teacher response cache: admitted generated batch and cache | A1.5desc | A1.5 (readT, teacherQ, train; always) | steward_priv to dev | qwen | required by every reader |
| ADMIT_TRAW | Source corpus and admitted raw text: admitted raw text, per family | SCREEN, SCREEN.static | RAW_ASM (always) | steward_priv to dev | qwen | required by every reader |
| ADMIT_TRAW.lfm2 | Source corpus and admitted raw text: admitted raw text, per family | SCREEN, SCREEN.static | RAW_ASM.lfm2 (always) | steward_priv to dev | lfm2 | required by every reader |
| ADMIT_TRAW.lfm3 | Source corpus and admitted raw text: admitted raw text, per family | SCREEN, SCREEN.static | RAW_ASM.lfm3 (always) | steward_priv to dev | lfm3 | required by every reader |
| ADMIT_VAUDIT.1 | Calibration T: reserve audit panel | V_ALLOC.1 | A4.4audit (auditV, fwd; always) | steward_priv to reserve_audit | qwen | required by every reader |
| ADMIT_VPILOT | Calibration T: reserve pilot V_pilot | SCREEN, SCREEN.static | A1.4 (fwd, kl, pilotV, readD, teacherQ; always); A2.4 (fwd, pack, pilotV, teacherQ; always); A4.1Lf.cov (fwd, interv, kl, pilotV, readD, teacherQ; always); A4.1Lf.rtn (fwd, interv, kl, pilotV, readD, teacherQ; always) | steward_priv to dev | qwen | required by every reader |
| ADMIT_VSELECT.1 | Calibration T: selection panel | V_ALLOC.1 | A3.ckptsel.boole (fwd, kl, selV, teacherQ; always); A3.ckptsel.prism (fwd, kl, selV, teacherQ; always); A3.ckptsel.prism2 (fwd, kl, selV, teacherQ; always); A3.sel.boole (fwd, kl, selV, teacherQ; always); A3.sel.prism (fwd, kl, selV, teacherQ; always); A4.4 (fwd, kl, selV, teacherQ; always); A4.4cut (fwd, kl, selV, teacherQ; always); A4.4rawsel (fwd, kl, selV, teacherQ; always); A4.6sel (fwd, kl, selV, teacherQ; always); A4.startsel (fwd, kl, selV, teacherQ; always); V_READY (always) | steward_priv to dev | qwen | required by every reader |
| ADMIT_VSELECT.2 | Calibration T: selection panel | V_ALLOC.2 | A4.7sel (fwd, kl, selVfresh, teacherQ; always); F1s.v2 (always) | steward_priv to dev | qwen | required by every reader |
| ANCHOR_F | Score artifacts: registered anchor | T2score.cov | F-rungs (always); QUAL (always); T8 (always) | evaluator to adjudicator | qwen, formula | required by every reader |
| ANCHOR_R.boole | Score artifacts: registered anchor | A3.anchor.boole | R-rungs.boole (always) | evaluator to adjudicator | qwen, boole | required by every reader |
| ANCHOR_R.prism | Score artifacts: registered anchor | A1.3rel.prism | R-rungs.prism (always) | evaluator to adjudicator | qwen, prism | required by every reader |
| ARM_CKPT | Packed file or checkpoint: arm checkpoint | A4.4arm0, A4.4armN, A4.4armRaw | A4.4 (fwd, kl, selV, teacherQ; always); A4.4cut (fwd, kl, selV, teacherQ; always); A4.Qscreen (fwd, kl, readD, teacherQ; always); INIT.race.armN (always) | dev to dev | qwen, formula | required by every reader |
| BASIS | Dictionary, feature or transcoder asset: per-site basis certificate | B4.basis | B4d (fwd, readD, teacherQ; always); B4d.boole (fwd, readD, teacherQ; always); B4p (dict, fwd, readD, teacherQ; always); B5overlay (dict, fwd, readD; always) | dev to dev | qwen | required by every reader |
| CALIB_T | Calibration T: admitted calibration text, per family | SCREEN, SCREEN.static | A4.1cov (calT, fwd, pack, teacherQ; always); A4.2 (calT, fwd, kl, pack, readD, teacherQ; always); A4.startP2 (calT, fwd, pack, teacherQ; always); A4.startgen (calT, fwd, pack, teacherQ; always) | steward_priv to dev | qwen | required by every reader |
| CALIB_T.lfm2 | Calibration T: admitted calibration text, per family | SCREEN, SCREEN.static | A5.lfm2.conv (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its frozen start P0cov/P1/P2/P5); A5.lfm2.floor (calT_lfm2, fwd, pack, teacher_lfm2; always); A6.fresh.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its frozen start P0cov/P1/P2/P5); A6.replay.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its frozen start P0cov/P1/P2/P5) | steward_priv to dev, replicator | lfm2 | mixed: as each reader states |
| CALIB_T.lfm3 | Calibration T: admitted calibration text, per family | SCREEN, SCREEN.static | A5.lfm3.conv (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its frozen start P0cov/P1/P2/P5); A5.lfm3.floor (calT_lfm3, fwd, pack, teacher_lfm3; always); A6.fresh.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its frozen start P0cov/P1/P2/P5); A6.replay.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its frozen start P0cov/P1/P2/P5) | steward_priv to dev, replicator | lfm3 | mixed: as each reader states |
| CHILD_ROLE_HYP.lfm2 | Native rebuild: child role hypothesis | CHILD.lfm2.disc, CHILD.lfm2.discmodel | CHILD.lfm2.roletest (fwd, interv, readD_lfm2; always) | fmap_lfm2 to fmap_lfm2 | lfm2 | required by every reader |
| CHILD_ROLE_HYP.lfm3 | Native rebuild: child role hypothesis | CHILD.lfm3.disc, CHILD.lfm3.discmodel | CHILD.lfm3.roletest (fwd, interv, readD_lfm3; always) | fmap_lfm3 to fmap_lfm3 | lfm3 | required by every reader |
| CHILD_ROLE_HYP.qwen | Native rebuild: child role hypothesis | CHILD.qwen.disc, CHILD.qwen.discmodel | CHILD.qwen.roletest (fwd, interv, readD; always) | dev to dev | qwen | required by every reader |
| CHILD_ROLE_HYP.relboole | Native rebuild: child role hypothesis | CHILD.relboole.disc, CHILD.relboole.discmodel | CHILD.relboole.roletest (fwd, interv, readD; always) | dev to dev | qwen, boole | required by every reader |
| CHILD_ROLE_HYP.relprism | Native rebuild: child role hypothesis | CHILD.relprism.disc, CHILD.relprism.discmodel | CHILD.relprism.roletest (fwd, interv, readD; always) | dev to dev | qwen, prism | required by every reader |
| CHILD_ROLE_RESULT.lfm2 | Native rebuild: child role-test result | CHILD.lfm2.roletest | CHILD.lfm2.role (always) | fmap_lfm2 to fmap_lfm2 | lfm2 | required by every reader |
| CHILD_ROLE_RESULT.lfm3 | Native rebuild: child role-test result | CHILD.lfm3.roletest | CHILD.lfm3.role (always) | fmap_lfm3 to fmap_lfm3 | lfm3 | required by every reader |
| CHILD_ROLE_RESULT.qwen | Native rebuild: child role-test result | CHILD.qwen.roletest | CHILD.qwen.role (always) | dev to dev | qwen | required by every reader |
| CHILD_ROLE_RESULT.relboole | Native rebuild: child role-test result | CHILD.relboole.roletest | CHILD.relboole.role (always) | dev to dev | qwen, boole | required by every reader |
| CHILD_ROLE_RESULT.relprism | Native rebuild: child role-test result | CHILD.relprism.roletest | CHILD.relprism.role (always) | dev to dev | qwen, prism | required by every reader |
| CKPT.a47 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A4.7, INIT.a47 | ONGEN.a47 (genStudent; always) | dev to dev | qwen, formula | required by every reader |
| CKPT.conf | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A4.5train, INIT.conf | ONGEN.conf (genStudent; always) | dev to dev | qwen, formula | required by every reader |
| CKPT.early | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A3.3early, INIT.early | ONGEN.early (genStudent; always) | dev to dev | qwen, prism | required by every reader |
| CKPT.late | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A3.3late, INIT.late | ONGEN.late (genStudent; always) | dev to dev | qwen, prism | required by every reader |
| CKPT.lfm2 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A5.lfm2.conv, INIT.lfm2 | ONGEN.lfm2 (genStudent; always) | dev to dev | lfm2, formula | required by every reader |
| CKPT.lfm3 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A5.lfm3.conv, INIT.lfm3 | ONGEN.lfm3 (genStudent; always) | dev to dev | lfm3, formula | required by every reader |
| CKPT.race | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A4.4arm0, A4.4armN, A4.4armRaw, A4.6, A4.6einit, INIT.race.a46, INIT.race.arm0, INIT.race.armN, INIT.race.armRaw, INIT.race.einit | ONGEN.race (genStudent; always) | dev to dev | qwen, formula | required by every reader |
| CKPT.recconf.prism | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A3.confirm.prism, INIT.recconf.prism | ONGEN.recconf.prism (genStudent; always) | dev to dev | qwen, prism | required by every reader |
| CKPT.repfresh.T4 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A6.fresh.T4, INIT.repfresh.T4 | ONGEN.repfresh.T4 (genStudent; always) | replicator to replicator | qwen, formula | required by every reader |
| CKPT.repfresh.T5a | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A6.fresh.T5a, INIT.repfresh.T5a | ONGEN.repfresh.T5a (genStudent; always) | replicator to replicator | lfm2, formula | required by every reader |
| CKPT.repfresh.T5b | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A6.fresh.T5b, INIT.repfresh.T5b | ONGEN.repfresh.T5b (genStudent; always) | replicator to replicator | lfm3, formula | required by every reader |
| CKPT.repfresh.T8 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A6.fresh.T8, INIT.repfresh.T8 | ONGEN.repfresh.T8 (genStudent; always) | replicator to replicator | qwen, formula | required by every reader |
| CKPT.repreplay.T4 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A6.replay.T4, INIT.repreplay.T4 | ONGEN.repreplay.T4 (genStudent; always) | replicator to replicator | qwen, formula | required by every reader |
| CKPT.repreplay.T5a | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A6.replay.T5a, INIT.repreplay.T5a | ONGEN.repreplay.T5a (genStudent; always) | replicator to replicator | lfm2, formula | required by every reader |
| CKPT.repreplay.T5b | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A6.replay.T5b, INIT.repreplay.T5b | ONGEN.repreplay.T5b (genStudent; always) | replicator to replicator | lfm3, formula | required by every reader |
| CKPT.repreplay.T8 | Packed file or checkpoint: a context's student checkpoint, by version (version 0 is a verified initializer) | A6.replay.T8, INIT.repreplay.T8 | ONGEN.repreplay.T8 (genStudent; always) | replicator to replicator | qwen, formula | required by every reader |
| CLAIM_CAND.lfm2 | Experiment and recipe registry: frozen confirmation cohort | A5.lfm2.conv | H_CONFIRM.lfm2 (scoreH_lfm2; always) | dev to H | lfm2 | required by every reader |
| CLAIM_CAND.lfm3 | Experiment and recipe registry: frozen confirmation cohort | A5.lfm3.conv | H_CONFIRM.lfm3 (scoreH_lfm3; always) | dev to H | lfm3 | required by every reader |
| CLAIM_CAND.qwen | Experiment and recipe registry: frozen confirmation cohort | A3.confirm.boole, A3.confirm.prism, A4.5train | H_CONFIRM.qwen (scoreH_qwen; always) | dev to H | qwen | required by every reader |
| FIRST_QUAL | Score artifacts: first-qualified record, adjudicator-private | QUAL | F2 (always) | adjudicator to declass | qwen, formula | required by every reader |
| FIXTURE | Calibration T: admitted synthetic and public fixtures | SCREEN.static, SYNTH_FIX | A1.1 (fwdFix; always); A1.2c (fwdFix; always); A2.3pre (fwdFix, teacherQ; always); A2.3pre.boole (fwdFix, teacherQ; always); A2.3pre.tern (fwdFix; always); A4.startgen.weight (fwdFix, pack; always); A5.check350 (fwdFix, trainE; always); A5.lfm2.pin (fwdFix; always); A5.lfm3.pin (fwdFix; always); B3.parity (fwdFix; always); ENG_PIN (fwdFix; always); PROXY_PIN (fwdFix; always); T6_PREFLIGHT.lfm2 (fwdFix; always); T6_PREFLIGHT.lfm3 (fwdFix; always); T6_PREFLIGHT.qwen (fwdFix; always) | dev, steward_priv to dev | shared | required by every reader |
| GUIDED_CAND | Packed file or checkpoint: map-guided candidate | A4.6, A4.6einit | A4.6sel (fwd, kl, selV, teacherQ; always); A4.6signscreen (fwd, kl, readD, teacherQ; always) | dev to dev | qwen, formula | required by every reader |
| H_REG_ONLY.lfm2 | H: H claim registration of kind H_ONLY, with its no-R certificate | H_CLAIM.lfm2 | HONLY_CLAIM.lfm2 (always) | adjudicator to adjudicator | lfm2 | required by every reader |
| H_REG_ONLY.lfm3 | H: H claim registration of kind H_ONLY, with its no-R certificate | H_CLAIM.lfm3 | HONLY_CLAIM.lfm3 (always) | adjudicator to adjudicator | lfm3 | required by every reader |
| H_REG_ONLY.qwen | H: H claim registration of kind H_ONLY, with its no-R certificate | H_CLAIM.qwen | HONLY_CLAIM.qwen (always) | adjudicator to adjudicator | qwen | required by every reader |
| H_REG_R.lfm2 | H: H claim registration of kind H_R | H_CLAIM.lfm2 | BROAD_CLAIM.lfm2 (always) | adjudicator to adjudicator | lfm2 | required by every reader |
| H_REG_R.lfm3 | H: H claim registration of kind H_R | H_CLAIM.lfm3 | BROAD_CLAIM.lfm3 (always) | adjudicator to adjudicator | lfm3 | required by every reader |
| H_REG_R.qwen | H: H claim registration of kind H_R | H_CLAIM.qwen | BROAD_CLAIM.qwen (always) | adjudicator to adjudicator | qwen | required by every reader |
| PARENT_ARCHIVE.lfm2 | Path replay and trace: sealed parent generations | B13.lfm2.gen | B13.lfm2.paths (audit_lfm2, fwd, interv; always) | evaluator to auditor | lfm2 | required by every reader |
| PARENT_ARCHIVE.lfm3 | Path replay and trace: sealed parent generations | B13.lfm3.gen | B13.lfm3.paths (audit_lfm3, fwd, interv; always) | evaluator to auditor | lfm3 | required by every reader |
| PARENT_ARCHIVE.qwen | Path replay and trace: sealed parent generations | A1.3parent | B10parent (auditQ, fwd, interv; always) | evaluator to auditor | qwen | required by every reader |
| PARENT_ATLAS | Native rebuild: partial parent atlas | ATLAS | B10model.qwen (auditQ, fwd, interv; always); B10model.relboole (auditQ, fwd, interv; always); B10model.relprism (auditQ, fwd, interv; always); B11.qwen (dict, fwd, interv, readD; always); B11.relboole (dict, fwd, interv, readD; always); B11.relprism (dict, fwd, interv, readD; always) | dev to auditor, dev | qwen | required by every reader |
| PARENT_ATLAS.lfm2 | Native rebuild: partial parent atlas | B13.lfm2.atlas | B10model.lfm2 (audit_lfm2, fwd, interv; always); B11.lfm2 (dict, fwd, interv, readD_lfm2; always) | fmap_lfm2 to auditor, fmap_lfm2 | lfm2 | required by every reader |
| PARENT_ATLAS.lfm3 | Native rebuild: partial parent atlas | B13.lfm3.atlas | B10model.lfm3 (audit_lfm3, fwd, interv; always); B11.lfm3 (dict, fwd, interv, readD_lfm3; always) | fmap_lfm3 to auditor, fmap_lfm3 | lfm3 | required by every reader |
| PARENT_PATHS | Path replay and trace: parent per-item paths | B10parent | B10model.qwen (auditQ, fwd, interv; always); B10model.relboole (auditQ, fwd, interv; always); B10model.relprism (auditQ, fwd, interv; always) | auditor to auditor | qwen | required by every reader |
| PARENT_PATHS.lfm2 | Path replay and trace: parent per-item paths | B13.lfm2.paths | B10model.lfm2 (audit_lfm2, fwd, interv; always) | auditor to auditor | lfm2 | required by every reader |
| PARENT_PATHS.lfm3 | Path replay and trace: parent per-item paths | B13.lfm3.paths | B10model.lfm3 (audit_lfm3, fwd, interv; always) | auditor to auditor | lfm3 | required by every reader |
| PILOT_PAIR | Model weights: legal fixed comparator file | A1.2import.prism, A4.1cov, RTN | A1.4 (fwd, kl, pilotV, readD, teacherQ; always) | dev to dev | qwen | required by every reader |
| PRED_F | Score artifacts: sealed predecessor | A4.5score, T2score.cov | F-rungs (always); QUAL (always); T8 (always) | evaluator to adjudicator | qwen, formula | required by every reader |
| PRED_R.boole | Score artifacts: sealed predecessor | A3.anchor.boole, A3.score.boole | R-rungs.boole (always) | evaluator to adjudicator | qwen, boole | required by every reader |
| PRED_R.prism | Score artifacts: sealed predecessor | A1.3rel.prism, A3.score.prism | R-rungs.prism (always) | evaluator to adjudicator | qwen, prism | required by every reader |
| PROXY_ADMIT | Calibration T: admitted proxy corpus | SCREEN.static | A4.3 (trainP; always) | steward_priv to dev | shared | required by every reader |
| RECIPE_SEL | Experiment and recipe registry: selected recipe version | A4.4, A4.4rawsel, A4.6sel, A4.7sel | A4.5train (pack, readTD, teacherQ, trainF; always); INIT.conf (always); REQ.a45 (always) | dev to control, dev | qwen, formula | required by every reader |
| REC_CAND.boole | Packed file or checkpoint: recovery candidate | A3.4, A3.4b | A3.sel.boole (fwd, kl, selV, teacherQ; always) | dev to dev | qwen, boole | required by every reader |
| REC_CAND.prism | Packed file or checkpoint: recovery candidate | A3.1, A3.2, A3.3early, A3.3early.fixed, A3.3late, A3.3late.fixed | A3.sel.prism (fwd, kl, selV, teacherQ; always) | dev to dev | qwen, prism | required by every reader |
| REC_CKPT1.boole | Experiment and recipe registry: selected stage-1 checkpoint certificate | A3.ckptsel.boole | INIT.A3.4b (always) | dev to dev | qwen, boole | required by every reader |
| REC_CKPT1.prism | Experiment and recipe registry: selected stage-1 checkpoint certificate | A3.ckptsel.prism | INIT.A3.2 (always) | dev to dev | qwen, prism | required by every reader |
| REC_CKPT2.prism | Experiment and recipe registry: selected stage-2 checkpoint certificate | A3.ckptsel.prism2 | INIT.late (always); INIT.late.fixed (always) | dev to dev | qwen, prism | required by every reader |
| REC_SEL.boole | Experiment and recipe registry: selected recovery recipe | A3.sel.boole | A3.confirm.boole (pack, readTD, teacherQ, trainF; always); INIT.recconf.boole (always) | dev to dev | qwen, boole | required by every reader |
| REC_SEL.prism | Experiment and recipe registry: selected recovery recipe | A3.sel.prism | A3.confirm.prism (pack, readTD, teacherQ, trainF; always); INIT.recconf.prism (always) | dev to dev | qwen, prism | required by every reader |
| RELEASED_FILE.boole | Model weights: released comparator; format status recorded by import and codec evidence | A1.2import.boole | B11.relboole (dict, fwd, interv, readD; always); CHILD.relboole.struct (fwd, readD; always) | dev to dev | qwen, boole | required by every reader |
| RELEASED_FILE.prism | Model weights: released comparator; format status recorded by import and codec evidence | A1.2import.prism | B11.relprism (dict, fwd, interv, readD; always); CHILD.relprism.struct (fwd, readD; always) | dev to dev | qwen, prism | required by every reader |
| REPL_TARGET.T4 | Replication replay and independent cohort input: award package to the replicator only | T4 | A6.fresh.T4 (pack, readTD, teacherQ, trainF; always); A6.replay.T4 (pack, readTD, teacherQ, trainF; always); INIT.repfresh.T4 (always); INIT.repreplay.T4 (always) | adjudicator to replicator | qwen, formula | required by every reader |
| REPL_TARGET.T5a | Replication replay and independent cohort input: award package to the replicator only | T5a | A6.fresh.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; always); A6.replay.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; always); INIT.repfresh.T5a (always); INIT.repreplay.T5a (always) | adjudicator to replicator | lfm2, formula | required by every reader |
| REPL_TARGET.T5b | Replication replay and independent cohort input: award package to the replicator only | T5b | A6.fresh.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; always); A6.replay.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; always); INIT.repfresh.T5b (always); INIT.repreplay.T5b (always) | adjudicator to replicator | lfm3, formula | required by every reader |
| REPL_TARGET.T8 | Replication replay and independent cohort input: award package to the replicator only | T8 | A6.fresh.T8 (pack, readTD, teacherQ, trainF; always); A6.replay.T8 (pack, readTD, teacherQ, trainF; always); INIT.repfresh.T8 (always); INIT.repreplay.T8 (always) | adjudicator to replicator | qwen, formula | required by every reader |
| ROLE_HYP | Native rebuild: role hypothesis | B6model, B6native, B8.first, B8.site | B8.roletest (fwd, interv, readD; always) | dev to dev | qwen | required by every reader |
| ROLE_HYP.lfm2 | Native rebuild: role hypothesis | B13.lfm2.disc, B13.lfm2.discmodel | B13.lfm2.roletest (fwd, interv, readD_lfm2; always) | fmap_lfm2 to fmap_lfm2 | lfm2 | required by every reader |
| ROLE_HYP.lfm3 | Native rebuild: role hypothesis | B13.lfm3.disc, B13.lfm3.discmodel | B13.lfm3.roletest (fwd, interv, readD_lfm3; always) | fmap_lfm3 to fmap_lfm3 | lfm3 | required by every reader |
| ROLE_RESULT | Native rebuild: role-test result | B8.roletest | B8.role (always) | dev to dev | qwen | required by every reader |
| ROLE_RESULT.lfm2 | Native rebuild: role-test result | B13.lfm2.roletest | B13.lfm2.role (always) | fmap_lfm2 to fmap_lfm2 | lfm2 | required by every reader |
| ROLE_RESULT.lfm3 | Native rebuild: role-test result | B13.lfm3.roletest | B13.lfm3.role (always) | fmap_lfm3 to fmap_lfm3 | lfm3 | required by every reader |
| R_SCORE.lfm2 | Score artifacts: R score record keyed by claim, cohort and lineage | A5.lfm2.score | BROAD_CLAIM.lfm2 (always) | evaluator to adjudicator | lfm2 | required by every reader |
| R_SCORE.lfm3 | Score artifacts: R score record keyed by claim, cohort and lineage | A5.lfm3.score | BROAD_CLAIM.lfm3 (always) | evaluator to adjudicator | lfm3 | required by every reader |
| R_SCORE.qwen | Score artifacts: R score record keyed by claim, cohort and lineage | A3.score.boole, A3.score.prism, A4.5score | BROAD_CLAIM.qwen (always) | evaluator to adjudicator | qwen | required by every reader |
| SELECTED_SET | Experiment and recipe registry: locked compared set, to the reserve auditor | A4.4 | A4.4audit (auditV, fwd; always) | dev to reserve_audit | qwen, formula | required by every reader |
| STAGE1.boole | Packed file or checkpoint: recovery stage-1 checkpoint | A3.4 | A3.ckptsel.boole (fwd, kl, selV, teacherQ; always) | dev to dev | qwen, boole | required by every reader |
| STAGE1.prism | Packed file or checkpoint: recovery stage-1 checkpoint | A3.1 | A3.ckptsel.prism (fwd, kl, selV, teacherQ; always) | dev to dev | qwen, prism | required by every reader |
| STAGE2.prism | Packed file or checkpoint: recovery stage-2 checkpoint | A3.2 | A3.ckptsel.prism2 (fwd, kl, selV, teacherQ; always) | dev to dev | qwen, prism | required by every reader |
| STAGE_CERT | Experiment and recipe registry: stage certificate | A4.4cut | A4.4armN (pack, readTD, teacherQ, train; always); INIT.race.armN (always) | dev to dev | qwen, formula | required by every reader |
| START_CAND | Model weights: legal start candidate | A4.1cov, A4.2, A4.startP2, A4.startP6, A4.startgen, A4.startgen.weight, RTN | A4.4arm0 (pack, readTD, teacherQ, train; always); A4.4armRaw (pack, readTD, train; always); A4.startsel (fwd, kl, selV, teacherQ; always); INIT.A4.4pilot (always); INIT.race.arm0 (always); INIT.race.armRaw (always); INIT.race.einit (always) | dev to dev | qwen, formula | required by every reader |
| START_SEL | Experiment and recipe registry: selected start certificate | A4.startsel | A4.6 (pack, readTD, teacherQ, train; always); INIT.a47 (always); INIT.race.a46 (always) | dev to dev | qwen, formula | required by every reader |
| TDATA.a47.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.a47 | A4.7 (pack, readTD, teacherQ, train; under its objective) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.a47.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM | A4.7 (pack, readTD, teacherQ, train; under its objective) | dev to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.a47.teacher | Teacher response cache: admitted teacher targets of one training context | A1.5desc | A4.7 (pack, readTD, teacherQ, train; under its objective) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.a47.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC | A4.7 (pack, readTD, teacherQ, train; under its objective) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.conf.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.conf | A4.5train (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.conf.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM | A4.5train (pack, readTD, teacherQ, trainF; under its objective) | dev to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.conf.teacher | Teacher response cache: admitted teacher targets of one training context | A1.5desc | A4.5train (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.conf.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC | A4.5train (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.early.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.early | A3.3early (pack, readTD, teacherQ, train; always) | steward_priv to dev | qwen, prism | required by every reader |
| TDATA.late.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.late | A3.3late (pack, readTD, teacherQ, train; always) | steward_priv to dev | qwen, prism | required by every reader |
| TDATA.lfm2.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.lfm2 | A5.lfm2.conv (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | steward_priv to dev | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.lfm2.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM.lfm2 | A5.lfm2.conv (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | dev to dev | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.lfm2.teacher | Teacher response cache: admitted teacher targets of one training context | A5.lfm2.desc | A5.lfm2.conv (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | steward_priv to dev | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.lfm2.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC.lfm2 | A5.lfm2.conv (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | steward_priv to dev | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.lfm3.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.lfm3 | A5.lfm3.conv (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | steward_priv to dev | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.lfm3.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM.lfm3 | A5.lfm3.conv (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | dev to dev | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.lfm3.teacher | Teacher response cache: admitted teacher targets of one training context | A5.lfm3.desc | A5.lfm3.conv (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | steward_priv to dev | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.lfm3.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC.lfm3 | A5.lfm3.conv (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | steward_priv to dev | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.race.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.race | A4.4armN (pack, readTD, teacherQ, train; under its objective) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.race.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM | A4.4arm0 (pack, readTD, teacherQ, train; under its objective); A4.4armN (pack, readTD, teacherQ, train; under its objective); A4.4armRaw (pack, readTD, train; always); A4.4armReduced (pack, readTD, train; always) | dev to dev | qwen, formula | mixed: as each reader states |
| TDATA.race.teacher | Teacher response cache: admitted teacher targets of one training context | A1.5desc | A4.4arm0 (pack, readTD, teacherQ, train; under its objective); A4.4armN (pack, readTD, teacherQ, train; under its objective); A4.6 (pack, readTD, teacherQ, train; always); A4.6einit (pack, readTD, teacherQ, train; always) | steward_priv to dev | qwen, formula | mixed: as each reader states |
| TDATA.race.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC | A4.4arm0 (pack, readTD, teacherQ, train; under its objective); A4.4armN (pack, readTD, teacherQ, train; under its objective) | steward_priv to dev | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.recconf.boole.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM | A3.confirm.boole (pack, readTD, teacherQ, trainF; under its objective) | dev to dev | qwen, boole | required when the reader's registered objective uses this component |
| TDATA.recconf.boole.teacher | Teacher response cache: admitted teacher targets of one training context | A1.5desc | A3.confirm.boole (pack, readTD, teacherQ, trainF; always) | steward_priv to dev | qwen, boole | required by every reader |
| TDATA.recconf.prism.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.recconf.prism | A3.confirm.prism (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to dev | qwen, prism | required when the reader's registered objective uses this component |
| TDATA.recconf.prism.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM | A3.confirm.prism (pack, readTD, teacherQ, trainF; under its objective) | dev to dev | qwen, prism | required when the reader's registered objective uses this component |
| TDATA.recconf.prism.teacher | Teacher response cache: admitted teacher targets of one training context | A1.5desc | A3.confirm.prism (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to dev | qwen, prism | required when the reader's registered objective uses this component |
| TDATA.repfresh.T4.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.repfresh.T4 | A6.fresh.T4 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T4.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM | A6.fresh.T4 (pack, readTD, teacherQ, trainF; under its objective) | dev to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T4.teacher | Teacher response cache: admitted teacher targets of one training context | A1.5desc | A6.fresh.T4 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T4.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC | A6.fresh.T4 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5a.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.repfresh.T5a | A6.fresh.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | steward_priv to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5a.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM.lfm2 | A6.fresh.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | dev to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5a.teacher | Teacher response cache: admitted teacher targets of one training context | A5.lfm2.desc | A6.fresh.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | steward_priv to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5a.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC.lfm2 | A6.fresh.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | steward_priv to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5b.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.repfresh.T5b | A6.fresh.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | steward_priv to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5b.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM.lfm3 | A6.fresh.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | dev to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5b.teacher | Teacher response cache: admitted teacher targets of one training context | A5.lfm3.desc | A6.fresh.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | steward_priv to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T5b.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC.lfm3 | A6.fresh.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | steward_priv to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T8.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.repfresh.T8 | A6.fresh.T8 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T8.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM | A6.fresh.T8 (pack, readTD, teacherQ, trainF; under its objective) | dev to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T8.teacher | Teacher response cache: admitted teacher targets of one training context | A1.5desc | A6.fresh.T8 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repfresh.T8.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC | A6.fresh.T8 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T4.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.repreplay.T4 | A6.replay.T4 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T4.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM | A6.replay.T4 (pack, readTD, teacherQ, trainF; under its objective) | dev to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T4.teacher | Teacher response cache: admitted teacher targets of one training context | A1.5desc | A6.replay.T4 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T4.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC | A6.replay.T4 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5a.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.repreplay.T5a | A6.replay.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | steward_priv to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5a.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM.lfm2 | A6.replay.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | dev to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5a.teacher | Teacher response cache: admitted teacher targets of one training context | A5.lfm2.desc | A6.replay.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | steward_priv to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5a.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC.lfm2 | A6.replay.T5a (calT_lfm2, pack, readTD, teacher_lfm2, trainF; under its objective) | steward_priv to replicator | lfm2, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5b.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.repreplay.T5b | A6.replay.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | steward_priv to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5b.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM.lfm3 | A6.replay.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | dev to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5b.teacher | Teacher response cache: admitted teacher targets of one training context | A5.lfm3.desc | A6.replay.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | steward_priv to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T5b.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC.lfm3 | A6.replay.T5b (calT_lfm3, pack, readTD, teacher_lfm3, trainF; under its objective) | steward_priv to replicator | lfm3, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T8.onpol | Teacher response cache: screened on-policy batches of one training context | ONDESC.repreplay.T8 | A6.replay.T8 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T8.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM | A6.replay.T8 (pack, readTD, teacherQ, trainF; under its objective) | dev to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T8.teacher | Teacher response cache: admitted teacher targets of one training context | A1.5desc | A6.replay.T8 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.repreplay.T8.verified | Teacher response cache: admitted independently verified answers of one training context | VA_DESC | A6.replay.T8 (pack, readTD, teacherQ, trainF; under its objective) | steward_priv to replicator | qwen, formula | required when the reader's registered objective uses this component |
| TDATA.static.raw | Source corpus and admitted raw text: admitted raw text of one training context | RAW_ASM | A3.2 (pack, readTD, teacherQ, train; under its objective); A3.4b (pack, readTD, teacherQ, train; under its objective) | dev to dev | qwen | required when the reader's registered objective uses this component |
| TDATA.static.teacher | Teacher response cache: admitted teacher targets of one training context | A1.5desc | A3.1 (pack, readTD, teacherQ, train; always); A3.2 (pack, readTD, teacherQ, train; always); A3.3early.fixed (pack, readTD, teacherQ, train; always); A3.3late.fixed (pack, readTD, teacherQ, train; always); A3.4 (pack, readTD, teacherQ, train; always); A3.4b (pack, readTD, teacherQ, train; always); A4.1Lr.cov (pack, readTD, teacherQ, train; always); A4.1Lr.rtn (pack, readTD, teacherQ, train; always); A4.4pilot (pack, readTD, teacherQ, train; always); A4.startP6 (pack, readTD, teacherQ, train; always) | steward_priv to dev | qwen | required by every reader |
| X2_FILE | Model weights: strict converted or recovered file | A2.4, A3.1, A3.2, A3.3early, A3.3early.fixed, A3.3late, A3.3late.fixed, A3.4, A3.4b, A3.confirm.boole, A3.confirm.prism, A4.1Lr.cov, A4.1Lr.rtn, A4.1cov, A4.2, A4.4arm0, A4.4armN, A4.4armRaw, A4.4armReduced, A4.4pilot, A4.5train, A4.6, A4.6einit, A4.7, A4.startP2, A4.startP6, A4.startgen, A4.startgen.weight, RTN | AUDITSCORE.qwen (score; always); B11.qwen (dict, fwd, interv, readD; always); CHILD.qwen.struct (fwd, readD; always) | dev to dev, evaluator | qwen | required by every reader |
| X2_FILE.lfm2 | Model weights: strict converted or recovered file | A5.lfm2.conv, A5.lfm2.floor | AUDITSCORE.lfm2 (score_lfm2; always); B11.lfm2 (dict, fwd, interv, readD_lfm2; always); CHILD.lfm2.struct (fwd, readD_lfm2; always) | dev to evaluator, fmap_lfm2 | lfm2 | required by every reader |
| X2_FILE.lfm3 | Model weights: strict converted or recovered file | A5.lfm3.conv, A5.lfm3.floor | AUDITSCORE.lfm3 (score_lfm3; always); B11.lfm3 (dict, fwd, interv, readD_lfm3; always); CHILD.lfm3.struct (fwd, readD_lfm3; always) | dev to evaluator, fmap_lfm3 | lfm3 | required by every reader |
| X4_READY | Native rebuild: development-safe X4 role/effect weights certificate | B12 | A4.6 (pack, readTD, teacherQ, train; always); A4.6einit (pack, readTD, teacherQ, train; always); INIT.race.einit (always) | dev to dev | qwen | required by every reader |
| X5 | Score artifacts: sealed per-item archive | A3.anchor.boole, A3.score.boole, A3.score.prism, A4.5score, AUDITSCORE.qwen, T2score.cov, T2score.rtn | B10model.qwen (auditQ, fwd, interv; always) | evaluator to auditor | qwen | required by every reader |
| X5.lfm2 | Score artifacts: sealed per-item archive | A5.lfm2.floorscore, A5.lfm2.score, AUDITSCORE.lfm2 | B10model.lfm2 (audit_lfm2, fwd, interv; always) | evaluator to auditor | lfm2 | required by every reader |
| X5.lfm3 | Score artifacts: sealed per-item archive | A5.lfm3.floorscore, A5.lfm3.score, AUDITSCORE.lfm3 | B10model.lfm3 (audit_lfm3, fwd, interv; always) | evaluator to auditor | lfm3 | required by every reader |
| X5.relboole | Score artifacts: released file's sealed archive | A1.3rel.boole | B10model.relboole (auditQ, fwd, interv; always) | evaluator to auditor | qwen, boole | required by every reader |
| X5.relprism | Score artifacts: released file's sealed archive | A1.3rel.prism | B10model.relprism (auditQ, fwd, interv; always) | evaluator to auditor | qwen, prism | required by every reader |

## 2. Requirements outside the graph's ports, per model-executing task

Every task below also needs: the pinned executable stack of its operations (runtime source and build, numerical libraries, dependency lock, kernel and device configuration; inventory class: runtime source), validated before the task's first invocation; the model configuration and tokenizer of every model it loads; the registered device class and its operating system identity; the principal of its role, verified by the gate; and its campaign authorization, resting directly on D1, D2 and the installed gate (GATE_READY). A task with no model operation needs only its script runtime and role principal. "Operands" names every artifact the task loads, with its role (`workflow.py`, OPERAND_ROLE_SET): a verified initializer (version 0 of its context's checkpoint chain, or for a registered continuation its named prior certified version) for every training task; the reference teacher, the exact parent that its teacher queries or KL read; a teacher output, stored outputs that authorize reading them and never a query; a comparison file or an atlas or floor it is measured against; an admitted tool or admitted data; candidate data, a pre-admission batch only a screen may read; and the subject, the file, checkpoint, cohort or batch the operation acts on. An ancestor that is not listed is never an operand. Temporary training state (optimizer, sampler and random state, restart artifacts) is kept with the run and never published.

| Task | Role | Scope | Operations | Campaign | Floor | Operands (role) | Temporary training state | Retention |
|---|---|---|---|---|---|---|---|---|
| A1.1 | dev | qwen | fwdFix | RA_ref | none | B1 (subject), FIXTURE (admitted data) | none | development evidence |
| A1.2c | dev | qwen, formula | fwdFix | RA_ref | none | FIXTURE (admitted data), RTN (subject) | none | development evidence |
| A1.3parent | evaluator | qwen | score | RA_eval | none | F0parent (subject) | none | restricted evidence |
| A1.3rel.boole | evaluator | qwen, boole | score | RA_eval | none | F0rel.boole (subject) | none | restricted evidence |
| A1.3rel.prism | evaluator | qwen, prism | score | RA_eval | none | F0rel.prism (subject) | none | restricted evidence |
| A1.3tern | evaluator | qwen | score | RA_eval | none | F0tern (subject) | none | restricted evidence |
| A1.4 | dev | qwen | fwd, kl, pilotV, readD, teacherQ | RA_pilot | none | A1.1 (reference teacher), ADMIT_D (admitted data), ADMIT_VPILOT (admitted data), B3 (atlas or floor), PILOT_PAIR (comparison file) | none | development evidence |
| A1.5 | dev | qwen | readT, teacherQ, train | RA_pilot | none | A1.1 (reference teacher), ADMIT_TGEN (admitted data), INIT.A1.5 (initializer) | kept with the run | development evidence |
| A1.5desc | steward_priv | qwen | embed | RA_data | none | A1.5gen (subject), screen embedding model (admitted tool) | none | steward record |
| A1.5gen | dev | qwen | genTeacher, teacherQ | RA_data | none | A1.1 (reference teacher), ADMIT_PROMPTS (admitted data) | none | development evidence |
| A1.7 | dev | qwen | teacherQ, train | RA_pilot | none | A1.1 (reference teacher), INIT.A1.7 (initializer), SYNTH_FIX (admitted data) | kept with the run | development evidence |
| A2.3 | dev | qwen, prism | fwd, interv, kl, readD, teacherQ | RA_diag | B3 | A1.1 (reference teacher), A1.2import.prism (comparison file), ADMIT_D (admitted data), B3 (atlas or floor), RTN (atlas or floor) | none | development evidence |
| A2.3.boole | dev | qwen, boole | fwd, interv, kl, readD, teacherQ | RA_diag | B3 | A1.1 (reference teacher), A1.2import.boole (comparison file), ADMIT_D (admitted data), B3 (atlas or floor), RTN (atlas or floor) | none | development evidence |
| A2.3pre | dev | qwen, prism | fwdFix, teacherQ | RA_ref | none | A1.1 (reference teacher), A1.2import.prism (comparison file), FIXTURE (admitted data) | none | development evidence |
| A2.3pre.boole | dev | qwen, boole | fwdFix, teacherQ | RA_ref | none | A1.1 (reference teacher), A1.2import.boole (comparison file), FIXTURE (admitted data) | none | development evidence |
| A2.3pre.tern | dev | qwen | fwdFix | RA_ref | none | A1.2import.tern (subject), FIXTURE (admitted data) | none | development evidence |
| A2.4 | dev | qwen, boole | fwd, pack, pilotV, teacherQ | RA_diag | none | A1.1 (reference teacher), A1.2import.boole (comparison file), ADMIT_VPILOT (admitted data) | none | development evidence |
| A2.4swap | dev | qwen, prism | fwd, interv, readD, teacherQ | RA_diag | B3 | A1.1 (reference teacher), A1.2import.prism (comparison file), ADMIT_D (admitted data), B3 (atlas or floor) | none | development evidence |
| A3.1 | dev | qwen, prism | pack, readTD, teacherQ, train | RA_recovery | none | A1.1 (reference teacher), INIT.A3.1 (initializer), TDATA.static.teacher (admitted data) | kept with the run | development evidence |
| A3.2 | dev | qwen, prism | pack, readTD, teacherQ, train | RA_recovery | none | A1.1 (reference teacher), INIT.A3.2 (initializer), TDATA.static.raw (admitted data), TDATA.static.teacher (admitted data) | kept with the run | development evidence |
| A3.3early | dev | qwen, prism | pack, readTD, teacherQ, train | RA_recovery | none | A1.1 (reference teacher), INIT.early (initializer), TDATA.early.onpol (admitted data) | kept with the run | development evidence |
| A3.3early.fixed | dev | qwen, prism | pack, readTD, teacherQ, train | RA_recovery | none | A1.1 (reference teacher), INIT.early.fixed (initializer), TDATA.static.teacher (admitted data) | kept with the run | development evidence |
| A3.3late | dev | qwen, prism | pack, readTD, teacherQ, train | RA_recovery | none | A1.1 (reference teacher), INIT.late (initializer), TDATA.late.onpol (admitted data) | kept with the run | development evidence |
| A3.3late.fixed | dev | qwen, prism | pack, readTD, teacherQ, train | RA_recovery | none | A1.1 (reference teacher), INIT.late.fixed (initializer), TDATA.static.teacher (admitted data) | kept with the run | development evidence |
| A3.4 | dev | qwen, boole | pack, readTD, teacherQ, train | RA_recovery | none | A1.1 (reference teacher), INIT.A3.4 (initializer), TDATA.static.teacher (admitted data) | kept with the run | development evidence |
| A3.4b | dev | qwen, boole | pack, readTD, teacherQ, train | RA_recovery | none | A1.1 (reference teacher), INIT.A3.4b (initializer), TDATA.static.raw (admitted data), TDATA.static.teacher (admitted data) | kept with the run | development evidence |
| A3.anchor.boole | evaluator | qwen, boole | score | RA_eval | none | A2.4adm (subject) | none | restricted evidence |
| A3.ckptsel.boole | dev | qwen, boole | fwd, kl, selV, teacherQ | RA_recovery | none | A1.1 (reference teacher), ADMIT_VSELECT.1 (admitted data), B3 (atlas or floor), STAGE1.boole (subject) | none | development evidence |
| A3.ckptsel.prism | dev | qwen, prism | fwd, kl, selV, teacherQ | RA_recovery | none | A1.1 (reference teacher), ADMIT_VSELECT.1 (admitted data), B3 (atlas or floor), STAGE1.prism (subject) | none | development evidence |
| A3.ckptsel.prism2 | dev | qwen, prism | fwd, kl, selV, teacherQ | RA_recovery | none | A1.1 (reference teacher), ADMIT_VSELECT.1 (admitted data), B3 (atlas or floor), STAGE2.prism (subject) | none | development evidence |
| A3.confirm.boole | dev | qwen, boole | pack, readTD, teacherQ, trainF | RA_recovery | none | A1.1 (reference teacher), INIT.recconf.boole (initializer), TDATA.recconf.boole.raw (admitted data), TDATA.recconf.boole.teacher (admitted data) | kept with the run | development evidence |
| A3.confirm.prism | dev | qwen, prism | pack, readTD, teacherQ, trainF | RA_recovery | none | A1.1 (reference teacher), INIT.recconf.prism (initializer), TDATA.recconf.prism.onpol (admitted data), TDATA.recconf.prism.raw (admitted data), TDATA.recconf.prism.teacher (admitted data) | kept with the run | development evidence |
| A3.score.boole | evaluator | qwen, boole | score | RA_eval | none | A3.confirm.boole (subject) | none | restricted evidence |
| A3.score.prism | evaluator | qwen, prism | score | RA_eval | none | A3.confirm.prism (subject) | none | restricted evidence |
| A3.sel.boole | dev | qwen, boole | fwd, kl, selV, teacherQ | RA_recovery | none | A1.1 (reference teacher), ADMIT_VSELECT.1 (admitted data), B3 (atlas or floor), REC_CAND.boole (subject) | none | development evidence |
| A3.sel.prism | dev | qwen, prism | fwd, kl, selV, teacherQ | RA_recovery | none | A1.1 (reference teacher), ADMIT_VSELECT.1 (admitted data), B3 (atlas or floor), REC_CAND.prism (subject) | none | development evidence |
| A4.1Lf.cov | dev | qwen, formula | fwd, interv, kl, pilotV, readD, teacherQ | RA_diag | B3 | A1.1 (reference teacher), A4.1cov (atlas or floor), ADMIT_D (admitted data), ADMIT_VPILOT (admitted data), B3 (atlas or floor) | none | development evidence |
| A4.1Lf.rtn | dev | qwen, formula | fwd, interv, kl, pilotV, readD, teacherQ | RA_diag | B3 | A1.1 (reference teacher), ADMIT_D (admitted data), ADMIT_VPILOT (admitted data), B3 (atlas or floor), RTN (atlas or floor) | none | development evidence |
| A4.1Lr.cov | dev | qwen, formula | pack, readTD, teacherQ, train | RA_race | none | A1.1 (reference teacher), INIT.A4.1Lr.cov (initializer), TDATA.static.teacher (admitted data) | kept with the run | development evidence |
| A4.1Lr.rtn | dev | qwen, formula | pack, readTD, teacherQ, train | RA_race | none | A1.1 (reference teacher), INIT.A4.1Lr.rtn (initializer), TDATA.static.teacher (admitted data) | kept with the run | development evidence |
| A4.1cov | dev | qwen, formula | calT, fwd, pack, teacherQ | RA_diag | none | A1.1 (reference teacher), B3 (atlas or floor), CALIB_T (admitted data) | none | development evidence |
| A4.2 | dev | qwen, formula | calT, fwd, kl, pack, readD, teacherQ | RA_diag | none | A1.1 (reference teacher), A4.1cov (atlas or floor), ADMIT_D (admitted data), B3 (atlas or floor), CALIB_T (admitted data), RTN (atlas or floor) | none | development evidence |
| A4.3 | dev | shared | trainP | RA_pilot | none | INIT.A4.3 (initializer), PROXY_ADMIT (admitted data) | kept with the run | development evidence |
| A4.4 | dev | qwen, formula | fwd, kl, selV, teacherQ | RA_race | none | A1.1 (reference teacher), ADMIT_VSELECT.1 (admitted data), ARM_CKPT (subject), B3 (atlas or floor) | none | development evidence |
| A4.4arm0 | dev | qwen, formula | pack, readTD, teacherQ, train | RA_race | none | A1.1 (reference teacher), INIT.race.arm0 (initializer), TDATA.race.raw (admitted data), TDATA.race.teacher (admitted data), TDATA.race.verified (admitted data) | kept with the run | development evidence |
| A4.4armN | dev | qwen, formula | pack, readTD, teacherQ, train | RA_race | none | A1.1 (reference teacher), INIT.race.armN (initializer), TDATA.race.onpol (admitted data), TDATA.race.raw (admitted data), TDATA.race.teacher (admitted data), TDATA.race.verified (admitted data) | kept with the run | development evidence |
| A4.4armRaw | dev | qwen, formula | pack, readTD, train | RA_race | none | INIT.race.armRaw (initializer), TDATA.race.raw (admitted data) | kept with the run | development evidence |
| A4.4armReduced | dev | qwen, formula | pack, readTD, train | RA_race | none | INIT.rawReduced (initializer), TDATA.race.raw (admitted data) | kept with the run | development evidence |
| A4.4audit | reserve_audit | qwen, formula | auditV, fwd | RA_race | none | ADMIT_VAUDIT.1 (admitted data), B3 (atlas or floor), SELECTED_SET (subject) | none | restricted evidence |
| A4.4cut | dev | qwen, formula | fwd, kl, selV, teacherQ | RA_race | none | A1.1 (reference teacher), ADMIT_VSELECT.1 (admitted data), ARM_CKPT (subject), B3 (atlas or floor) | none | development evidence |
| A4.4pilot | dev | qwen, formula | pack, readTD, teacherQ, train | RA_race | none | A1.1 (reference teacher), INIT.A4.4pilot (initializer), TDATA.static.teacher (admitted data) | kept with the run | development evidence |
| A4.4rawsel | dev | qwen, formula | fwd, kl, selV, teacherQ | RA_race | none | A1.1 (reference teacher), A4.4armReduced (subject), ADMIT_VSELECT.1 (admitted data), B3 (atlas or floor) | none | development evidence |
| A4.5score | evaluator | qwen, formula | score | RA_eval | none | A4.5train (subject) | none | restricted evidence |
| A4.5train | dev | qwen, formula | pack, readTD, teacherQ, trainF | RA_race | none | A1.1 (reference teacher), INIT.conf (initializer), TDATA.conf.onpol (admitted data), TDATA.conf.raw (admitted data), TDATA.conf.teacher (admitted data), TDATA.conf.verified (admitted data) | kept with the run | development evidence |
| A4.6 | dev | qwen, formula | pack, readTD, teacherQ, train | RA_race | none | A1.1 (reference teacher), INIT.race.a46 (initializer), TDATA.race.teacher (admitted data), X4_READY (atlas or floor) | kept with the run | development evidence |
| A4.6einit | dev | qwen, formula | pack, readTD, teacherQ, train | RA_race | none | A1.1 (reference teacher), INIT.race.einit (initializer), TDATA.race.teacher (admitted data), X4_READY (atlas or floor) | kept with the run | development evidence |
| A4.6sel | dev | qwen, formula | fwd, kl, selV, teacherQ | RA_race | none | A1.1 (reference teacher), ADMIT_VSELECT.1 (admitted data), B3 (atlas or floor), GUIDED_CAND (subject) | none | development evidence |
| A4.6signscreen | dev | qwen, formula | fwd, kl, readD, teacherQ | RA_diag | none | A1.1 (reference teacher), ADMIT_D (admitted data), B3 (atlas or floor), GUIDED_CAND (subject) | none | development evidence |
| A4.7 | dev | qwen, formula | pack, readTD, teacherQ, train | RA_race | none | A1.1 (reference teacher), INIT.a47 (initializer), TDATA.a47.onpol (admitted data), TDATA.a47.raw (admitted data), TDATA.a47.teacher (admitted data), TDATA.a47.verified (admitted data) | kept with the run | development evidence |
| A4.7sel | dev | qwen, formula | fwd, kl, selVfresh, teacherQ | RA_race | none | A1.1 (reference teacher), A4.7 (subject), ADMIT_VSELECT.2 (admitted data), B3 (atlas or floor) | none | development evidence |
| A4.Qscreen | dev | qwen, formula | fwd, kl, readD, teacherQ | RA_diag | none | A1.1 (reference teacher), ADMIT_D (admitted data), ARM_CKPT (subject), B3 (atlas or floor) | none | development evidence |
| A4.startP2 | dev | qwen, formula | calT, fwd, pack, teacherQ | RA_race | none | A1.1 (reference teacher), A4.2 (subject), CALIB_T (admitted data) | none | development evidence |
| A4.startP6 | dev | qwen, formula | pack, readTD, teacherQ, train | RA_race | none | A1.1 (reference teacher), INIT.A4.startP6 (initializer), TDATA.static.teacher (admitted data) | kept with the run | development evidence |
| A4.startgen | dev | qwen, formula | calT, fwd, pack, teacherQ | RA_race | none | A1.1 (reference teacher), CALIB_T (admitted data) | none | development evidence |
| A4.startgen.weight | dev | qwen, formula | fwdFix, pack | RA_race, RA_ref | none | A1.1 (subject), FIXTURE (admitted data) | none | development evidence |
| A4.startsel | dev | qwen, formula | fwd, kl, selV, teacherQ | RA_race | none | A1.1 (reference teacher), ADMIT_VSELECT.1 (admitted data), B3 (atlas or floor), START_CAND (subject) | none | development evidence |
| A5.check350 | dev | lfm2 | fwdFix, trainE | RA_transfer | none | ADMIT_ENG (admitted data), FIXTURE (admitted data), INIT.A5.check350 (initializer) | kept with the run | development evidence |
| A5.lfm2.conv | dev | lfm2, formula | calT_lfm2, pack, readTD, teacher_lfm2, trainF | RA_transfer | none | A5.lfm2.pin (reference teacher), CALIB_T.lfm2 (admitted data), INIT.lfm2 (initializer), TDATA.lfm2.onpol (admitted data), TDATA.lfm2.raw (admitted data), TDATA.lfm2.teacher (admitted data), TDATA.lfm2.verified (admitted data) | kept with the run | development evidence |
| A5.lfm2.desc | steward_priv | lfm2 | embed | RA_data | none | A5.lfm2.gen (subject), screen embedding model (admitted tool) | none | steward record |
| A5.lfm2.floor | dev | lfm2 | calT_lfm2, fwd, pack, teacher_lfm2 | RA_transfer | none | A5.lfm2.pin (reference teacher), CALIB_T.lfm2 (admitted data) | none | development evidence |
| A5.lfm2.floorscore | evaluator | lfm2 | score_lfm2 | RA_eval | none | A5.lfm2.floor (subject) | none | restricted evidence |
| A5.lfm2.gen | dev | lfm2 | genTeacher_lfm2, teacher_lfm2 | RA_data | none | A5.lfm2.pin (reference teacher), ADMIT_PROMPTS.lfm2 (admitted data) | none | development evidence |
| A5.lfm2.parent | evaluator | lfm2 | scoreParent_lfm2 | RA_eval | none | FAM_LOCK.lfm2 (subject) | none | restricted evidence |
| A5.lfm2.pin | dev | lfm2 | fwdFix | RA_ref | none | FIXTURE (admitted data), LFM2-1.2B parent checkpoint (subject) | none | development evidence |
| A5.lfm2.score | evaluator | lfm2, formula | score_lfm2 | RA_eval | none | A5.lfm2.conv (subject) | none | restricted evidence |
| A5.lfm3.conv | dev | lfm3, formula | calT_lfm3, pack, readTD, teacher_lfm3, trainF | RA_transfer | none | A5.lfm3.pin (reference teacher), CALIB_T.lfm3 (admitted data), INIT.lfm3 (initializer), TDATA.lfm3.onpol (admitted data), TDATA.lfm3.raw (admitted data), TDATA.lfm3.teacher (admitted data), TDATA.lfm3.verified (admitted data) | kept with the run | development evidence |
| A5.lfm3.desc | steward_priv | lfm3 | embed | RA_data | none | A5.lfm3.gen (subject), screen embedding model (admitted tool) | none | steward record |
| A5.lfm3.floor | dev | lfm3 | calT_lfm3, fwd, pack, teacher_lfm3 | RA_transfer | none | A5.lfm3.pin (reference teacher), CALIB_T.lfm3 (admitted data) | none | development evidence |
| A5.lfm3.floorscore | evaluator | lfm3 | score_lfm3 | RA_eval | none | A5.lfm3.floor (subject) | none | restricted evidence |
| A5.lfm3.gen | dev | lfm3 | genTeacher_lfm3, teacher_lfm3 | RA_data | none | A5.lfm3.pin (reference teacher), ADMIT_PROMPTS.lfm3 (admitted data) | none | development evidence |
| A5.lfm3.parent | evaluator | lfm3 | scoreParent_lfm3 | RA_eval | none | FAM_LOCK.lfm3 (subject) | none | restricted evidence |
| A5.lfm3.pin | dev | lfm3 | fwdFix | RA_ref | none | FIXTURE (admitted data), LFM3-1.7B parent checkpoint (subject) | none | development evidence |
| A5.lfm3.score | evaluator | lfm3, formula | score_lfm3 | RA_eval | none | A5.lfm3.conv (subject) | none | restricted evidence |
| A6.fresh.T4 | replicator | qwen, formula | pack, readTD, teacherQ, trainF | RA_repl | none | A1.1 (reference teacher), INIT.repfresh.T4 (initializer), TDATA.repfresh.T4.onpol (admitted data), TDATA.repfresh.T4.raw (admitted data), TDATA.repfresh.T4.teacher (admitted data), TDATA.repfresh.T4.verified (admitted data) | kept with the run | restricted replica evidence |
| A6.fresh.T5a | replicator | lfm2, formula | calT_lfm2, pack, readTD, teacher_lfm2, trainF | RA_repl | none | A5.lfm2.pin (reference teacher), CALIB_T.lfm2 (admitted data), INIT.repfresh.T5a (initializer), TDATA.repfresh.T5a.onpol (admitted data), TDATA.repfresh.T5a.raw (admitted data), TDATA.repfresh.T5a.teacher (admitted data), TDATA.repfresh.T5a.verified (admitted data) | kept with the run | restricted replica evidence |
| A6.fresh.T5b | replicator | lfm3, formula | calT_lfm3, pack, readTD, teacher_lfm3, trainF | RA_repl | none | A5.lfm3.pin (reference teacher), CALIB_T.lfm3 (admitted data), INIT.repfresh.T5b (initializer), TDATA.repfresh.T5b.onpol (admitted data), TDATA.repfresh.T5b.raw (admitted data), TDATA.repfresh.T5b.teacher (admitted data), TDATA.repfresh.T5b.verified (admitted data) | kept with the run | restricted replica evidence |
| A6.fresh.T8 | replicator | qwen, formula | pack, readTD, teacherQ, trainF | RA_repl | none | A1.1 (reference teacher), INIT.repfresh.T8 (initializer), TDATA.repfresh.T8.onpol (admitted data), TDATA.repfresh.T8.raw (admitted data), TDATA.repfresh.T8.teacher (admitted data), TDATA.repfresh.T8.verified (admitted data) | kept with the run | restricted replica evidence |
| A6.freshscore.T4 | evaluator | qwen, formula | score | RA_eval | none | A6.fresh.T4 (subject) | none | restricted evidence |
| A6.freshscore.T5a | evaluator | lfm2, formula | score_lfm2 | RA_eval | none | A6.fresh.T5a (subject) | none | restricted evidence |
| A6.freshscore.T5b | evaluator | lfm3, formula | score_lfm3 | RA_eval | none | A6.fresh.T5b (subject) | none | restricted evidence |
| A6.freshscore.T8 | evaluator | qwen, formula | score | RA_eval | none | A6.fresh.T8 (subject) | none | restricted evidence |
| A6.replay.T4 | replicator | qwen, formula | pack, readTD, teacherQ, trainF | RA_repl | none | A1.1 (reference teacher), INIT.repreplay.T4 (initializer), TDATA.repreplay.T4.onpol (admitted data), TDATA.repreplay.T4.raw (admitted data), TDATA.repreplay.T4.teacher (admitted data), TDATA.repreplay.T4.verified (admitted data) | kept with the run | restricted replica evidence |
| A6.replay.T5a | replicator | lfm2, formula | calT_lfm2, pack, readTD, teacher_lfm2, trainF | RA_repl | none | A5.lfm2.pin (reference teacher), CALIB_T.lfm2 (admitted data), INIT.repreplay.T5a (initializer), TDATA.repreplay.T5a.onpol (admitted data), TDATA.repreplay.T5a.raw (admitted data), TDATA.repreplay.T5a.teacher (admitted data), TDATA.repreplay.T5a.verified (admitted data) | kept with the run | restricted replica evidence |
| A6.replay.T5b | replicator | lfm3, formula | calT_lfm3, pack, readTD, teacher_lfm3, trainF | RA_repl | none | A5.lfm3.pin (reference teacher), CALIB_T.lfm3 (admitted data), INIT.repreplay.T5b (initializer), TDATA.repreplay.T5b.onpol (admitted data), TDATA.repreplay.T5b.raw (admitted data), TDATA.repreplay.T5b.teacher (admitted data), TDATA.repreplay.T5b.verified (admitted data) | kept with the run | restricted replica evidence |
| A6.replay.T8 | replicator | qwen, formula | pack, readTD, teacherQ, trainF | RA_repl | none | A1.1 (reference teacher), INIT.repreplay.T8 (initializer), TDATA.repreplay.T8.onpol (admitted data), TDATA.repreplay.T8.raw (admitted data), TDATA.repreplay.T8.teacher (admitted data), TDATA.repreplay.T8.verified (admitted data) | kept with the run | restricted replica evidence |
| A6.replayscore.T4 | evaluator | qwen, formula | score | RA_eval | none | A6.replay.T4 (subject) | none | restricted evidence |
| A6.replayscore.T5a | evaluator | lfm2, formula | score_lfm2 | RA_eval | none | A6.replay.T5a (subject) | none | restricted evidence |
| A6.replayscore.T5b | evaluator | lfm3, formula | score_lfm3 | RA_eval | none | A6.replay.T5b (subject) | none | restricted evidence |
| A6.replayscore.T8 | evaluator | qwen, formula | score | RA_eval | none | A6.replay.T8 (subject) | none | restricted evidence |
| AUDITSCORE.lfm2 | evaluator | lfm2 | score_lfm2 | RA_eval | none | X2_FILE.lfm2 (subject) | none | restricted evidence |
| AUDITSCORE.lfm3 | evaluator | lfm3 | score_lfm3 | RA_eval | none | X2_FILE.lfm3 (subject) | none | restricted evidence |
| AUDITSCORE.qwen | evaluator | qwen | score | RA_eval | none | X2_FILE (subject) | none | restricted evidence |
| B10model.lfm2 | auditor | lfm2 | audit_lfm2, fwd, interv | RA_map | CHILD.lfm2.struct | B13.lfm2.struct (atlas or floor), CHILD.lfm2.role (atlas or floor), CHILD.lfm2.struct (atlas or floor), PARENT_ATLAS.lfm2 (atlas or floor), PARENT_PATHS.lfm2 (teacher output), X5.lfm2 (subject) | none | restricted evidence |
| B10model.lfm3 | auditor | lfm3 | audit_lfm3, fwd, interv | RA_map | CHILD.lfm3.struct | B13.lfm3.struct (atlas or floor), CHILD.lfm3.role (atlas or floor), CHILD.lfm3.struct (atlas or floor), PARENT_ATLAS.lfm3 (atlas or floor), PARENT_PATHS.lfm3 (teacher output), X5.lfm3 (subject) | none | restricted evidence |
| B10model.qwen | auditor | qwen | auditQ, fwd, interv | RA_map | CHILD.qwen.struct | B3 (atlas or floor), CHILD.qwen.role (atlas or floor), CHILD.qwen.struct (atlas or floor), PARENT_ATLAS (atlas or floor), PARENT_PATHS (teacher output), X5 (subject) | none | restricted evidence |
| B10model.relboole | auditor | qwen, boole | auditQ, fwd, interv | RA_map | CHILD.relboole.struct | B3 (atlas or floor), CHILD.relboole.role (atlas or floor), CHILD.relboole.struct (atlas or floor), PARENT_ATLAS (atlas or floor), PARENT_PATHS (teacher output), X5.relboole (subject) | none | restricted evidence |
| B10model.relprism | auditor | qwen, prism | auditQ, fwd, interv | RA_map | CHILD.relprism.struct | B3 (atlas or floor), CHILD.relprism.role (atlas or floor), CHILD.relprism.struct (atlas or floor), PARENT_ATLAS (atlas or floor), PARENT_PATHS (teacher output), X5.relprism (subject) | none | restricted evidence |
| B10parent | auditor | qwen | auditQ, fwd, interv | RA_map | B3 | B3 (atlas or floor), B8.role (atlas or floor), PARENT_ARCHIVE.qwen (teacher output) | none | restricted evidence |
| B11.lfm2 | fmap_lfm2 | lfm2 | dict, fwd, interv, readD_lfm2 | RA_map | CHILD.lfm2.struct | ADMIT_D.lfm2 (admitted data), B13.lfm2.struct (atlas or floor), CHILD.lfm2.struct (subject), PARENT_ATLAS.lfm2 (atlas or floor), X2_FILE.lfm2 (subject) | none | restricted evidence |
| B11.lfm3 | fmap_lfm3 | lfm3 | dict, fwd, interv, readD_lfm3 | RA_map | CHILD.lfm3.struct | ADMIT_D.lfm3 (admitted data), B13.lfm3.struct (atlas or floor), CHILD.lfm3.struct (subject), PARENT_ATLAS.lfm3 (atlas or floor), X2_FILE.lfm3 (subject) | none | restricted evidence |
| B11.qwen | dev | qwen | dict, fwd, interv, readD | RA_map | CHILD.qwen.struct | ADMIT_D (admitted data), B3 (atlas or floor), CHILD.qwen.struct (subject), PARENT_ATLAS (atlas or floor), X2_FILE (subject) | none | development evidence |
| B11.relboole | dev | qwen, boole | dict, fwd, interv, readD | RA_map | CHILD.relboole.struct | ADMIT_D (admitted data), B3 (atlas or floor), CHILD.relboole.struct (subject), PARENT_ATLAS (atlas or floor), RELEASED_FILE.boole (subject) | none | development evidence |
| B11.relprism | dev | qwen, prism | dict, fwd, interv, readD | RA_map | CHILD.relprism.struct | ADMIT_D (admitted data), B3 (atlas or floor), CHILD.relprism.struct (subject), PARENT_ATLAS (atlas or floor), RELEASED_FILE.prism (subject) | none | development evidence |
| B12 | dev | qwen | fwd, readD | RA_map | none | A1.1 (subject), ADMIT_D (admitted data), B8.role (atlas or floor) | none | development evidence |
| B13.lfm2.disc | fmap_lfm2 | lfm2 | fwd, interv, readD_lfm2 | RA_map | B13.lfm2.struct | ADMIT_D.lfm2 (admitted data), B13.lfm2.struct (subject) | none | restricted evidence |
| B13.lfm2.discmodel | fmap_lfm2 | lfm2 | fwd, labelModel, readD_lfm2 | RA_map | B13.lfm2.struct | ADMIT_D.lfm2 (admitted data), B13.lfm2.struct (subject), LABEL_TOOL (admitted tool) | none | restricted evidence |
| B13.lfm2.gen | evaluator | lfm2 | audit_gen_lfm2 | RA_eval | none | B13.lfm2.lock (subject) | none | restricted evidence |
| B13.lfm2.joint | fmap_lfm2 | lfm2 | fwd, interv, readD_lfm2 | RA_map | B13.lfm2.struct | ADMIT_D.lfm2 (admitted data), B13.lfm2.struct (subject) | none | restricted evidence |
| B13.lfm2.paths | auditor | lfm2 | audit_lfm2, fwd, interv | RA_map | B13.lfm2.struct | B13.lfm2.role (atlas or floor), B13.lfm2.struct (subject), PARENT_ARCHIVE.lfm2 (teacher output) | none | restricted evidence |
| B13.lfm2.roletest | fmap_lfm2 | lfm2 | fwd, interv, readD_lfm2 | RA_map | B13.lfm2.struct | ADMIT_D.lfm2 (admitted data), B13.lfm2.struct (subject), ROLE_HYP.lfm2 (atlas or floor) | none | restricted evidence |
| B13.lfm2.sites | fmap_lfm2 | lfm2 | fwd, interv, readD_lfm2 | RA_map | B13.lfm2.struct | ADMIT_D.lfm2 (admitted data), B13.lfm2.roleset (atlas or floor), B13.lfm2.struct (subject) | none | restricted evidence |
| B13.lfm2.struct | fmap_lfm2 | lfm2 | fwd, readD_lfm2 | RA_map | none | A5.lfm2.pin (subject), ADMIT_D.lfm2 (admitted data) | none | restricted evidence |
| B13.lfm2.wirecheck | fmap_lfm2 | lfm2 | fwd, interv, readD_lfm2 | RA_map | B13.lfm2.struct | ADMIT_D.lfm2 (admitted data), B13.lfm2.roleset (atlas or floor), B13.lfm2.struct (subject) | none | restricted evidence |
| B13.lfm3.disc | fmap_lfm3 | lfm3 | fwd, interv, readD_lfm3 | RA_map | B13.lfm3.struct | ADMIT_D.lfm3 (admitted data), B13.lfm3.struct (subject) | none | restricted evidence |
| B13.lfm3.discmodel | fmap_lfm3 | lfm3 | fwd, labelModel, readD_lfm3 | RA_map | B13.lfm3.struct | ADMIT_D.lfm3 (admitted data), B13.lfm3.struct (subject), LABEL_TOOL (admitted tool) | none | restricted evidence |
| B13.lfm3.gen | evaluator | lfm3 | audit_gen_lfm3 | RA_eval | none | B13.lfm3.lock (subject) | none | restricted evidence |
| B13.lfm3.joint | fmap_lfm3 | lfm3 | fwd, interv, readD_lfm3 | RA_map | B13.lfm3.struct | ADMIT_D.lfm3 (admitted data), B13.lfm3.struct (subject) | none | restricted evidence |
| B13.lfm3.paths | auditor | lfm3 | audit_lfm3, fwd, interv | RA_map | B13.lfm3.struct | B13.lfm3.role (atlas or floor), B13.lfm3.struct (subject), PARENT_ARCHIVE.lfm3 (teacher output) | none | restricted evidence |
| B13.lfm3.roletest | fmap_lfm3 | lfm3 | fwd, interv, readD_lfm3 | RA_map | B13.lfm3.struct | ADMIT_D.lfm3 (admitted data), B13.lfm3.struct (subject), ROLE_HYP.lfm3 (atlas or floor) | none | restricted evidence |
| B13.lfm3.sites | fmap_lfm3 | lfm3 | fwd, interv, readD_lfm3 | RA_map | B13.lfm3.struct | ADMIT_D.lfm3 (admitted data), B13.lfm3.roleset (atlas or floor), B13.lfm3.struct (subject) | none | restricted evidence |
| B13.lfm3.struct | fmap_lfm3 | lfm3 | fwd, readD_lfm3 | RA_map | none | A5.lfm3.pin (subject), ADMIT_D.lfm3 (admitted data) | none | restricted evidence |
| B13.lfm3.wirecheck | fmap_lfm3 | lfm3 | fwd, interv, readD_lfm3 | RA_map | B13.lfm3.struct | ADMIT_D.lfm3 (admitted data), B13.lfm3.roleset (atlas or floor), B13.lfm3.struct (subject) | none | restricted evidence |
| B2.screen | steward_priv | shared | embed | RA_data | none | candidate source batch (candidate data), screen embedding model (admitted tool) | none | steward record |
| B3 | dev | qwen | fwd, readD, teacherQ | RA_ref | none | A1.1 (reference teacher), ADMIT_D (admitted data) | none | development evidence |
| B3.parity | dev | qwen | fwdFix | RA_ref | none | B1 (subject), FIXTURE (admitted data) | none | development evidence |
| B4.basis | dev | qwen | dict, fwd, readD | RA_map | B3 | A1.1 (subject), ADMIT_D (admitted data), B3 (atlas or floor) | none | development evidence |
| B4d | dev | qwen, prism | fwd, readD, teacherQ | RA_map | none | A1.1 (reference teacher), A1.2import.prism (comparison file), ADMIT_D (admitted data), BASIS (atlas or floor), RTN (atlas or floor) | none | development evidence |
| B4d.boole | dev | qwen, boole | fwd, readD, teacherQ | RA_map | none | A1.1 (reference teacher), A1.2import.boole (comparison file), ADMIT_D (admitted data), BASIS (atlas or floor), RTN (atlas or floor) | none | development evidence |
| B4p | dev | qwen | dict, fwd, readD, teacherQ | RA_map | B3 | A1.1 (reference teacher), ADMIT_D (admitted data), B3 (atlas or floor), BASIS (atlas or floor) | none | development evidence |
| B5native | dev | qwen | fwd, readD, teacherQ | RA_map | none | A1.1 (reference teacher), ADMIT_D (admitted data), B3 (atlas or floor) | none | development evidence |
| B5overlay | dev | qwen | dict, fwd, readD | RA_map | B3 | A1.1 (subject), ADMIT_D (admitted data), B3 (atlas or floor), B5native (atlas or floor), BASIS (atlas or floor) | none | development evidence |
| B6model | dev | qwen | fwd, labelModel, readD | RA_map | B3 | A1.1 (subject), ADMIT_D (admitted data), B3 (atlas or floor), B5overlay (atlas or floor), LABEL_TOOL (admitted tool) | none | development evidence |
| B6native | dev | qwen | fwd, readD | RA_map | B3 | A1.1 (subject), ADMIT_D (admitted data), B3 (atlas or floor), B5native (atlas or floor) | none | development evidence |
| B7cov | dev | qwen | fwd, readD | RA_map | none | A1.1 (subject), ADMIT_D (admitted data), B7native (atlas or floor) | none | development evidence |
| B7sem | dev | qwen | fwd, readD | RA_map | none | A1.1 (subject), ADMIT_D (admitted data), B5overlay (atlas or floor) | none | development evidence |
| B7validate | dev | qwen | fwd, interv, readD | RA_map | B3 | A1.1 (subject), ADMIT_D (admitted data), B3 (atlas or floor), B7cov (atlas or floor), B7native (atlas or floor), ROLE_SET (atlas or floor) | none | development evidence |
| B8.confirm | dev | qwen | fwd, interv, readD | RA_map | B3 | A1.1 (subject), ADMIT_D (admitted data), B3 (atlas or floor), ROLE_SET (atlas or floor) | none | development evidence |
| B8.first | dev | qwen | fwd, interv, readD | RA_map | B3 | A1.1 (subject), ADMIT_D (admitted data), B3 (atlas or floor), B7native (atlas or floor) | none | development evidence |
| B8.roletest | dev | qwen | fwd, interv, readD | RA_map | B3 | A1.1 (subject), ADMIT_D (admitted data), B3 (atlas or floor), ROLE_HYP (atlas or floor) | none | development evidence |
| B8.site | dev | qwen | fwd, interv, readD | RA_map | B3 | A1.1 (subject), ADMIT_D (admitted data), B3 (atlas or floor), B7native (atlas or floor) | none | development evidence |
| B9 | dev | qwen | fwd, interv, readD | RA_map | B3 | A1.1 (subject), ADMIT_D (admitted data), B3 (atlas or floor), B5native (atlas or floor) | none | development evidence |
| CHILD.lfm2.disc | fmap_lfm2 | lfm2 | fwd, interv, readD_lfm2 | RA_map | CHILD.lfm2.struct | ADMIT_D.lfm2 (admitted data), CHILD.lfm2.struct (subject) | none | restricted evidence |
| CHILD.lfm2.discmodel | fmap_lfm2 | lfm2 | fwd, labelModel, readD_lfm2 | RA_map | CHILD.lfm2.struct | ADMIT_D.lfm2 (admitted data), CHILD.lfm2.struct (subject), LABEL_TOOL (admitted tool) | none | restricted evidence |
| CHILD.lfm2.joint | fmap_lfm2 | lfm2 | fwd, interv, readD_lfm2 | RA_map | CHILD.lfm2.struct | ADMIT_D.lfm2 (admitted data), CHILD.lfm2.struct (subject) | none | restricted evidence |
| CHILD.lfm2.roletest | fmap_lfm2 | lfm2 | fwd, interv, readD_lfm2 | RA_map | CHILD.lfm2.struct | ADMIT_D.lfm2 (admitted data), CHILD.lfm2.struct (subject), CHILD_ROLE_HYP.lfm2 (atlas or floor) | none | restricted evidence |
| CHILD.lfm2.sites | fmap_lfm2 | lfm2 | fwd, interv, readD_lfm2 | RA_map | CHILD.lfm2.struct | ADMIT_D.lfm2 (admitted data), CHILD.lfm2.roleset (atlas or floor), CHILD.lfm2.struct (subject) | none | restricted evidence |
| CHILD.lfm2.struct | fmap_lfm2 | lfm2 | fwd, readD_lfm2 | RA_map | none | ADMIT_D.lfm2 (admitted data), X2_FILE.lfm2 (subject) | none | restricted evidence |
| CHILD.lfm2.wirecheck | fmap_lfm2 | lfm2 | fwd, interv, readD_lfm2 | RA_map | CHILD.lfm2.struct | ADMIT_D.lfm2 (admitted data), CHILD.lfm2.roleset (atlas or floor), CHILD.lfm2.struct (subject) | none | restricted evidence |
| CHILD.lfm3.disc | fmap_lfm3 | lfm3 | fwd, interv, readD_lfm3 | RA_map | CHILD.lfm3.struct | ADMIT_D.lfm3 (admitted data), CHILD.lfm3.struct (subject) | none | restricted evidence |
| CHILD.lfm3.discmodel | fmap_lfm3 | lfm3 | fwd, labelModel, readD_lfm3 | RA_map | CHILD.lfm3.struct | ADMIT_D.lfm3 (admitted data), CHILD.lfm3.struct (subject), LABEL_TOOL (admitted tool) | none | restricted evidence |
| CHILD.lfm3.joint | fmap_lfm3 | lfm3 | fwd, interv, readD_lfm3 | RA_map | CHILD.lfm3.struct | ADMIT_D.lfm3 (admitted data), CHILD.lfm3.struct (subject) | none | restricted evidence |
| CHILD.lfm3.roletest | fmap_lfm3 | lfm3 | fwd, interv, readD_lfm3 | RA_map | CHILD.lfm3.struct | ADMIT_D.lfm3 (admitted data), CHILD.lfm3.struct (subject), CHILD_ROLE_HYP.lfm3 (atlas or floor) | none | restricted evidence |
| CHILD.lfm3.sites | fmap_lfm3 | lfm3 | fwd, interv, readD_lfm3 | RA_map | CHILD.lfm3.struct | ADMIT_D.lfm3 (admitted data), CHILD.lfm3.roleset (atlas or floor), CHILD.lfm3.struct (subject) | none | restricted evidence |
| CHILD.lfm3.struct | fmap_lfm3 | lfm3 | fwd, readD_lfm3 | RA_map | none | ADMIT_D.lfm3 (admitted data), X2_FILE.lfm3 (subject) | none | restricted evidence |
| CHILD.lfm3.wirecheck | fmap_lfm3 | lfm3 | fwd, interv, readD_lfm3 | RA_map | CHILD.lfm3.struct | ADMIT_D.lfm3 (admitted data), CHILD.lfm3.roleset (atlas or floor), CHILD.lfm3.struct (subject) | none | restricted evidence |
| CHILD.qwen.disc | dev | qwen | fwd, interv, readD | RA_map | CHILD.qwen.struct | ADMIT_D (admitted data), CHILD.qwen.struct (subject) | none | development evidence |
| CHILD.qwen.discmodel | dev | qwen | fwd, labelModel, readD | RA_map | CHILD.qwen.struct | ADMIT_D (admitted data), CHILD.qwen.struct (subject), LABEL_TOOL (admitted tool) | none | development evidence |
| CHILD.qwen.joint | dev | qwen | fwd, interv, readD | RA_map | CHILD.qwen.struct | ADMIT_D (admitted data), CHILD.qwen.struct (subject) | none | development evidence |
| CHILD.qwen.roletest | dev | qwen | fwd, interv, readD | RA_map | CHILD.qwen.struct | ADMIT_D (admitted data), CHILD.qwen.struct (subject), CHILD_ROLE_HYP.qwen (atlas or floor) | none | development evidence |
| CHILD.qwen.sites | dev | qwen | fwd, interv, readD | RA_map | CHILD.qwen.struct | ADMIT_D (admitted data), CHILD.qwen.roleset (atlas or floor), CHILD.qwen.struct (subject) | none | development evidence |
| CHILD.qwen.struct | dev | qwen | fwd, readD | RA_map | none | ADMIT_D (admitted data), X2_FILE (subject) | none | development evidence |
| CHILD.qwen.wirecheck | dev | qwen | fwd, interv, readD | RA_map | CHILD.qwen.struct | ADMIT_D (admitted data), CHILD.qwen.roleset (atlas or floor), CHILD.qwen.struct (subject) | none | development evidence |
| CHILD.relboole.disc | dev | qwen, boole | fwd, interv, readD | RA_map | CHILD.relboole.struct | ADMIT_D (admitted data), CHILD.relboole.struct (subject) | none | development evidence |
| CHILD.relboole.discmodel | dev | qwen, boole | fwd, labelModel, readD | RA_map | CHILD.relboole.struct | ADMIT_D (admitted data), CHILD.relboole.struct (subject), LABEL_TOOL (admitted tool) | none | development evidence |
| CHILD.relboole.joint | dev | qwen, boole | fwd, interv, readD | RA_map | CHILD.relboole.struct | ADMIT_D (admitted data), CHILD.relboole.struct (subject) | none | development evidence |
| CHILD.relboole.roletest | dev | qwen, boole | fwd, interv, readD | RA_map | CHILD.relboole.struct | ADMIT_D (admitted data), CHILD.relboole.struct (subject), CHILD_ROLE_HYP.relboole (atlas or floor) | none | development evidence |
| CHILD.relboole.sites | dev | qwen, boole | fwd, interv, readD | RA_map | CHILD.relboole.struct | ADMIT_D (admitted data), CHILD.relboole.roleset (atlas or floor), CHILD.relboole.struct (subject) | none | development evidence |
| CHILD.relboole.struct | dev | qwen, boole | fwd, readD | RA_map | none | ADMIT_D (admitted data), RELEASED_FILE.boole (subject) | none | development evidence |
| CHILD.relboole.wirecheck | dev | qwen, boole | fwd, interv, readD | RA_map | CHILD.relboole.struct | ADMIT_D (admitted data), CHILD.relboole.roleset (atlas or floor), CHILD.relboole.struct (subject) | none | development evidence |
| CHILD.relprism.disc | dev | qwen, prism | fwd, interv, readD | RA_map | CHILD.relprism.struct | ADMIT_D (admitted data), CHILD.relprism.struct (subject) | none | development evidence |
| CHILD.relprism.discmodel | dev | qwen, prism | fwd, labelModel, readD | RA_map | CHILD.relprism.struct | ADMIT_D (admitted data), CHILD.relprism.struct (subject), LABEL_TOOL (admitted tool) | none | development evidence |
| CHILD.relprism.joint | dev | qwen, prism | fwd, interv, readD | RA_map | CHILD.relprism.struct | ADMIT_D (admitted data), CHILD.relprism.struct (subject) | none | development evidence |
| CHILD.relprism.roletest | dev | qwen, prism | fwd, interv, readD | RA_map | CHILD.relprism.struct | ADMIT_D (admitted data), CHILD.relprism.struct (subject), CHILD_ROLE_HYP.relprism (atlas or floor) | none | development evidence |
| CHILD.relprism.sites | dev | qwen, prism | fwd, interv, readD | RA_map | CHILD.relprism.struct | ADMIT_D (admitted data), CHILD.relprism.roleset (atlas or floor), CHILD.relprism.struct (subject) | none | development evidence |
| CHILD.relprism.struct | dev | qwen, prism | fwd, readD | RA_map | none | ADMIT_D (admitted data), RELEASED_FILE.prism (subject) | none | development evidence |
| CHILD.relprism.wirecheck | dev | qwen, prism | fwd, interv, readD | RA_map | CHILD.relprism.struct | ADMIT_D (admitted data), CHILD.relprism.roleset (atlas or floor), CHILD.relprism.struct (subject) | none | development evidence |
| ENG_PIN | dev | lfm2 | fwdFix | RA_ref | none | FIXTURE (admitted data), LFM2-350M engineering checkpoint (subject) | none | development evidence |
| H_CONFIRM.lfm2 | H | lfm2 | scoreH_lfm2 | RA_eval | none | CLAIM_CAND.lfm2 (subject) | none | restricted evidence |
| H_CONFIRM.lfm3 | H | lfm3 | scoreH_lfm3 | RA_eval | none | CLAIM_CAND.lfm3 (subject) | none | restricted evidence |
| H_CONFIRM.qwen | H | qwen | scoreH_qwen | RA_eval | none | CLAIM_CAND.qwen (subject) | none | restricted evidence |
| H_SCREEN.lfm2 | steward_priv | lfm2 | embed | RA_data | none | H_AUTHOR.lfm2 (subject), screen embedding model (admitted tool) | none | steward record |
| H_SCREEN.lfm3 | steward_priv | lfm3 | embed | RA_data | none | H_AUTHOR.lfm3 (subject), screen embedding model (admitted tool) | none | steward record |
| H_SCREEN.qwen | steward_priv | qwen | embed | RA_data | none | H_AUTHOR.qwen (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.a47 | steward_priv | qwen, formula | embed | RA_data | none | ONGEN.a47 (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.conf | steward_priv | qwen, formula | embed | RA_data | none | ONGEN.conf (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.early | steward_priv | qwen, prism | embed | RA_data | none | ONGEN.early (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.late | steward_priv | qwen, prism | embed | RA_data | none | ONGEN.late (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.lfm2 | steward_priv | lfm2, formula | embed | RA_data | none | ONGEN.lfm2 (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.lfm3 | steward_priv | lfm3, formula | embed | RA_data | none | ONGEN.lfm3 (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.race | steward_priv | qwen, formula | embed | RA_data | none | ONGEN.race (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.recconf.prism | steward_priv | qwen, prism | embed | RA_data | none | ONGEN.recconf.prism (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.repfresh.T4 | steward_priv | qwen, formula | embed | RA_data | none | ONGEN.repfresh.T4 (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.repfresh.T5a | steward_priv | lfm2, formula | embed | RA_data | none | ONGEN.repfresh.T5a (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.repfresh.T5b | steward_priv | lfm3, formula | embed | RA_data | none | ONGEN.repfresh.T5b (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.repfresh.T8 | steward_priv | qwen, formula | embed | RA_data | none | ONGEN.repfresh.T8 (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.repreplay.T4 | steward_priv | qwen, formula | embed | RA_data | none | ONGEN.repreplay.T4 (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.repreplay.T5a | steward_priv | lfm2, formula | embed | RA_data | none | ONGEN.repreplay.T5a (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.repreplay.T5b | steward_priv | lfm3, formula | embed | RA_data | none | ONGEN.repreplay.T5b (subject), screen embedding model (admitted tool) | none | steward record |
| ONDESC.repreplay.T8 | steward_priv | qwen, formula | embed | RA_data | none | ONGEN.repreplay.T8 (subject), screen embedding model (admitted tool) | none | steward record |
| ONGEN.a47 | dev | qwen, formula | genStudent | RA_race | none | ADMIT_PROMPTS (admitted data), CKPT.a47 (subject) | none | development evidence |
| ONGEN.conf | dev | qwen, formula | genStudent | RA_race | none | ADMIT_PROMPTS (admitted data), CKPT.conf (subject) | none | development evidence |
| ONGEN.early | dev | qwen, prism | genStudent | RA_recovery | none | ADMIT_PROMPTS (admitted data), CKPT.early (subject) | none | development evidence |
| ONGEN.late | dev | qwen, prism | genStudent | RA_recovery | none | ADMIT_PROMPTS (admitted data), CKPT.late (subject) | none | development evidence |
| ONGEN.lfm2 | dev | lfm2, formula | genStudent | RA_transfer | none | ADMIT_PROMPTS.lfm2 (admitted data), CKPT.lfm2 (subject) | none | development evidence |
| ONGEN.lfm3 | dev | lfm3, formula | genStudent | RA_transfer | none | ADMIT_PROMPTS.lfm3 (admitted data), CKPT.lfm3 (subject) | none | development evidence |
| ONGEN.race | dev | qwen, formula | genStudent | RA_race | none | ADMIT_PROMPTS (admitted data), CKPT.race (subject) | none | development evidence |
| ONGEN.recconf.prism | dev | qwen, prism | genStudent | RA_recovery | none | ADMIT_PROMPTS (admitted data), CKPT.recconf.prism (subject) | none | development evidence |
| ONGEN.repfresh.T4 | replicator | qwen, formula | genStudent | RA_repl | none | ADMIT_PROMPTS (admitted data), CKPT.repfresh.T4 (subject) | none | restricted replica evidence |
| ONGEN.repfresh.T5a | replicator | lfm2, formula | genStudent | RA_repl | none | ADMIT_PROMPTS.lfm2 (admitted data), CKPT.repfresh.T5a (subject) | none | restricted replica evidence |
| ONGEN.repfresh.T5b | replicator | lfm3, formula | genStudent | RA_repl | none | ADMIT_PROMPTS.lfm3 (admitted data), CKPT.repfresh.T5b (subject) | none | restricted replica evidence |
| ONGEN.repfresh.T8 | replicator | qwen, formula | genStudent | RA_repl | none | ADMIT_PROMPTS (admitted data), CKPT.repfresh.T8 (subject) | none | restricted replica evidence |
| ONGEN.repreplay.T4 | replicator | qwen, formula | genStudent | RA_repl | none | ADMIT_PROMPTS (admitted data), CKPT.repreplay.T4 (subject) | none | restricted replica evidence |
| ONGEN.repreplay.T5a | replicator | lfm2, formula | genStudent | RA_repl | none | ADMIT_PROMPTS.lfm2 (admitted data), CKPT.repreplay.T5a (subject) | none | restricted replica evidence |
| ONGEN.repreplay.T5b | replicator | lfm3, formula | genStudent | RA_repl | none | ADMIT_PROMPTS.lfm3 (admitted data), CKPT.repreplay.T5b (subject) | none | restricted replica evidence |
| ONGEN.repreplay.T8 | replicator | qwen, formula | genStudent | RA_repl | none | ADMIT_PROMPTS (admitted data), CKPT.repreplay.T8 (subject) | none | restricted replica evidence |
| PROXY_PIN | dev | shared | fwdFix | RA_ref | none | FIXTURE (admitted data), SmolLM2-135M proxy checkpoint (subject) | none | development evidence |
| SCREEN | steward_priv | shared | embed | RA_data | none | candidate source batch (candidate data), screen embedding model (admitted tool) | none | steward record |
| T2score.cov | evaluator | qwen, formula | score | RA_eval | none | A4.1cov (subject) | none | restricted evidence |
| T2score.rtn | evaluator | qwen, formula | score | RA_eval | none | RTN (subject) | none | restricted evidence |
| T6_CMP | evaluator | qwen | score | RA_eval | none | T6_LOCK.qwen (subject) | none | restricted evidence |
| T6_CMP.lfm2 | evaluator | lfm2 | score_lfm2 | RA_eval | none | T6_LOCK.lfm2 (subject) | none | restricted evidence |
| T6_CMP.lfm3 | evaluator | lfm3 | score_lfm3 | RA_eval | none | T6_LOCK.lfm3 (subject) | none | restricted evidence |
| T6_PREFLIGHT.lfm2 | dev | lfm2 | fwdFix | RA_ref | none | FIXTURE (admitted data), T6_PREP.lfm2 (subject) | none | development evidence |
| T6_PREFLIGHT.lfm3 | dev | lfm3 | fwdFix | RA_ref | none | FIXTURE (admitted data), T6_PREP.lfm3 (subject) | none | development evidence |
| T6_PREFLIGHT.qwen | dev | qwen | fwdFix | RA_ref | none | FIXTURE (admitted data), T6_PREP.qwen (subject) | none | development evidence |
| VA_DESC | steward_priv | shared | embed | RA_data | none | VA_GEN (subject), screen embedding model (admitted tool) | none | steward record |
| VA_DESC.lfm2 | steward_priv | lfm2 | embed | RA_data | none | VA_GEN (subject), screen embedding model (admitted tool) | none | steward record |
| VA_DESC.lfm3 | steward_priv | lfm3 | embed | RA_data | none | VA_GEN (subject), screen embedding model (admitted tool) | none | steward record |

### 2A. Nonblocking mapping observation ports

Resolve the exact available compatible evidence once at dispatch, never as a prerequisite. The manifest may be empty; its members and actual reads are recorded. B13freeze observes only a scoped status receipt (PENDING when absent), never measurement bytes. See map-track B8 and B13.

| Reader | Producer | Certificate | Access |
|---|---|---|---|
| B13freeze | B4p | status_receipt | status-only |
| B8.first | B4p | parent_measurement_qwen | evidence |
| B8.first | B7cov | wiring_coverage_qwen | evidence |
| B8.first | B7sem | semantic_wiring_qwen | evidence |
| B8.site | B4p | parent_measurement_qwen | evidence |
| B8.site | B7cov | wiring_coverage_qwen | evidence |
| B8.site | B7sem | semantic_wiring_qwen | evidence |

## 3. Composite subjects and objective profiles

A composite subject is a frozen, admitted or locked artifact that resolves to exact model identities. Each constituent group states how it binds: all (every member), one of (exactly one member of the explicit alternative set, the one registered for that instance), selected set (the members one selector version actually compared; an unrun optional candidate is not a constituent) or registry (the exact admitted entries the registry selects, filtered by family). The gate resolves the declared required constituents, never the union of all possible producers, and verifies each one's identity, lineage and purpose before the task runs. An entry that is neither a node nor a composite is an inventory model identity, valid only for its registered family and purpose (`inventory.md`, sections 1A, 4 and 8).

| Composite | Binds |
|---|---|
| A2.4adm | all of A2.4 |
| B13.lfm2.lock | all of A5.lfm2.pin |
| B13.lfm2.struct | all of A5.lfm2.pin |
| B13.lfm3.lock | all of A5.lfm3.pin |
| B13.lfm3.struct | all of A5.lfm3.pin |
| CHILD.lfm2.struct | all of A5.lfm2.pin, X2_FILE.lfm2 |
| CHILD.lfm3.struct | all of A5.lfm3.pin, X2_FILE.lfm3 |
| CHILD.qwen.struct | all of A1.1, X2_FILE |
| CHILD.relboole.struct | all of A1.1, RELEASED_FILE.boole |
| CHILD.relprism.struct | all of A1.1, RELEASED_FILE.prism |
| CLAIM_CAND.lfm2 | all of A5.lfm2.conv, A5.lfm2.pin |
| CLAIM_CAND.lfm3 | all of A5.lfm3.conv, A5.lfm3.pin |
| CLAIM_CAND.qwen | all of A1.1; one of A3.confirm.boole, A3.confirm.prism, A4.5train |
| F0 | all of A1.1 |
| F0parent | all of A1.1 |
| F0rel.boole | all of A1.1, A1.2import.boole |
| F0rel.prism | all of A1.1, A1.2import.prism |
| F0tern | all of A1.2import.tern |
| FAM_LOCK.lfm2 | all of A5.lfm2.pin |
| FAM_LOCK.lfm3 | all of A5.lfm3.pin |
| PARENT_ARCHIVE.lfm2 | all of A5.lfm2.pin |
| PARENT_ARCHIVE.lfm3 | all of A5.lfm3.pin |
| PARENT_ARCHIVE.qwen | all of A1.1 |
| SELECTED_SET | the selected set of A4.4arm0, A4.4armN, A4.4armRaw |
| T6_LOCK.lfm2 | all of T6_PREP.lfm2 |
| T6_LOCK.lfm3 | all of T6_PREP.lfm3 |
| T6_LOCK.qwen | all of T6_PREP.qwen |
| T6_REG | the registry registered T6 comparator checkpoints |
| X5 | all of A1.1, X2_FILE |
| X5.lfm2 | all of A5.lfm2.pin, X2_FILE.lfm2 |
| X5.lfm3 | all of A5.lfm3.pin, X2_FILE.lfm3 |
| X5.relboole | all of A1.1, A1.2import.boole |
| X5.relprism | all of A1.1, A1.2import.prism |

Each training template's approved objective profiles (`workflow.py`, TEMPLATE_PROFILES; the first is the scenario default). Its component ports are exactly their union and its mandatory ports exactly their intersection.

| Template | Approved profiles |
|---|---|
| A3.1 | kl, teacher_answer_ce |
| A3.2 | kl, kl_raw |
| A3.3early | onpol |
| A3.3early.fixed | kl |
| A3.3late | onpol |
| A3.3late.fixed | kl |
| A3.4 | kl, teacher_answer_ce |
| A3.4b | kl, kl_raw |
| A3.confirm.boole | kl, teacher_answer_ce, kl_raw |
| A3.confirm.prism | kl, teacher_answer_ce, kl_raw, onpol |
| A4.1Lr.cov | kl |
| A4.1Lr.rtn | kl |
| A4.4arm0 | kl, verified_ce, kl_verified, teacher_answer_ce, kl_raw |
| A4.4armN | kl, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol, raw |
| A4.4armRaw | raw |
| A4.4armReduced | raw |
| A4.4pilot | kl |
| A4.5train | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |
| A4.6 | kl |
| A4.6einit | kl |
| A4.7 | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |
| A4.startP6 | kl |
| A5.lfm2.conv | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |
| A5.lfm3.conv | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |
| A6.fresh.T4 | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |
| A6.fresh.T5a | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |
| A6.fresh.T5b | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |
| A6.fresh.T8 | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |
| A6.replay.T4 | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |
| A6.replay.T5a | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |
| A6.replay.T5b | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |
| A6.replay.T8 | kl, raw, verified_ce, kl_verified, teacher_answer_ce, kl_raw, onpol |

A complete recipe is the ordered tuple of its stage profiles. A continuation stage starts from the exact passed checkpoint of one named predecessor, and its recipe is that predecessor's complete recipe followed by its own stage (`workflow.py`, CONTINUES). A confirmation runs exactly the complete recipe of the candidate its own selector chose (SELECTORS).

| Continuation | Predecessors |
|---|---|
| A3.2 | A3.1 |
| A3.3late | A3.2 |
| A3.3late.fixed | A3.2 |
| A3.4b | A3.4 |
| A4.4armN | A4.4arm0, A4.4armRaw, A4.4armN |

| Confirmation | Candidate: its selector |
|---|---|
| A3.confirm.boole | A3.4: A3.sel.boole; A3.4b: A3.sel.boole |
| A3.confirm.prism | A3.1: A3.sel.prism; A3.2: A3.sel.prism; A3.3early: A3.sel.prism; A3.3late: A3.sel.prism; A3.3early.fixed: A3.sel.prism; A3.3late.fixed: A3.sel.prism |
| A4.5train | A4.4arm0: A4.4; A4.4armN: A4.4; A4.4armRaw: A4.4; A4.4armReduced: A4.4rawsel; A4.6: A4.6sel; A4.6einit: A4.6sel; A4.7: A4.7sel |

Each recipe-key consumer runs exactly the recipe of the issued record its reviewed binding names (`catalogue.py`, RECIPE_BINDINGS), whatever the profile tuples hold.

| Consumer | Issued record it reproduces |
|---|---|
| A5.lfm2.conv | F2 |
| A5.lfm3.conv | F2 |
| A6.fresh.T4 | T4 |
| A6.fresh.T5a | A5.lfm2.conv |
| A6.fresh.T5b | A5.lfm3.conv |
| A6.fresh.T8 | T8 |
| A6.replay.T4 | T4 |
| A6.replay.T5a | A5.lfm2.conv |
| A6.replay.T5b | A5.lfm3.conv |
| A6.replay.T8 | T8 |
