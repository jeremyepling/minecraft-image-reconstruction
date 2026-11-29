"""Start the audited larger fit only after the native capture runner has joined its private clients."""
import argparse
from contextlib import ExitStack
from pathlib import Path
from time import sleep

from benchmark.expanded_baseline import digest, read, save
from runtime.mode import mark_image_only
from training.visible_block_capture import writer_lock


def auxiliary_exit(root):
    launch,done=read(root/"launch.json"),read(root/"exit.json")
    if not done["joined"] or done["full_plan_sha256"]!=launch["full_plan_sha256"]:
        raise ValueError("Auxiliary completion does not match its capture launch")
    launched={p.parent.name for p in (root/"batches").glob("*/process.json")}
    if launched!=set(done["attempts"]):
        raise ValueError("Auxiliary launch has a private client without a matched exit receipt")
    for name,expected in done["attempts"].items():
        result=root/"batches"/name/"result.json"
        if digest(result)!=expected or not isinstance(read(result)["exit_code"],int):
            raise ValueError(f"Unverified auxiliary runtime exit: {name}")
    return dict(launch_sha256=digest(root/"launch.json"),exit_sha256=digest(root/"exit.json"),
                exclusive_writer_lock=True,joined=True,attempts=done["attempts"])


def train_when_ready(data,aux_root=None):
    from training.visible_block_larger_pilot import compare_native, fit
    from training.visible_block_reader_pilot import export
    from types import SimpleNamespace

    capture=data/"full"
    out=data/"pilot-larger-v1"
    audit=out/"packed-audit.json"
    marker=out/"work-status.json"
    observed=set()
    save(marker,dict(stage="waiting_for_audited_pack_and_native_exit"))
    while True:
        status=read(capture/"report.json")
        observed.update(status["active_attempts"])
        if (not audit.is_file() or status["active_attempts"]
                or (aux_root is not None and not (aux_root/"exit.json").is_file())):
            sleep(10)
            continue
        proof=read(audit)
        if not proof["passed"] or proof["frames"]!={"train":576,"validation":48}:
            raise ValueError("Larger source cohort failed its packing audit")
        # writer_lock is an advisory byte-range lock; the writer.lock file itself persists after a run.
        locks=ExitStack()
        try:
            locks.enter_context(writer_lock(capture))
            if aux_root is not None:
                locks.enter_context(writer_lock(aux_root))
        except RuntimeError:
            locks.close()
            sleep(5)
            continue
        try:
            current=read(capture/"report.json")
            if current["active_attempts"]:
                raise RuntimeError("Unexpected live attempt after acquiring exclusive native-writer lock")
            attempts={}
            for name in sorted(observed):
                folder=capture/"batches"/name
                # The capture runner writes result.json only after Popen.wait() and releases its writer lock last.
                result=read(folder/"result.json")
                if not isinstance(result.get("exit_code"),int):
                    raise RuntimeError(f"Private native runtime has no verified exit: {name}")
                attempts[name]=dict(exit_code=result["exit_code"],runtime_pid=read(folder/"process.json")["runtime_pid"],
                                    result_sha256=digest(folder/"result.json"))
            if not observed and current["pending_frames"]:
                raise RuntimeError("No private client exits observed; coordinator should start fit after checking native exit")
            sidecar=auxiliary_exit(aux_root) if aux_root is not None else None
            save(out/"native-exit.json",dict(exclusive_writer_lock=True,active_attempts=current["active_attempts"],
                captured_frames=current["captured_frames"],pending_frames=current["pending_frames"],
                observed_private_runtime_exits=attempts,auxiliary=sidecar,audit_sha256=digest(audit)))
            save(marker,dict(stage="fitting",pack_audit_sha256=digest(audit)))
            fit(data)
            save(marker,dict(stage="exporting_validation_proposals"))
            export(SimpleNamespace(model=out/"fit",baseline=data/"pilot-source-v2/validation",out=out/"fit/proposals"))
            files=sorted((out/"fit/proposals").glob("epoch-*/gate-*.json"))
            if len(files)!=10:
                raise RuntimeError("Expected five validation gate exports for each shortlisted checkpoint")
            save(out/"proposals-ready.json",dict(shortlist_sha256=digest(out/"fit/shortlist.json"),
                validation_sha256=digest(data/"pilot-source-v2/validation/fixtures.json"),
                files={p.relative_to(out).as_posix():digest(p) for p in files}))
            save(marker,dict(stage="paired_native_metrics",proposals_ready=True))
            compare_native(data)
            save(marker,dict(stage="ready_for_decoded_comparison",proposals_ready=True,
                             native_paired_sha256=digest(out/"native-paired.json")))
            return
        finally:
            locks.close()


if __name__=="__main__":
    mark_image_only()
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data",type=Path,required=True)
    parser.add_argument("--aux-root",type=Path,help="Require explicit joined receipts and exclusive lock for this capture sidecar")
    args=parser.parse_args()
    train_when_ready(args.data,args.aux_root)
