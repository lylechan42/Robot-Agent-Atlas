"""Stable Robot Agent Atlas snapshots and append-only decisions."""
import csv
import json
import re
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
UPDATES = ROOT / 'updates'
DATA = ROOT / 'data'

COLUMNS = "date snapshot node_id work_id decision axis priority depth compare delta limit source locator next".split()
PRIORITIES = ("S", "A", "B", "C")
SHORTLIST_START = date(2026, 12, 28)
SHORTLIST_LIMIT = 80
BUDGET = {"S": 20, "A": 70}
TRACK_FROM = date(2026, 12, 20)


def read_table(path, required):
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.DictReader(source, delimiter="\t")
        if not set(required) <= set(rows.fieldnames or []):
            raise ValueError(f"{path} missing columns {sorted(set(required) - set(rows.fieldnames or []))}")
        for row in rows:
            if None in row or None in row.values():
                raise ValueError(f"{path} line {rows.line_num} has an inconsistent number of columns")
            yield {key: value.strip() for key, value in row.items()}


def index_by_id(rows):
    result = {}
    for row in rows:
        key = row["id"]
        if not key or key in result:
            raise ValueError(f"Missing or duplicate node ID {key!r}")
        result[key] = row
    return result


def get_snapshot(folder):
    day = date.fromisoformat(folder.name)
    catalog = folder / "communities.tsv"
    nodes = index_by_id(read_table(catalog, ["id", "name", "type", "evidence_url"]))
    if not nodes:
        raise ValueError(f"{catalog} contains no nodes")
    field = f"update_{day:%Y%m%d}"
    flags = {k: v[field] for k, v in nodes.items() if v.get(field)}
    mapping = folder / "mapping.tsv"
    if mapping.exists():
        rows = index_by_id(read_table(mapping, ["id", "type", "action"]))
        changes = {k: v["action"] for k, v in rows.items()}
        if any(k not in nodes or nodes[k]["type"] != v["type"] for k, v in rows.items()):
            raise ValueError("Node IDs or types differ between mapping and catalog")
        if field in next(iter(nodes.values())) and flags != changes:
            raise ValueError("Update flags differ between mapping and catalog")
    elif field in next(iter(nodes.values())):
        changes = flags
    else:
        raise ValueError(f"{folder} has neither mapping.tsv nor the {field} column")
    if not set(changes.values()) <= {"added", "revised"}:
        raise ValueError("Unknown update flag in mapping")
    return day, nodes, changes


def snapshots():
    return sorted(p for p in UPDATES.glob("????-??-??") if (p / "communities.tsv").exists())


def load_network(folder):
    """The dated graph is a build input. HTML files are disposable outputs."""
    path = folder / 'network.json'
    network = json.loads(path.read_text(encoding='utf-8'))
    records = network['records']
    analysis = network['analysis']
    if not records or len(records) != len(analysis['nodes']):
        raise ValueError(f'{path} has mismatched record and layout counts')
    ids = [r['id'] for r in records]
    if len(ids) != len(set(ids)) or not set(network['zh']) <= set(ids):
        raise ValueError(f'{path} has duplicate records or a translation for an unknown ID')
    for i, record in enumerate(records):
        localized = network['zh'].get(record['id'], {})
        if set(localized) - {'name','t','alias','note','k','parts','prior','resources','status'}:
            raise ValueError(f"{record['id']} has a Chinese override for a shared field")
        if 'urls' in record and any(not url.startswith('https://') for url in record['urls']):
            raise ValueError(f"{record['id']} requires HTTPS sources")
        links = record['resources']
        if [v[0] for v in links] != [v[0] for v in localized.get('resources', links)]:
            raise ValueError(f"{record['id']} has inconsistent links between languages")
        for j in [*record['o'], *(v[0] for v in links)]:
            if not isinstance(j, int) or not 0 <= j < len(records):
                raise ValueError(f"{record['id']} has a link index out of range")
        if any(records[j]['type'] != 'paper' or j == i for j in record['o']):
            raise ValueError(f"{record['id']} must cite other papers only")
    for a, b, kind in network['edges']:
        if not (0 <= a < len(ids) and 0 <= b < len(ids) and kind in (0, 1, 2, 3)):
            raise ValueError(f"{path} has an invalid display edge {a}/{b}")
    for pair in network['citations']:
        a, b = map(int, pair.split('/'))
        if not 0 <= a < len(ids) or b not in records[a]['o']:
            raise ValueError(f"{path} has an unmatched citation locator {pair}")
    return network


