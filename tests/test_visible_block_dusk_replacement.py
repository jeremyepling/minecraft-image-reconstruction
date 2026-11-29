"""Exercise rekeying, interrupted activation, and verification-before-delete."""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from engine.atlas import digest
from training.front_labels import FILES, read
from training.visible_block_dusk_replacement import ARCHIVE, activate, cleanup, derive, verify_plan
from training.visible_block_lighting_continuation import ARCHIVE as FIRST, prepare
from training.visible_block_native import write
from training.visible_block_recipes import CLOCK


def pair(prefix, second, split):
    return [dict(id=f"{prefix}-{light}", lighting=light, clock_ticks=CLOCK[light],
                 parent_id=f"{prefix}-noon", split=split, layout=prefix, palette=0,
                 member=0, angle="left", angle_deg=12) for light in ("noon",second)]


def staged_v1(root):
    historical = pair("one","dusk","train")+pair("two","dusk","validation")
    pending = pair("new","dusk","test")
    base = dict(batches=[historical,pending],suite="full",frame_count=6,layout_count=3,
                client_sha256="test-client",profile="test-profile")
    (root/FIRST).mkdir()
    write(root/FIRST/"plan-original.json",base)
    pins = {}
    for view in historical:
        folder = root/"frames"/view["id"]
        folder.mkdir(parents=True)
        for file in FILES:
            (folder/file).write_bytes(f"{view['id']}-{file}".encode())
        write(folder/"frame.json",dict(view,client_sha256=base["client_sha256"],profile=base["profile"],
            framing={"accepted":True}, files={file:digest(folder/file) for file in FILES}))
        pins[view["id"]] = digest(folder/"frame.json")
    effective,_ = prepare(root,base,pins)
    write(root/"report.json",dict(plan_sha256=digest(root/"plan.json"),captured_frames=4,
        captured_by_split={"train":2,"validation":2},failed_frames={},active_attempts=[]))
    return effective, pins


class DuskReplacementTest(unittest.TestCase):
    def test_interrupted_activation_resumes_exact_frame_moves(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            base,pins = staged_v1(root)
            current_bytes = (root/"plan.json").read_bytes()
            rename = Path.rename
            def once(source, target):
                if source.name == "two-dusk":
                    raise RuntimeError("interrupted")
                return rename(source,target)
            with patch.object(Path,"rename",once):
                with self.assertRaisesRegex(RuntimeError,"interrupted"):
                    activate(root,2)
            archive = root/ARCHIVE
            self.assertTrue((archive/"recovery"/"one-dusk"/"rgb.png").is_file())
            info = activate(root,2)
            self.assertEqual(info,activate(root,2))
            self.assertEqual((archive/"plan-before-replacement.json").read_bytes(),current_bytes)
            active = read(root/"plan.json")
            verified = verify_plan(root,active)
            self.assertEqual(verified,{fid:d for fid,d in pins.items() if fid.endswith("-noon")})
            self.assertEqual(read(archive/"id-mapping.json"),{"one-dusk":"one-afternoon","two-dusk":"two-afternoon"})
            self.assertEqual([v["parent_id"] for v in active["batches"][0]],["one-noon"]*2+["two-noon"]*2)
            self.assertEqual(active["batches"][1],base["batches"][1])
            self.assertEqual(Counter(v["split"] for b in active["batches"] for v in b),
                             Counter(v["split"] for b in base["batches"] for v in b))

    def test_cleanup_waits_for_all_pair_comparisons_and_can_resume(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            staged_v1(root)
            activate(root,2)
            archive = root/ARCHIVE
            plan_sha = digest(root/"plan.json")
            audit = root/"audit-final.json"
            for view in (v for b in read(root/"plan.json")["batches"] for v in b if not v["id"].endswith("-noon")):
                folder = root/"frames"/view["id"]
                folder.mkdir()
                write(folder/"frame.json",view)
            splits = {"train":2,"validation":2,"test":2}
            write(root/"report.json",dict(plan_sha256=plan_sha,captured_frames=6,pending_frames=0,
                                        failed_frames={},active_attempts=[],captured_by_split=splits))
            write(audit,dict(plan_sha256=plan_sha,valid_frames=6,failed={},by_split=splits))
            def compare(_plan, candidate, _old, view, _source):
                return dict(new_id=view["id"],split=view["split"],receipt_sha256=digest(candidate/"frame.json"))
            with patch("training.visible_block_dusk_replacement.compare_frame",side_effect=ValueError("bad RGB")):
                with self.assertRaisesRegex(ValueError,"bad RGB"):
                    cleanup(root,audit)
            self.assertTrue(all((archive/"recovery"/fid/"rgb.png").exists() for fid in ("one-dusk","two-dusk")))
            with patch("training.visible_block_dusk_replacement.compare_frame",side_effect=compare):
                proof = cleanup(root,audit)
            self.assertEqual(proof["deleted_dusk_payloads"],2)
            self.assertEqual(proof,cleanup(root,audit))
            self.assertTrue((root/"frames"/"one-noon"/"rgb.png").is_file())
            self.assertEqual(list((archive/"recovery").iterdir()),[])

    def test_replacement_rejects_duplicate_existing_afternoon(self):
        base = {"batches":[pair("v","dusk","train")+[pair("v","afternoon","train")[1]]]}
        with self.assertRaisesRegex(ValueError,"collide"):
            derive(base,{"v-noon":"pin"},"before","pins","dusk")


if __name__ == "__main__":
    unittest.main()
