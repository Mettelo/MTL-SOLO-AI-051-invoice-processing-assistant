"""Acquire a bounded, labelled cohort of synthetic invoice images (not an OCR solution).
Run from project root: python data/download_invoice_sample.py --count 60 --seed 42
"""
import argparse
import json
import random
import shutil
from pathlib import Path

from datasets import load_dataset
from huggingface_hub import HfApi, hf_hub_download

REPO = "alamgirqazi/invoice-ocr-synthetic"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=60, choices=range(60, 121))
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--revision", default=None, help="Optional known source commit")
    args = parser.parse_args()
    revision = args.revision or HfApi().dataset_info(REPO).sha
    out = Path("data/raw/invoice_sample")
    if out.exists():
        raise SystemExit(f"{out} already exists. Move it to a backup or choose another working copy before rerunning.")
    out.mkdir(parents=True)
    label_path = hf_hub_download(REPO, "ground_truth_released.json", repo_type="dataset", revision=revision)
    shutil.copy2(label_path, out / "ground_truth_released.json")
    labels = json.loads(Path(label_path).read_text(encoding="utf-8"))
    if not isinstance(labels, list):
        raise ValueError("Unexpected label file schema; inspect dataset card.")
    eligible = sorted({r["file_name"] for r in labels if r.get("file_name") and r.get("invoice_number") and r.get("document_date") and r.get("supplier_name") and r.get("document_total_amount") is not None})
    if len(eligible) < args.count:
        raise ValueError(f"Only {len(eligible)} eligible invoices; inspect schema and report scope issue.")
    selected = random.Random(args.seed).sample(eligible, args.count)
    wanted = {(name, "clean") for name in selected}
    wanted |= {(name, quality) for name in selected[:5] for quality in ("faded", "bad_scan")}
    (out / "selection.json").write_text(json.dumps({"source": REPO, "revision": revision, "seed": args.seed, "selected_ids": selected, "paired_ids": selected[:5]}, indent=2), encoding="utf-8")
    seen = set()
    stream = load_dataset(REPO, revision=revision, split="train", streaming=True)
    with (out / "annotations.jsonl").open("w", encoding="utf-8") as records:
        for row in stream:
            key = (row["file_name"], row["quality"])
            if key not in wanted or key in seen:
                continue
            name, quality = key
            file = out / quality / Path(name).name
            file.parent.mkdir(exist_ok=True)
            row["image"].save(file)
            data = {k: v for k, v in row.items() if k != "image"}
            data["local_image"] = str(file)
            records.write(json.dumps(data, ensure_ascii=False, default=str) + "\n")
            seen.add(key)
            if len(seen) % 10 == 0:
                print(f"Saved {len(seen)}/{len(wanted)} image rows", flush=True)
            if seen == wanted:
                break
    missing = sorted(wanted - seen)
    (out / "acquisition_result.json").write_text(json.dumps({"source": REPO, "revision": revision, "requested": len(wanted), "saved": len(seen), "missing": missing}, indent=2), encoding="utf-8")
    if missing:
        raise SystemExit("Incomplete acquisition; inspect acquisition_result.json before starting evaluation.")
    print(f"Done: {args.count} distinct invoice IDs and {len(seen)} image rows. Freeze document-disjoint development/test split before tuning.")

if __name__ == "__main__":
    main()
