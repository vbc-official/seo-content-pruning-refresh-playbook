# Auditing Content Decay, Pruning Dead Pages, and Refreshing Winners (Đánh giá suy giảm nội dung, cắt tỉa trang chết và làm mới bài thắng thế)

> **Category / Danh mục:** SEO, Content & Copywriting | **Repository:** `vbc-official/seo-content-pruning-refresh-playbook` | **License:** MIT

- **EN:** Evaluates historical organic performance to classify URLs into Keep, Refresh, Consolidate, or Prune buckets, recovering lost rankings and eliminating dead-weight crawl bloat.
- **VI:** **Đánh giá suy giảm nội dung, cắt tỉa trang chết và làm mới bài thắng thế** - Phân tích hiệu suất organic lịch sử để phân loại URL thành nhóm Giữ nguyên, Làm mới, Hợp nhất hoặc Loại bỏ, giúp khôi phục thứ hạng sụt giảm và giảm phình chỉ mục.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Auditing Content Decay, Pruning Dead Pages, and Refreshing Winners** (**Đánh giá suy giảm nội dung, cắt tỉa trang chết và làm mới bài thắng thế**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Organic traffic has plateaued or declined across older blog posts published 12+ months ago.
- A site has hundreds of legacy posts with zero clicks, zero backlinks, and outdated product positioning.
- Running a semi-annual content audit to reallocate editorial budget toward highest-ROI refreshes.
- Recovering from helpful-content or core-update traffic drops caused by accumulated thin or redundant posts.

**Sample Prompts (EN / VI):**
- *"Use `seo-content-pruning-refresh-playbook` to execute Auditing Content Decay, Pruning Dead Pages, and Refreshing Winners for my current project."*
- *"Áp dụng skill `seo-content-pruning-refresh-playbook` (Đánh giá suy giảm nội dung, cắt tỉa trang chết và làm mới bài thắng thế) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Auditing Content Decay, Pruning Dead Pages, and Refreshing Winners."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Refreshing a decaying page sitting at positions 4-15 typically delivers faster ROI than publishing a brand-new post from scratch.
- Never delete a URL blindly: check backlinks, conversions, internal links, and seasonal traffic before pruning or redirecting.
- Consolidate overlapping weak pages into one stronger canonical asset via 301 redirect rather than keeping fragmented drafts.
- A true content refresh updates substance, accuracy, examples, and SERP fit, not just the publish-year in the title.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **12-16 Month Performance Data** | Google Search Console clicks/impressions/position trends and GA4 organic sessions + conversions per URL. |
| **Backlink & Authority Metrics** | Referring domains count per URL from Ahrefs, Semrush, or Search Console Links report. |
| **URL Publication & Update Dates** | CMS inventory showing publish dates, last modified dates, word counts, and categories. |
| **Current Product & Positioning Notes** | Updated features, pricing, screenshots, and deprecated offerings that must be reflected. |

**Sample JSON Payload (`input.json`):**
```json
{
  "12-16 Month Performance Data": "<Google Search Console clicks/impressions/positio>",
  "Backlink & Authority Metrics": "<Referring domains count per URL from Ahrefs, Sem>",
  "URL Publication & Update Dates": "<CMS inventory showing publish dates, last modifi>",
  "Current Product & Positioning Notes": "<Updated features, pricing, screenshots, and depr>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Assemble the Master Content Audit Sheet
  - Join CMS URL inventory with 12-month vs. prior-period GSC clicks, impressions, GA4 conversions, and referring domains.
  - Flag seasonal topics separately so off-season dips are not misclassified as decay.

### Step 2: Classify Every URL into Action Buckets
  - Assign `Keep` to stable top-3 performers; `Refresh` to decaying winners or page-2 opportunities (positions 5-20).
  - Assign `Consolidate (301)` to overlapping/cannibalizing posts and `Prune (410/301)` to zero-traffic, zero-link, obsolete pages.

### Step 3: Diagnose Decay Causes on Refresh Targets
  - Compare decaying URLs against current top-3 SERP competitors to spot intent shifts, missing subtopics, or outdated stats.
  - Check GSC query data for rising impressions on adjacent keywords the page barely mentions.

### Step 4: Execute Substantive Refreshes and Consolidations
  - Update data, screenshots, steps, and H2/H3 structure; add missing answers and fresh internal links from recent posts.
  - Merge best sections from consolidated URLs into the surviving canonical page, deploy 301 redirects, and update internal links.

### Step 5: Prune Dead Weight and Track Recovery
  - Remove pruned URLs from XML sitemaps, internal navigation, and related-post widgets; return `410 Gone` or `301` to closest category.
  - Request indexing on refreshed URLs and track 30/60/90-day click and position recovery.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Decay Trigger: Impressions or clicks down >= 25% YoY on a non-seasonal URL with prior rankings.
- Prune Candidate Rule: 0 organic clicks in 12 months AND 0 conversions AND <= 1 referring domain AND no strategic product/sales utility.
- Refresh Integrity: Update `dateModified` only when making meaningful content improvements (>= 15-20% substantive update).

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Deleting URLs that have high-authority backlinks without 301-redirecting them to a relevant parent page.
- [!] Changing the URL slug during a routine content refresh without a 301 redirect.
- [!] Merely changing '2024' to '2026' in the title tag without updating outdated body content.

### Verification Checklist
- [ ] Complete URL Audit Matrix with Keep / Refresh / Consolidate / Prune decisions and rationale.
- [ ] 301 redirect and internal-link cleanup map for all consolidated and pruned URLs.
- [ ] Refresh briefs for top 10-20 high-upside decaying pages.
- [ ] 90-day post-audit tracking dashboard measuring click recovery and indexed-page efficiency.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/seo-content-pruning-refresh-playbook.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\seo-content-pruning-refresh-playbook` (Windows) or `~/.gemini/config/plugins/seo-content-pruning-refresh-playbook` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/seo-content-pruning-refresh-playbook/` into `.agents/skills/seo-content-pruning-refresh-playbook` or `.claude/skills/seo-content-pruning-refresh-playbook`.

### Repository Layout / Cấu trúc tệp
```text
seo-content-pruning-refresh-playbook/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/seo-content-pruning-refresh-playbook/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
