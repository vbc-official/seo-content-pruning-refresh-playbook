---
name: seo-content-pruning-refresh-playbook
description: >-
  Use when: Organic traffic has plateaued or declined across older blog posts published 12+ months ago. Evaluates historical organic performance to classify URLs into Keep, Refresh, Consolidate, or Prune buckets, recovering lost rankings and eliminating dead-weight crawl bloat. Produces: Complete URL Audit Matrix with Keep / Refresh / Consolidate / Prune decisions and rationale. | Kích hoạt khi cần: Đánh giá suy giảm nội dung, cắt tỉa trang chết và làm mới bài thắng thế - Phân tích hiệu suất organic lịch sử để phân loại URL thành nhóm Giữ nguyên, Làm mới, Hợp nhất hoặc Loại bỏ, giúp khôi phục thứ hạng sụt giảm và giảm phình chỉ mục..
---

# Auditing Content Decay, Pruning Dead Pages, and Refreshing Winners (Đánh giá suy giảm nội dung, cắt tỉa trang chết và làm mới bài thắng thế)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** SEO, Content & Copywriting | **Repository:** `vbc-official/seo-content-pruning-refresh-playbook`
> **VI Summary:** Phân tích hiệu suất organic lịch sử để phân loại URL thành nhóm Giữ nguyên, Làm mới, Hợp nhất hoặc Loại bỏ, giúp khôi phục thứ hạng sụt giảm và giảm phình chỉ mục.

## 1. When to Use / Khi nào kích hoạt
- Organic traffic has plateaued or declined across older blog posts published 12+ months ago.
- A site has hundreds of legacy posts with zero clicks, zero backlinks, and outdated product positioning.
- Running a semi-annual content audit to reallocate editorial budget toward highest-ROI refreshes.
- Recovering from helpful-content or core-update traffic drops caused by accumulated thin or redundant posts.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Refreshing a decaying page sitting at positions 4-15 typically delivers faster ROI than publishing a brand-new post from scratch.
- Never delete a URL blindly: check backlinks, conversions, internal links, and seasonal traffic before pruning or redirecting.
- Consolidate overlapping weak pages into one stronger canonical asset via 301 redirect rather than keeping fragmented drafts.
- A true content refresh updates substance, accuracy, examples, and SERP fit, not just the publish-year in the title.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **12-16 Month Performance Data** | Google Search Console clicks/impressions/position trends and GA4 organic sessions + conversions per URL. |
| **Backlink & Authority Metrics** | Referring domains count per URL from Ahrefs, Semrush, or Search Console Links report. |
| **URL Publication & Update Dates** | CMS inventory showing publish dates, last modified dates, word counts, and categories. |
| **Current Product & Positioning Notes** | Updated features, pricing, screenshots, and deprecated offerings that must be reflected. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Decay Trigger: Impressions or clicks down >= 25% YoY on a non-seasonal URL with prior rankings.
- Prune Candidate Rule: 0 organic clicks in 12 months AND 0 conversions AND <= 1 referring domain AND no strategic product/sales utility.
- Refresh Integrity: Update `dateModified` only when making meaningful content improvements (>= 15-20% substantive update).

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Deleting URLs that have high-authority backlinks without 301-redirecting them to a relevant parent page.
- [!] Changing the URL slug during a routine content refresh without a 301 redirect.
- [!] Merely changing '2024' to '2026' in the title tag without updating outdated body content.

### Verification Checklist
- [ ] Complete URL Audit Matrix with Keep / Refresh / Consolidate / Prune decisions and rationale.
- [ ] 301 redirect and internal-link cleanup map for all consolidated and pruned URLs.
- [ ] Refresh briefs for top 10-20 high-upside decaying pages.
- [ ] 90-day post-audit tracking dashboard measuring click recovery and indexed-page efficiency.
