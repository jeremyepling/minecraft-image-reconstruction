"""Compare agreement among three saved ruler selectors with a reference chooser."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

from benchmark.expanded_baseline import read, save
from benchmark.typed_structures import pooled_scores


def options(replays):
    choices = {}
    first = replays[0][1]
    for label, row in replays:
        assert row["baseline"] == first["baseline"], row["case"]
        action = row["changes"]["network"]
        observed = row["paired"].get("network", {})
        score = row["candidate"]["network"]
        baseline = row["baseline"]
        identity = observed.get("same_decoded_pack") and (
            score["geometry"] == baseline["geometry"] and score["scores"] == baseline["scores"])
        if not action or identity:
            continue
        key = json.dumps(action, sort_keys=True)
        decision = row.get("source_retention", {}).get("network")
        assert decision is not None, (label, row["case"])
        if key in choices:
            earlier = choices[key]
            assert decision == earlier["retention"]
            assert score["geometry"] == earlier["score"]["geometry"]
            assert score["scores"] == earlier["score"]["scores"]
        offer = choices.setdefault(key, dict(support=[], score=score, retention=decision,
                                              action=action, paired=observed))
        offer["support"].append(label)
    return list(choices.values())


def strict_terms(score):
    geom = score["geometry"]["strict"]
    numerator = 2 * geom["correct"]
    return numerator, numerator + geom["missed"] + geom["extras"]


def pooled_reference(rows, label, *, protect=False):
    """Maximize the actual pooled placement F1 over the finite decoded options."""
    base_terms = [strict_terms(row["baseline"]) for row in rows]
    numerator, denominator = map(sum, zip(*base_terms))
    while True:
        chosen, terms = [], []
        for row, base in zip(rows, base_terms, strict=True):
            candidates = [(None, base)]
            candidates.extend((offer, strict_terms(offer["score"])) for offer in row["offers"]
                              if not protect or offer["retention"]["neighbors_retained"])
            option, value = max(candidates, key=lambda pair: pair[1][0] * denominator
                                - pair[1][1] * numerator)
            chosen.append(option)
            terms.append(value)
        new_numerator, new_denominator = map(sum, zip(*terms))
        if new_numerator * denominator == numerator * new_denominator:
            for row, option in zip(rows, chosen, strict=True):
                row["picks"][label] = option
            return
        assert new_numerator * denominator > numerator * new_denominator
        numerator, denominator = new_numerator, new_denominator


def pool(all_rows, label):
    scores = []
    paired = Counter()
    changed = []
    for row in all_rows:
        picked = row["picks"][label]
        scores.append(picked["score"] if picked else row["baseline"])
        if picked:
            changed.append(row["id"])
            paired.update({key: picked["paired"].get(key, 0)
                           for key in ("gained", "lost", "extras_added", "extras_removed")})
    return dict(geometry=pooled_scores([s["geometry"] for s in scores]),
                scores=pooled_scores([s["scores"] for s in scores]),
                changed=changed, paired=dict(paired))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("runs", type=Path, nargs=3)
    args = parser.parse_args()
    sets = defaultdict(list)
    for run in args.runs:
        for row in read(run / "retention-receipts.json.gz"):
            sets[row["case"]].append((run.name, row))
    rows = []
    for marker, candidates in sets.items():
        assert len(candidates) == 3, marker
        row = candidates[0][1]
        baseline = row["baseline"]
        choices = options(candidates)
        agreement = [c for c in choices if len(c["support"]) >= 2 and c["retention"]["neighbors_retained"]]
        assert len(agreement) <= 1, marker
        rows.append(dict(id=marker, split=row["split"], family=row["family"], baseline=baseline, offers=choices,
                         picks=dict(baseline=None, consensus=agreement[0] if agreement else None)))
    groups = {}
    for split in sorted({row["split"] for row in rows}):
        batch = [row for row in rows if row["split"] == split]
        pooled_reference(batch, "reference")
        pooled_reference(batch, "reference_keeps_neighbors", protect=True)
        groups[split] = dict(views=len(batch), views_with_an_alternate=sum(bool(r["offers"]) for r in batch),
                             cases={k: pool(batch, k) for k in batch[0]["picks"]})
    args.out.mkdir(parents=True, exist_ok=True)
    save(args.out / "options.json.gz", rows)
    save(args.out / "summary.json", groups)


if __name__ == "__main__":
    main()