def localized_records(network, lang):
    patch = network['zh'] if lang == 'zh' else {}
    return [r | patch.get(r['id'], {}) for r in network['records']]


def decisions(history, day):
    official, proposals = {}, {}
    adopted = set()
    for line, r in enumerate(read_table(history, COLUMNS), 2):
        key, work, action = r["node_id"], r["work_id"], r["decision"]
        def require(condition, message):
            if not condition:
                raise ValueError(f"{history.name} line {line} {message}")

        batch = date.fromisoformat(r["snapshot"])
        reviewed = date.fromisoformat(r["date"])
        require(batch <= reviewed, "A decision cannot predate its snapshot")
        require(key and work and r["delta"] and r["source"], "Include both IDs, a rationale and a source")
        require(action in {"adopt", "proposal", "attach", "exclude", "regrade", "refresh"}, "Unknown decision")
        require((key != work) == (action == "attach"), "Only attached resources use a distinct work ID")
        require(r["depth"] in {"L0", "L1", "L2", "L3", "L4"}, "Invalid verification depth")
        require(r["depth"] == "L0" or r["locator"], "Missing evidence locator")
        if action in {"adopt", "proposal", "regrade", "refresh"}:
            require(r["axis"] in {"Agent", "Simulation", "Enabler"}, "Specify Agent, Simulation or Enabler")
            require(r["priority"] in PRIORITIES, "Invalid grade")
            if r["priority"] in {"S", "A"}:
                require(r["compare"] and r["limit"] and r["next"], "High priority requires a comparison, limits and a next step")
        else:
            require(not r["priority"], "Excluded or attached items cannot have their own grade")
        if batch > day:
            continue
        if action == "adopt":
            require((batch, key) not in adopted, "Use only one adopted grade per paper per batch. Use proposal for other judgments")
            adopted.add((batch, key))
        previous = proposals.get(key) or official.get(key)
        if previous:
            require(batch >= date.fromisoformat(previous["snapshot"]) and
                    reviewed >= date.fromisoformat(previous["date"]), "Snapshots and decision dates must be chronological for each node")
        if action == "refresh":
            # A revised source can arrive after this day's grade was recorded.
            prior = official.get(key, {})
            require(prior.get("snapshot") == r["snapshot"] and prior["decision"] == "adopt"
                    and prior["priority"] == r["priority"],
                    "A refresh requires the same adopted grade in this batch")
            require(prior["source"].split("#")[0] != r["source"].split("#")[0],
                    "A refresh requires a different source document")
            r = dict(r, decision="adopt")
            if "initial_priority" in prior:
                r["initial_priority"] = prior["initial_priority"]
        if action == "regrade":
            # Preserve the initial adoption when a later review falls on its intake date.
            first = official.get(key, {})
            require(first.get("snapshot") == r["snapshot"] and first["decision"] == "adopt"
                    and "initial_priority" not in first and first["priority"] != r["priority"],
                    "A regrade requires one different initial adoption in this batch")
            r = dict(r, decision="adopt", initial_priority=first["priority"])
        if action == "proposal":
            proposals[key] = r
        else:
            official[key] = r
            proposals.pop(key, None)
    return official, proposals


def get_json(doc, name):
    match = re.search(f'id="rn-{name}">(.*?)</script>', doc, re.S)
    if not match:
        raise ValueError(f'Missing rn-{name}')
    return json.loads(match[1])
