"""Freeze balance and enforce the old 30-epoch sample budget on a larger weight vector."""
import unittest

try:
    from training.visible_block_larger_pilot import BudgetedSampling, choose
except ModuleNotFoundError as error:
    if error.name not in ("cv2","onnxruntime"):
        raise
    raise unittest.SkipTest(str(error)) from error

from collections import Counter
import numpy as np


class LargerPilotTests(unittest.TestCase):
    def test_balanced_freeze_keeps_every_original_photo(self):
        available=[]
        original=[]
        for family in range(32):
            group=[]
            for i in range(30):
                key=f"f{family}-{i}"
                group.append(dict(id=key,family=str(family),archetype=str(family//4),layout=f"{family}-{i//2}",
                    member=i%2,pair_kind="cube-decorated",palette_id="stone",angle="left",lighting="noon"))
            available.extend(group)
            original.extend(view["id"] for view in group[:4+(family%2)])
        chosen=choose(available,original,set(original))
        self.assertEqual([v["id"] for v in chosen[:144]],original)
        self.assertEqual(len({v["id"] for v in chosen}),576)
        self.assertEqual(set(Counter((v["family"],v["member"]) for v in chosen).values()),{9})
        self.assertEqual(chosen,choose(list(reversed(available)),original,set(original)))
        for view in available:
            if view["family"]=="0":
                view["pair_kind"]="cube-cube"
        adjusted=choose(available,original,set(original))
        decor=Counter(v["family"] for v in adjusted if v["pair_kind"]=="cube-decorated" and v["member"]==1)
        self.assertEqual([decor[str(i)] for i in range(4)],[0,12,12,12])

    def test_matched_sampler_passes_all_weights_and_counts_used_rows(self):
        class Device:
            def multinomial(self,weights,number,*,replacement):
                self.weights=weights.tolist()
                return np.array([3,3,2][:number])
        device=Device()
        sampling=BudgetedSampling(device,[0,1,2,3],3)
        sampling.multinomial(np.array([1,2,3,4]),4,replacement=True)
        self.assertEqual(device.weights,[1,2,3,4])
        self.assertEqual(sampling.epochs,1)
        self.assertEqual(sampling.usage,{3:2,2:1})
        with self.assertRaises(ValueError):
            sampling.multinomial(np.array([1,2]),2,replacement=True)
