# Structuring Above-the-Fold Hero Sections and Proof Hierarchy (Cấu trúc phần Hero đầu trang và phân cấp bằng chứng xã hội trên Landing Page)

> **Category / Danh mục:** UI/UX & Design Systems | **Repository:** `vbc-official/uxd-landing-page-visual-storytelling` | **License:** MIT

- **EN:** Designs high-converting landing pages with clear above-the-fold value propositions, purposeful visual hierarchy, social proof placement, and narrative section pacing.
- **VI:** **Cấu trúc phần Hero đầu trang và phân cấp bằng chứng xã hội trên Landing Page** - Thiết kế Landing Page tỷ lệ chuyển đổi cao với tuyên bố giá trị rõ ràng ngay màn hình đầu tiên, phân cấp thị giác có chủ đích, bố trí bằng chứng xã hội hợp lý và nhịp kể chuyện mạch lạc.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Structuring Above-the-Fold Hero Sections and Proof Hierarchy** (**Cấu trúc phần Hero đầu trang và phân cấp bằng chứng xã hội trên Landing Page**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Designing a product homepage, feature launch page, or B2B SaaS marketing landing page.
- Fixing high bounce rates where visitors cannot tell what the product does within 5 seconds.
- Structuring testimonials, customer logos, product UI previews, and CTAs into a cohesive story.

**Sample Prompts (EN / VI):**
- *"Use `uxd-landing-page-visual-storytelling` to execute Structuring Above-the-Fold Hero Sections and Proof Hierarchy for my current project."*
- *"Áp dụng skill `uxd-landing-page-visual-storytelling` (Cấu trúc phần Hero đầu trang và phân cấp bằng chứng xã hội trên Landing Page) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Structuring Above-the-Fold Hero Sections and Proof Hierarchy."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Pass the 5-Second Test: above the fold must answer What is this?, Who is it for?, and What do I do next? without scrolling.
- Pair concrete, outcome-focused headlines with real product visuals (annotated UI, interactive demo, or crisp diagram), not generic abstract blobs.
- Place credible social proof immediately adjacent to key claims and conversion CTAs.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Audience & Pain Point** | Primary visitor persona, their current alternative, and top desired outcome. |
| **Primary & Secondary CTAs** | Main conversion goal (Start free trial, Book demo) and low-friction fallback (Watch 2-min demo). |
| **Proof Assets** | Customer logos, quantified metrics, case studies, G2/review badges, or security certifications. |
| **Visual Assets** | Product screenshots, short looping demos, or architectural diagrams. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Audience & Pain Point": "<Primary visitor persona, their current alternati>",
  "Primary & Secondary CTAs": "<Main conversion goal (Start free trial, Book dem>",
  "Proof Assets": "<Customer logos, quantified metrics, case studies>",
  "Visual Assets": "<Product screenshots, short looping demos, or arc>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Craft the Above-the-Fold Hero Architecture
  - Structure the hero with: Eyebrow/Audience tag (optional) -> Specific Outcome Headline (<= 10 words) -> 1-2 line Subheadline (how it works) -> Primary + Secondary CTA -> Risk reducer ('No credit card required').
  - Pair with a crisp, readable product visual positioned cleanly within the initial 1280x720 / 1440x900 viewport.

### Step 2: Anchor Immediate Social Proof
  - Place a muted, balanced customer logo strip or quantified adoption metric directly below the hero fold.
  - Match proof to persona (e.g., engineering logos for developer tools, compliance badges for fintech).

### Step 3: Sequence the Problem-Solution Narrative
  - Follow hero + proof with 3-4 scannable value pillars alternating text and focused product UI crops (zoomed into the exact feature, not tiny full-screen screenshots).
  - Highlight concrete before/after workflows or time/cost savings.

### Step 4: Integrate Deeper Proof & Objection Handling
  - Place specific, attributed testimonials (name, role, company, quantified outcome) near mid-page and final CTAs.
  - Add an integration ecosystem grid or FAQ section to resolve technical and procurement questions.

### Step 5: Design the Closing CTA Band & Responsive Flow
  - End with a high-contrast closing CTA band reiterating the core promise and primary action.
  - Verify mobile stacking order puts headline + CTA before oversized decorative graphics.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- 5-Second Clarity Formula: [Outcome Verb] + [Target Object/Workflow] + [Without Key Pain] (e.g., 'Automate month-end close in hours, not spreadsheets').
- CTA Hierarchy: Maximum 1 primary filled CTA and 1 secondary ghost/link CTA in the hero; never 3+ competing buttons.
- UI Crop Rule: Show zoomed, legible 1.2x-1.5x product crops with subtle callouts instead of unreadable full-screen 1440px screenshots.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Writing vague poetic headlines ('Reimagine the future of work') that force visitors to guess what the software actually does.
- [!] Burying the primary CTA below a giant 900px hero illustration on standard laptops.
- [!] Using unattributed generic quotes ('Great product! - John D.') that feel fabricated.

### Verification Checklist
- [ ] Full-page narrative wireframe from Hero to Closing CTA with section-by-section goals.
- [ ] Above-the-fold copy & visual composition passing the 5-second clarity check on 1280x720 and 375x812.
- [ ] Proof placement map pairing logos, metrics, and attributed testimonials with conversion points.
- [ ] Performance & asset checklist (hero image LCP optimization, legible UI crops, zero auto-playing noisy video).

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/uxd-landing-page-visual-storytelling.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\uxd-landing-page-visual-storytelling` (Windows) or `~/.gemini/config/plugins/uxd-landing-page-visual-storytelling` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/uxd-landing-page-visual-storytelling/` into `.agents/skills/uxd-landing-page-visual-storytelling` or `.claude/skills/uxd-landing-page-visual-storytelling`.

### Repository Layout / Cấu trúc tệp
```text
uxd-landing-page-visual-storytelling/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/uxd-landing-page-visual-storytelling/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
