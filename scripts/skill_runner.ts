import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
