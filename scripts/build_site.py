"""Build the public showcase exclusively from independent fictional fixtures."""
import argparse
import json
from pathlib import Path
import random
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))

from advanced import PREDICTORS, analyze
from survey import CONSTRUCTS, ITEMS, summarize

STATIC = ("index.html", "styles.css", "app.js")
FILES = frozenset((*STATIC, "aggregate.json", "LICENSE", ".nojekyll"))
FIXTURE_ROWS = 64
FIXTURE_SEED = 4821
PROVENANCE = "fictional-seeded-fixture; no empirical data"


def fictional_records():
    """Generate ordinal items with shared construct signal and independent noise."""
    rng = random.Random(FIXTURE_SEED)
    rows = []
    for _ in range(FIXTURE_ROWS):
        independent = [rng.uniform(-1, 1) for _ in CONSTRUCTS]
        independent[3] += 0.4 * independent[0] + 0.2 * independent[1]
        independent[4] += 0.3 * independent[3] - 0.15 * independent[2]
        row = {}
        for construct, latent in zip(CONSTRUCTS, independent):
            items = [max(1, min(5, round(3 + 1.5 * latent + rng.uniform(-1.2, 1.2))))
                     for _ in ITEMS[construct]]
            row.update(zip(ITEMS[construct], items))
            row[construct] = sum(items) / len(items)
        rows.append(row)
    return rows


def aggregate():
    rows = fictional_records()
    summary = summarize(rows)
    advanced = analyze(rows, draws=400, seed=FIXTURE_SEED)
    regressions = advanced["regressions"]
    med = []
    for p in PREDICTORS:
        indirect = advanced["indirect"][p]
        med.append({
            "predictor": p,
            "path_a": round(regressions["usefulness"]["terms"][p]["beta"], 5),
            "path_direct": round(regressions["acceptance"]["terms"][p]["beta"], 5),
            "path_total": round(regressions["acceptance_without_mediator"]["terms"][p]["beta"], 5),
            "indirect": round(indirect["estimate"], 5),
            "bootstrap_low": round(indirect["low"], 5),
            "bootstrap_high": round(indirect["high"], 5),
        })
    return {
        "provenance": PROVENANCE,
        "descriptive_statistics": [
            {"construct": k, **{key: round(v, 5) for key, v in summary["constructs"][k].items()}}
            for k in CONSTRUCTS
        ],
        "pearson_correlation": [
            {"construct": k, **{key: round(v, 5) for key, v in summary["pearson"][k].items()}}
            for k in CONSTRUCTS
        ],
        "validity_diagnostics": [{"pair": k, "htmt": round(v, 5)} for k, v in advanced["htmt"].items()],
        "vif": [{"construct": k, "vif": round(v, 5)} for k, v in advanced["vif"].items()],
        "mediation_ols": med,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    target = parser.parse_args().output
    target.mkdir(exist_ok=False)
    for name in STATIC:
        shutil.copyfile(ROOT / "site" / name, target / name)
    shutil.copyfile(ROOT / "LICENSE", target / "LICENSE")
    (target / "aggregate.json").write_text(
        json.dumps(aggregate(), indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
    (target / ".nojekyll").touch()
    if {x.name for x in target.iterdir()} != FILES:
        raise SystemExit("Unexpected deployment files")
    print("Built fictional-only static showcase.")


if __name__ == "__main__":
    main()
