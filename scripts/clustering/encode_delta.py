"""Update title and abstract vectors from selected English texts using a local MiniLM."""
import argparse
import json
from pathlib import Path

import numpy as np
import torch
from transformers import AutoModel, AutoTokenizer

ROOT = Path(__file__).resolve().parents[2]


@torch.inference_mode()
def encode(texts, tokenizer, model):
    vectors = []
    for start in range(0, len(texts), 24):
        batch = tokenizer(texts[start:start+24], padding=True, truncation=True,
                          max_length=256, return_tensors="pt")
        mask = batch.attention_mask.unsqueeze(-1).float()
        pooled = (model(**batch).last_hidden_state * mask).sum(1) / mask.sum(1).clamp(min=1e-9)
        vectors.extend(torch.nn.functional.normalize(pooled, p=2, dim=1).numpy())
    return np.array(vectors)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--network", type=Path, required=True)
    parser.add_argument("--model", type=Path, required=True)
    parser.add_argument("--texts", type=Path, required=True, help="JSON object mapping changed IDs to English text")
    parser.add_argument("--vectors", type=Path, default=ROOT / "data/vectors.npz")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        parser.error(f"Refusing to overwrite {args.out}")
    records = json.loads(args.network.read_text(encoding="utf-8"))["records"]
    updates = json.loads(args.texts.read_text(encoding="utf-8"))
    with np.load(args.vectors) as frozen:
        old = {key: i for i, key in enumerate(frozen['ids'])}
        titles, descriptions = frozen["titles"], frozen["descriptions"]
    ids = [r["id"] for r in records]
    if not updates or not isinstance(updates, dict) or set(updates) - set(ids):
        parser.error("Provide a nonempty object of known record IDs and texts")
    if len(set(ids)) != len(ids) or len(old) != len(titles) or titles.shape != descriptions.shape:
        parser.error("Inconsistent IDs or vector shapes")
    missing = set(ids) - old.keys() - updates.keys()
    if missing or not all(isinstance(t, str) and t.strip() for t in updates.values()):
        parser.error(f"Empty or missing descriptions. Missing IDs: {sorted(missing)}")
    changed = [r for r in records if r["id"] in updates]
    tokenizer = AutoTokenizer.from_pretrained(args.model, local_files_only=True)
    model = AutoModel.from_pretrained(args.model, local_files_only=True).eval()
    texts = [r["t"] for r in changed] + [updates[r["id"]] for r in changed]
    values = encode(texts, tokenizer, model)
    if values.shape != (len(texts), titles.shape[1]) or not np.isfinite(values).all():
        parser.error("Encoder output differs from the expected vector format")
    new = {r["id"]: i for i, r in enumerate(changed)}

    def merge(original, offset):
        return np.stack([values[offset + new[k]] if k in new else original[old[k]] for k in ids])

    with args.out.open("xb") as output:
        np.savez_compressed(output, ids=ids, titles=merge(titles, 0), descriptions=merge(descriptions, len(new)))
    print(f"{len(ids)} records, {len(changed)} re-encoded")


if __name__ == "__main__":
    main()
