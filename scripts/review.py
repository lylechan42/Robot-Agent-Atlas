"""Join append-only review decisions to a dated Robot Agent Atlas snapshot."""
import argparse
from collections import Counter
from datetime import date

from catalog import DATA, UPDATES, snapshots, BUDGET, PRIORITIES, TRACK_FROM, decisions, get_snapshot, read_table
from reassessment import PORTFOLIO, SHORTLIST, audit_updates, trigger_name


def latest_changes(folder, day, nodes, changes):
    """A later snapshot with no new evidence does not resolve an earlier review."""
    latest = {}
    for earlier in sorted(folder.parent.glob("????-??-??")):
        stamp = date.fromisoformat(earlier.name)
        if TRACK_FROM <= stamp < day:
            _, _, prior = get_snapshot(earlier)
            latest.update({k: stamp for k in prior if k in nodes})
    latest.update({k: day for k in changes})
    return latest


def review_summary(folder, day, audit, nodes, zh):
    if day < TRACK_FROM:
        return []
    if day == TRACK_FROM:
        if zh:
            return ['', '## 评级基线', '', '本批为首次全库定级。自下一批起记录关联复评、维持和升降级原因。']
        return ['', '## Baseline', '', 'This batch sets the initial grades. Later batches record reassessments.']
    changes, kept = [], []
    for r in audit.current.values():
        section = kept if r['before'] == r['after'] else changes
        reason = r['reason' if zh else 'reason_en']
        trigger = '触发项' if zh else 'Triggered by'
        section.append(f"- **{r['name']}** · {r['before']} → {r['after']} · {reason} "
                       f"({r['date']} · {trigger} {r['triggers']} · [{r['locator']}]({r['source']}))")
    counts = (f'评级变化 {len(changes)} 篇，复评维持 {len(kept)} 篇，待处理 {len(audit.issues)} 项。' if zh else
              f'{len(changes)} changed, {len(kept)} unchanged, {len(audit.issues)} unresolved.')
    lines = ['', '## 关联复评' if zh else '## Reassessments', '', counts, '',
             *['- ' + issue for issue in audit.issues], *changes, *kept]
    if audit.scope:
        lines += ['', '### 本轮关联范围' if zh else '### Review scope', '']
        if not zh and (folder / 'impact.tsv').is_file():
            lines += [f'[Selection rationales in Chinese](../updates/{day}/impact.tsv) · '
                      'Additional leads are candidates for comparison.', '']
    for trigger, scope in audit.scope.items():
        name = trigger_name(trigger, nodes, 'zh' if zh else 'en')
        ids = ', '.join(scope['reviewed']) or ('无' if zh else 'none')
        if trigger in (PORTFOLIO, SHORTLIST):
            ids = str(len(scope['reviewed'])) + (' 项研究' if zh else ' studies')
        line = f"- **{name}** ({trigger}) · " + ('复评 ' if zh else 'Reviewed ') + ids
        if zh:
            line += '　' + (scope['rationale'] or '待核对范围')
        lines.append(line)
        if scope['leads']:
            lines.append(('  - 补查线索　' if zh else '  - Additional leads · ') + ', '.join(scope['leads']))
    return lines


