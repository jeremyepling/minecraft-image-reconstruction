"""Pool chart-overlap headroom only after source grid choices are frozen."""
import argparse
from collections import Counter
from pathlib import Path
from benchmark.expanded_baseline import read, save


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("bank","offers","out"):
        parser.add_argument(name,type=Path)
    args=parser.parse_args()
    groups={}
    records=[]
    for row in read(args.offers)["rows"]:
        reference=args.bank/row["cohort"]/"original"/row["id"]/"option-overlap.json"
        truth=read(reference)["planes"]
        for wall in row["walls"]:
            options=wall["options"]
            base=options[0]["name"]
            counts={o["name"]:o["native"]["distinct80"] for o in truth[wall["id"]]["options"]}
            oracle=max(counts[o["name"]] for o in options)
            record=dict(case=row["id"],chart=wall["id"],incumbent=counts[base],oracle=oracle,chosen={})
            for method in options[0]["signals"]:
                choice=wall["chosen"].get(method,base)
                record["chosen"][method]=counts[choice]
                value=Counter(walls=1,incumbent=counts[base],chosen=counts[choice],oracle=oracle,
                              switches=int(choice!=base))
                for group in [row["cohort"],row["split"]]:
                    groups.setdefault(group,{}).setdefault(method,Counter()).update(value)
            records.append(record)
    save(args.out,dict(groups=groups,records=records))
if __name__=="__main__":
    main()
