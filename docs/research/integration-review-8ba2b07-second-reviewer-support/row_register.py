"""Produce row-by-row register of actual declarations. Source/decision annotations are independent
manual judgments for commit 8ba2b07; comparisons with literal catalogue are checked."""
import runpy,sys,csv,pathlib
w=runpy.run_path(str(pathlib.Path(sys.argv[1])/'docs/plans/workflow.py'))
cat=w['CAT']; out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
out.writerow(['table','row','declared membership or binding','governing plan source','review verdict','explanation'])
csrc={
 'A2.4adm':('conversion-track.md:382-384','Exact admitted Boole projected file, not original comparator.'),
 'F0':('conversion-track.md:312-317','Parent checkpoint is sole model subject; protocol/codec are separate assets.'),
 'F0rel.prism':('conversion-track.md:312,317','Parent plus exact imported PrismML baseline.'),
 'F0rel.boole':('conversion-track.md:312,317','Parent plus exact imported Boole baseline.'),
 'PARENT_ARCHIVE.qwen':('map-track.md:411-412','Canonical parent, not any converted file.'),
 'X5':('map-track.md:411-412; shared-rules.md:160','Qwen parent and one exact strict artifact carried by X2_FILE; not all producer candidates.'),
 'X5.relprism':('map-track.md:411; shared-rules.md:160','Parent and precise imported PrismML file, not a strict claim.'),
 'X5.relboole':('map-track.md:411; shared-rules.md:160','Parent and precise imported Boole file, not a strict claim.'),
 'CLAIM_CAND.qwen':('shared-rules.md:136; conversion-track.md:55','Exact reference and exactly one registered formula or recovery confirmation.'),
 'CHILD.qwen.struct':('map-track.md:441-444','Exact parent and strict Qwen child.'),
 'CHILD.relprism.struct':('map-track.md:441-444','Exact parent and released PrismML child.'),
 'CHILD.relboole.struct':('map-track.md:441-444','Exact parent and released Boole child.'),
 'SELECTED_SET':('conversion-track.md:550,561','Frozen actual compared set selected from race stages, not unconditional union; per-instance coverage required.'),
 'T6_REG':('conversion-track.md:43','Finite preregistered public comparator registry, not arbitrary singleton.'),
}
for f in ('lfm2','lfm3'):
 csrc['B13.'+f+'.lock']=('map-track.md:486-487','Pinned '+f+' parent is subject of sealed family audit lock.')
 csrc['B13.'+f+'.struct']=('map-track.md:486','Pinned '+f+' parent is subject of exact family reconstruction and floor.')
 csrc['FAM_LOCK.'+f]=('conversion-track.md:617-633','Same pinned family parent; protocol and governance assets separate.')
 csrc['PARENT_ARCHIVE.'+f]=('map-track.md:411-412,487','Own family parent archive, not Qwen or other LFM.')
 csrc['CHILD.'+f+'.struct']=('map-track.md:441-444','Own family parent plus own exact child file.')
 csrc['X5.'+f]=('map-track.md:411; shared-rules.md:160','Own family pinned parent plus one scored exact child.')
 csrc['CLAIM_CAND.'+f]=('shared-rules.md:136; conversion-track.md:633','Own family reference plus its transfer candidate.')
assert set(csrc)==set(w['COMPOSITE_FORMS'])
for k,g in w['COMPOSITE_FORMS'].items():
 assert tuple((m,set(s)) for m,s in cat['COMPOSITES'][k])==g
 out.writerow(['COMPOSITE_FORMS',k,repr([(m,sorted(s)) for m,s in g]),csrc[k][0],'accept actual row',csrc[k][1]])
ssrc={
 'A1.4':('conversion-track.md:254,269','Parent plus exact pilot pair.'),
 'A2.3':('conversion-track.md:370','PrismML, parent and RTN control.'),
 'A2.3.boole':('conversion-track.md:370','Boole, parent and RTN control.'),
 'A2.3pre':('conversion-track.md:370','PrismML, parent and non-R fixture.'),
 'A2.3pre.boole':('conversion-track.md:370','Boole, parent and non-R fixture.'),
 'B4d':('map-track.md:284-291; conversion-track.md:370','PrismML, parent and RTN control.'),
 'B4d.boole':('map-track.md:284-291; conversion-track.md:370','Boole, parent and RTN control.'),
 'A4.1Lf.rtn':('conversion-track.md:448,455','RTN and matching parent for forward repair probes.'),
 'A4.1Lf.cov':('conversion-track.md:448,455','Covariance floor and matching parent.'),
 'A2.4':('conversion-track.md:378-384','Boole and its parent for tied projection.'),
 'A2.4swap':('conversion-track.md:380-384','PrismML and parent for bidirectional swaps.'),
 'B2.screen':('map-track.md:245','Embedding screening model plus actual candidate documents.'),
 'F0rel.prism':csrc['F0rel.prism'],
 'F0rel.boole':csrc['F0rel.boole'],
 'A4.4audit':('conversion-track.md:550,561','Exact compared set as released to reserve auditor.'),
}
for f in ('qwen','lfm2','lfm3'):
 ssrc['H_SCREEN.'+f]=('shared-rules.md:136','Independent '+f+' author panel and embedding screen, not only screening model.')
 ssrc['H_CONFIRM.'+f]=('shared-rules.md:136','Exact '+f+' frozen candidate/reference comparison bound by claim.')
 ssrc['CHILD.'+f+'.struct']=('map-track.md:441-444','Direct actual child file; parent relation is in independently checked composite.')
for a in ('prism','boole'):
 ssrc['CHILD.rel'+a+'.struct']=('map-track.md:441-444','Direct actual released '+a+' file, preflight is not a subject.')
assert set(ssrc)==set(w['COMPARISON_SUBJECTS'])
for k,g in w['COMPARISON_SUBJECTS'].items():
 s=set(cat['TASK_ASSETS'][k][0]) if k in cat['TASK_ASSETS'] else {x for _,ss in cat['COMPOSITES'][k] for x in ss}
 assert g<=s
 out.writerow(['COMPARISON_SUBJECTS',k,repr(sorted(g)),ssrc[k][0],'accept actual row',ssrc[k][1]])
for k,v in w['RECIPE_KEYS'].items():
 assert cat['RECIPE_BINDINGS'][k]==v
 if k.startswith('A5.'):
  assert v=='F2'
  source='conversion-track.md:55,633; shared-rules.md:329'
  why='First qualifying freeze, same once for both target families.'
 else:
  target=k.rsplit('.',1)[1]
  assert v=={'T4':'T4','T8':'T8','T5a':'A5.lfm2.conv','T5b':'A5.lfm3.conv'}[target]
  source='conversion-track.md:637; shared-rules.md:66-67'
  why='Replay or fresh replication of its own claim and family; actual immutable award identity at production gate.'
 out.writerow(['RECIPE_BINDINGS',k,v,source,'accept actual row',why])