def generate(folder, history, *, audit=None, lang='en'):
    if lang not in ('en', 'zh'):
        raise ValueError(f'Unknown language {lang}')
    zh = lang == 'zh'

    def tr(english, chinese):
        return chinese if zh else english

    day, nodes, changes = get_snapshot(folder)
    if audit is None:
        audit = audit_updates(folder, history)
    latest = latest_changes(folder, day, nodes, changes)
    edition = folder / 'edition.tsv'
    notes = {}
    if edition.is_file():
        notes = {r['node_id']: r for r in read_table(edition, ['node_id','finding','locator','display_name'])}
    active, pending = decisions(history, day)
    for k, r in active.items():
        if r["decision"] == "attach":
            work = r["work_id"]
            if work not in nodes or active.get(work, {}).get("decision") in {"attach", "exclude"}:
                raise ValueError(f"{k} has no valid parent work {work}")
    kept = {k: r for k, r in active.items() if r["decision"] == "adopt" and k in nodes}
    grades = Counter(r["priority"] for r in kept.values())
    papers = {k for k, n in nodes.items() if n["type"] == "paper"}
    def label(k):
        return notes.get(k, {}).get('display_name') or (nodes[k]['name'] if k in nodes else k)

    undecided = tr("Unrated", "待判断")
    revisit = tr("Review needed", "待复核")

    def state(k):
        row = active.get(k)
        if not row:
            return undecided
        if row["decision"] == "attach":
            return tr("Attached to ", "关联至 ") + label(row["work_id"])
        if row["decision"] == "exclude":
            return tr("Excluded", "排除")
        return row["priority"] + " · " + row["depth"]

    frozen_baseline = (folder.parent / str(TRACK_FROM) / 'paper-reviews.tsv').is_file()

    def action(k):
        if frozen_baseline and k not in papers and latest[k] == TRACK_FROM and k not in active:
            return tr("Baseline resource without a separate grade", "初评基线资料，未单独评级")
        if k not in papers and latest[k] > TRACK_FROM:
            if audit.covered.get(k) != latest[k].isoformat():
                return revisit
            return tr("Impact checked", "已核对评级影响") if k not in active else state(k)
        r = pending.get(k) or active.get(k)
        if not r:
            return undecided
        if date.fromisoformat(r["snapshot"]) < latest[k]:
            return revisit
        if k in pending:
            return tr("Proposed ", "候选 ") + r["priority"] + " · " + r["depth"]
        return state(k)

    unresolved = {k for k in latest if action(k) in {undecided, revisit}}
    awaiting = unresolved.intersection(changes)
    carried = unresolved.difference(changes)
    ungraded = len(papers - active.keys() - pending.keys())
    resources = len(nodes) - len(papers)
    waiting_papers = len(papers.intersection(awaiting))
    lines = [
        f"# Robot Agent Atlas · {tr('Reading list', '阅读清单')} · {day}", "",
        tr("[Research notes](../updates/README.md) · [Decisions](decisions.tsv) · [Review guide](../AGENTS.md)",
           "[研究简报](../updates/README.md) · [判断记录](decisions.tsv) · [阅读规则](../AGENTS.md)"), "",
        tr(f"{len(papers)} papers and reports · {resources} related resources · {ungraded} unrated papers",
           f"共 {len(papers)} 篇论文及报告，{resources} 项关联资料，{ungraded} 篇论文尚无分级记录。"), "",
        " · ".join(f"{g} {grades[g]}" for g in PRIORITIES), "",
        tr(f"{len(changes)} updates · {len(awaiting)} awaiting review ({waiting_papers} papers)",
           f"本轮 {len(changes)} 条增量中，{len(awaiting)} 条待判断或复核，其中论文 {waiting_papers} 篇。"), "",
    ]
    for k, r in active.items():
        if k not in nodes and r["decision"] == "adopt":
            lines.append(tr(f"- Adopted paper {k} is missing from this snapshot. Check its ID and scope.",
                            f"- 已采纳的 {k} 未出现在本批图谱，请核对 ID 和收录范围。"))
    for g, cap in BUDGET.items():
        if grades[g] > cap:
            excess = grades[g] - cap
            lines.append(tr(f"- {g} exceeds the suggested reading budget by {excess}. Check for overlapping work.",
                            f"- {g} 超出建议预算 {excess} 项。复查同题工作是否仍值得独立阅读。"))
    if audit.comparisons:
        lines += [tr('The shortlist compares studies addressing the same question. B and C remain searchable in the full library.',
                     '精选按研究问题比较。B、C 级仍可在全库搜索。'), '']
    lines.extend(review_summary(folder, day, audit, nodes, zh))
    shortlist = {k: r for k, r in kept.items() if r["priority"] in {"S", "A"}}
    for title, records in [(tr("Proposals", "候选判断"), pending),
                           (tr("Selected papers · S and A", "已采纳的 S 和 A"), shortlist)]:
        lines += ["", f"## {title}", ""]
        if not records:
            lines.append(tr("None.", "暂无。"))
            continue
        ordered = sorted(records.items(), key=lambda x: (PRIORITIES.index(x[1]["priority"]), x[1]["depth"], x[0]))
        for k, r in ordered:
            heading = f"### [{label(k)}]({r['source']}) · {r['priority']} · {r['depth']}"
            if records is pending and k in active:
                heading += tr(" · Current grade ", " · 当前为 ") + state(k)
            if k in unresolved:
                heading += tr(" · Updated, awaiting review", " · 有更新，待复核")
            # Pending judgments and changed evidence may not match the published translation.
            edition_row = notes.get(k, {})
            matched = (records is shortlist and edition_row.get('locator') == r['locator']
                       and edition_row.get('evidence_file', '').split('#')[0] == r['source'].split('#')[0])
            text = dict(r)
            if matched and not zh:
                for field in ('delta', 'limit', 'next'):
                    text[field] = edition_row[field + '_en']
            lines += [heading, "", text["delta"], ""]
            choice = audit.comparisons.get(k)
            if choice and records is shortlist:
                suffix = '' if zh else '_en'
                lines.append(f"- **{choice['question' + suffix]}** {choice['reason' + suffix]} "
                             f"({tr('Compare', '对照')} · {label(choice['peer_id'])})")
            if matched:
                finding = edition_row['finding' if zh else 'finding_en']
                lines.append(f"- **{tr('Evidence', '原文证据')}** {finding}")
            for field, name in [('compare', tr('Compare', '对照')), ('limit', tr('Limits', '边界')),
                                ('locator', tr('Source location', '证据位置')), ('next', tr('Next check', '下一步'))]:
                if text[field]:
                    lines.append(f"- **{name}** {text[field]}")
            lines.append("")
    lines += [tr("## This update", "## 本轮增量"), "",
              tr("Counts include added and revised nodes. A paper and its attached resources share one grade.",
                 "新增和修订按节点计数。资料关联到主工作后只占一个阅读名额。"), ""]
    for title, subset in [(tr("Papers", "论文"), papers), (tr("Other resources", "其他资料"), nodes.keys() - papers)]:
        ids = [k for k in changes if k in subset]
        lines += [f"### {title} · {len(ids)}", ""]
        for k in ids:
            tag = tr("Added", "新增") if changes[k] == "added" else tr("Revised", "修订")
            lines.append(f"- {tag} · {action(k)} · [{label(k)}]({nodes[k]['evidence_url']})")
        lines.append("")
    if carried:
        lines += [f"## {tr('Open from earlier batches', '往期未完成')} · {len(carried)}", ""]
        for k in sorted(carried, key=lambda i: (nodes[i]["type"] != "paper", latest[i], i)):
            lines.append(f"- {latest[k]} · {action(k)} · [{label(k)}]({nodes[k]['evidence_url']})")
        lines.append("")
    report = f"{day} · {len(papers)} papers · {len(changes)} updates · {len(kept)} adopted · {len(pending)} proposed"
    if day > TRACK_FROM:
        report += f" · {len(audit.current)} reassessed · {len(audit.issues)} unresolved checks"
    return report, "\n".join(lines)


