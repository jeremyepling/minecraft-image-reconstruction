"""Bundle weights, provenance and decoded comparisons into the experiment review."""
import argparse
from pathlib import Path
import shutil
from benchmark.expanded_baseline import read,save
from benchmark.floating_dense_grid_data import sha


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("run",type=Path)
    p.add_argument("review",type=Path)
    p.add_argument("--neighbor-subdir",default="neighbor-pilot")
    a=p.parse_args()
    r=a.run
    out=a.review
    out.mkdir(parents=True,exist_ok=True)
    for src,dest in (("ruler.pt","ruler.pt"),("rectified/rectified.pt","rectified.pt"),
                     ("rectified/training.json","rectified-training.json"),("native-offers.json.gz","native-offers.json.gz"),
                     ("source.json.gz","wide-offers.json.gz"),("options.json","wide-option-metrics.json"),
                     ("rectified/source.json.gz","rectified-offers.json.gz"),("rectified/options.json","rectified-option-metrics.json"),
                     ("unseeded-atlas/results.json.gz","missing-charts.json.gz"),(a.neighbor_subdir+"/summary.json.gz","neighbor-pilot.json.gz")):
        shutil.copyfile(r/src,out/dest)
    for folder in ("labeled","unseeded-atlas/labeled"):
        shutil.copytree(r/folder,out/"labeled",dirs_exist_ok=True)
    save(out/"native-training.json.gz",read(r/"native.json"))
    predictions={}
    for src in sorted((r/"unseeded-atlas").glob("*/*/predictions.json.gz")):
        predictions[src.parent.parent.name+"/"+src.parent.name]=read(src)
    save(out/"missing-chart-proposals.json.gz",predictions)
    save(out/"neighbor-proposals.json.gz",{str(s.parent.parent.name)+"/"+s.parent.name:read(s) for s in (r/a.neighbor_subdir).glob("*/*/source.json.gz")})
    methods=("offered","direct","rectified/offered","rectified/direct","rectified/field",
             "rectified/field-neighbors","rectified/offered-neighbors","curriculum")
    archive={}
    for m in methods:
        path=r/m
        archive[m]={k:read(path/file) for k,file in (("choices","choices.json.gz"),("scores","summary.json.gz"),("views","decoded.json.gz"))}
        assert len(archive[m]["views"])==112
    save(out/"decoded-replays.json.gz",archive)
    names=("Wide reader, offered","Wide reader, synthesized","Rectified verifier, offered",
           "Rectified verifier, synthesized","Rectified verifier, field only","Field only, neighbor guard",
           "Rectified offers, neighbor guard","Earlier dense reader, footprint guard")
    tables=[]
    for label,group in (("Validation", "validation"),("Held-out lighting", "test"),("Five-family transfer","transfer")):
        lines=[f"## {label}","","| Method | Placement F1 strict / facade | Position + material F1 strict / facade | Correct / missed / extra | Gained / lost correct | Added / removed extras |",
               "| --- | --- | --- | --- | --- | --- |"]
        trials=[("Appearance Grid","offered","baseline"),("Earlier dense reader","curriculum","network")]
        for m,name in zip(methods,names):
            trials.append((name,m,"gradient" if m=="curriculum" or m.endswith("-neighbors") else "network"))
        trials.append(("New readers with full footprint guard","rectified/field","gradient"))
        for name,m,arm in trials:
            score=archive[m]["scores"][group]
            v=score["arms"][arm]
            geom,mat=v["geometry"],v["scores"]
            g=geom["strict"]
            paired=score["paired"].get(arm,{})
            lines.append(f"| {name} | {geom['strict']['f1']:.2%} / {geom['facade']['f1']:.2%} | {mat['strict']['f1']:.2%} / {mat['facade']['f1']:.2%} | {g['correct']:,} / {g['missed']:,} / {g['extras']:,} | {paired.get('gained',0):,} / {paired.get('lost',0):,} | {paired.get('extras_added',0):,} / {paired.get('extras_removed',0):,} |")
        tables.extend(lines+[""])
    (out/"DECODED.md").write_text("# Matched decoded results\n\n"+"\n".join(tables),encoding="utf8")
    print("weights",sha(out/"ruler.pt"),sha(out/"rectified.pt"))


if __name__=="__main__":
    main()
