#!/usr/bin/env python3
"""Python runner and input validator for seo-content-pruning-refresh-playbook."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "308",
  "slug": "seo-content-pruning-refresh-playbook",
  "title": "Auditing Content Decay, Pruning Dead Pages, and Refreshing Winners",
  "description": "Evaluates historical organic performance to classify URLs into Keep, Refresh, Consolidate, or Prune buckets, recovering lost rankings and eliminating dead-weight crawl bloat.",
  "category": "SEO, Content & Copywriting",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "12-16 Month Performance Data",
      "detail": "Google Search Console clicks/impressions/position trends and GA4 organic sessions + conversions per URL."
    },
    {
      "field": "Backlink & Authority Metrics",
      "detail": "Referring domains count per URL from Ahrefs, Semrush, or Search Console Links report."
    },
    {
      "field": "URL Publication & Update Dates",
      "detail": "CMS inventory showing publish dates, last modified dates, word counts, and categories."
    },
    {
      "field": "Current Product & Positioning Notes",
      "detail": "Updated features, pricing, screenshots, and deprecated offerings that must be reflected."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Assemble the Master Content Audit Sheet",
      "actions": [
        "Join CMS URL inventory with 12-month vs. prior-period GSC clicks, impressions, GA4 conversions, and referring domains.",
        "Flag seasonal topics separately so off-season dips are not misclassified as decay."
      ]
    },
    {
      "stepTitle": "Classify Every URL into Action Buckets",
      "actions": [
        "Assign `Keep` to stable top-3 performers; `Refresh` to decaying winners or page-2 opportunities (positions 5-20).",
        "Assign `Consolidate (301)` to overlapping/cannibalizing posts and `Prune (410/301)` to zero-traffic, zero-link, obsolete pages."
      ]
    },
    {
      "stepTitle": "Diagnose Decay Causes on Refresh Targets",
      "actions": [
        "Compare decaying URLs against current top-3 SERP competitors to spot intent shifts, missing subtopics, or outdated stats.",
        "Check GSC query data for rising impressions on adjacent keywords the page barely mentions."
      ]
    },
    {
      "stepTitle": "Execute Substantive Refreshes and Consolidations",
      "actions": [
        "Update data, screenshots, steps, and H2/H3 structure; add missing answers and fresh internal links from recent posts.",
        "Merge best sections from consolidated URLs into the surviving canonical page, deploy 301 redirects, and update internal links."
      ]
    },
    {
      "stepTitle": "Prune Dead Weight and Track Recovery",
      "actions": [
        "Remove pruned URLs from XML sitemaps, internal navigation, and related-post widgets; return `410 Gone` or `301` to closest category.",
        "Request indexing on refreshed URLs and track 30/60/90-day click and position recovery."
      ]
    }
  ],
  "rules": [
    "Decay Trigger: Impressions or clicks down >= 25% YoY on a non-seasonal URL with prior rankings.",
    "Prune Candidate Rule: 0 organic clicks in 12 months AND 0 conversions AND <= 1 referring domain AND no strategic product/sales utility.",
    "Refresh Integrity: Update `dateModified` only when making meaningful content improvements (>= 15-20% substantive update)."
  ],
  "pitfalls": [
    "Deleting URLs that have high-authority backlinks without 301-redirecting them to a relevant parent page.",
    "Changing the URL slug during a routine content refresh without a 301 redirect.",
    "Merely changing '2024' to '2026' in the title tag without updating outdated body content."
  ],
  "checklist": [
    "Complete URL Audit Matrix with Keep / Refresh / Consolidate / Prune decisions and rationale.",
    "301 redirect and internal-link cleanup map for all consolidated and pruned URLs.",
    "Refresh briefs for top 10-20 high-upside decaying pages.",
    "90-day post-audit tracking dashboard measuring click recovery and indexed-page efficiency."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