def write_lists(dest, folder, history, audit, suffix=""):
    for lang, marker in (("en", ""), ("zh", "-zh")):
        _, body = generate(folder, history, audit=audit, lang=lang)
        path = dest / f"reading{suffix}{marker}.md"
        path.write_bytes(body.encode("utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=date.fromisoformat)
    parser.add_argument("--lang", choices=("en", "zh"), default="en", help="Language for terminal output")
    parser.add_argument("--write", action="store_true", help="Write both reading lists")
    parser.add_argument("--prepare", action="store_true", help="Append missing scope and reassessment rows without judgments")
    parser.add_argument("--check", action="store_true", help="Exit with an error for incomplete reassessments")
    args = parser.parse_args()
    folders = snapshots()
    if not folders:
        parser.error("No Robot Agent Atlas snapshots found")
    target = UPDATES / str(args.snapshot) if args.snapshot else folders[-1]
    try:
        ledger = DATA / "decisions.tsv"
        audit = audit_updates(target, ledger, prepare=args.prepare)
        report, body = generate(target, ledger, audit=audit, lang=args.lang)
        if args.check:
            audit.check()
        if args.write:
            suffix = "" if target == folders[-1] else f"-{args.snapshot}"
            write_lists(DATA, target, ledger, audit, suffix)
        elif not args.check:
            print(body)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(report)
