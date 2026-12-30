"""Run: python -m eval.run_eval  -> precision/recall/F1 + status agreement vs human labels."""
import json, pathlib, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from app.skills import analyze

data = json.loads((pathlib.Path(__file__).resolve().parent.parent / "data" / "eval.json").read_text())
tp = fp = fn = agree = total = 0
t0 = time.time()
for c in data["cases"]:
    got = {r["skill"]: r["status"] for r in analyze(c["resume"], c["jd"])["results"]}
    exp = c["expected"]
    tp += len(set(got) & set(exp)); fp += len(set(got) - set(exp)); fn += len(set(exp) - set(got))
    for s, st in exp.items():
        total += 1; agree += got.get(s) == st
p = tp / (tp + fp) if tp + fp else 0; r = tp / (tp + fn) if tp + fn else 0
f1 = 2 * p * r / (p + r) if p + r else 0
print(f"{data['note']}\n")
print(f"{'Cases':<28}{len(data['cases'])}\n{'Skill extraction precision':<28}{p:.2f}\n{'Skill extraction recall':<28}{r:.2f}\n"
      f"{'Skill extraction F1':<28}{f1:.2f}\n{'Status agreement with labels':<28}{agree}/{total} ({100*agree/total:.0f}%)\n"
      f"{'Avg latency per analysis':<28}{1000*(time.time()-t0)/len(data['cases']):.1f} ms")
