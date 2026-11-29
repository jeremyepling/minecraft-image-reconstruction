"""Leave the calibrated split and joins in place and set only their signed gaps to zero."""

from concurrent.futures import ProcessPoolExecutor
from functools import partial
from unittest.mock import patch
import argparse

from benchmark.expanded_baseline import read, save
from benchmark import floating_plane_split_export as export
from benchmark import floating_plane_change_evidence as evidence
from benchmark.floating_depth_split_transfer import OUT, fields, cases, ARCHIVED_SOURCE_INPUTS
from benchmark.mask_blocks import decoded_pack


def zero_connection(normal,kept,levels,mode):
    assert mode=='source depth'
    return normal(kept,{key:tuple(v[:2])+(0,) for key,v in levels.items()},mode)


def test(job):
    cohort,entry=job
    folder=OUT/entry['id']
    row=read(folder/'local-signed/score.json')
    found=(row.get('accepted') or {}).get('offsets',{}).get('integers',{})
    if not row.get('modified') or not any(found.values()):
        return dict(id=entry['id'],cohort=cohort,active=False,signed=row,zero=row)
    export.OUT=evidence.OUT=OUT
    export.da3=fields
    export.source_inputs=ARCHIVED_SOURCE_INPUTS
    if cohort in ('shapes','native','native-extra'):
        from benchmark.floating_depth_split_shapes import inputs
        export.source_inputs=inputs
    arm='local-ablation-signed'
    with patch.object(export,'assemble_arm',partial(export.assemble_arm, selected_orientation=True)), \
         patch.object(export,'connect',partial(zero_connection,export.connect)):
        export.run((cohort,entry,arm))
    zero=read(folder/arm/'score.json')
    assert zero['accepted']==row['accepted']
    assert zero['option_sha256']==row['option_sha256']
    evidence.compare(entry,['local-signed'],before_arm=arm,filename='offset-bypass-provenance.json')
    paired=read(folder/'offset-bypass-provenance.json')['local-signed']
    return dict(id=entry['id'],cohort=cohort,active=True,integers=found,
                decoded_positions_or_ids_changed=decoded_pack(folder/'local-signed/export/reconstruction.zip')!=
                    decoded_pack(folder/arm/'export/reconstruction.zip'),signed=row,zero=zero,paired=paired)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('group',choices=('v1','afternoon','shapes','native','native-extra'))
    p.add_argument('--workers',type=int,default=4)
    cfg=p.parse_args()
    jobs=cases(cfg.group=='afternoon',cfg.group=='shapes',cfg.group if cfg.group.startswith('native') else None)
    with ProcessPoolExecutor(cfg.workers) as workers:
        rows=list(workers.map(test,jobs))
    save(OUT/(cfg.group+'-offsets.json.gz'),rows)
