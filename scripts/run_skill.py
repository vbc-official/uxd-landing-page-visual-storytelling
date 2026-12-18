#!/usr/bin/env python3
"""Python runner and input validator for uxd-landing-page-visual-storytelling."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "293",
  "slug": "uxd-landing-page-visual-storytelling",
  "title": "Structuring Above-the-Fold Hero Sections and Proof Hierarchy",
  "description": "Designs high-converting landing pages with clear above-the-fold value propositions, purposeful visual hierarchy, social proof placement, and narrative section pacing.",
  "category": "UI/UX & Design Systems",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Audience & Pain Point",
      "detail": "Primary visitor persona, their current alternative, and top desired outcome."
    },
    {
      "field": "Primary & Secondary CTAs",
      "detail": "Main conversion goal (Start free trial, Book demo) and low-friction fallback (Watch 2-min demo)."
    },
    {
      "field": "Proof Assets",
      "detail": "Customer logos, quantified metrics, case studies, G2/review badges, or security certifications."
    },
    {
      "field": "Visual Assets",
      "detail": "Product screenshots, short looping demos, or architectural diagrams."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Craft the Above-the-Fold Hero Architecture",
      "actions": [
        "Structure the hero with: Eyebrow/Audience tag (optional) -> Specific Outcome Headline (<= 10 words) -> 1-2 line Subheadline (how it works) -> Primary + Secondary CTA -> Risk reducer ('No credit card required').",
        "Pair with a crisp, readable product visual positioned cleanly within the initial 1280x720 / 1440x900 viewport."
      ]
    },
    {
      "stepTitle": "Anchor Immediate Social Proof",
      "actions": [
        "Place a muted, balanced customer logo strip or quantified adoption metric directly below the hero fold.",
        "Match proof to persona (e.g., engineering logos for developer tools, compliance badges for fintech)."
      ]
    },
    {
      "stepTitle": "Sequence the Problem-Solution Narrative",
      "actions": [
        "Follow hero + proof with 3-4 scannable value pillars alternating text and focused product UI crops (zoomed into the exact feature, not tiny full-screen screenshots).",
        "Highlight concrete before/after workflows or time/cost savings."
      ]
    },
    {
      "stepTitle": "Integrate Deeper Proof & Objection Handling",
      "actions": [
        "Place specific, attributed testimonials (name, role, company, quantified outcome) near mid-page and final CTAs.",
        "Add an integration ecosystem grid or FAQ section to resolve technical and procurement questions."
      ]
    },
    {
      "stepTitle": "Design the Closing CTA Band & Responsive Flow",
      "actions": [
        "End with a high-contrast closing CTA band reiterating the core promise and primary action.",
        "Verify mobile stacking order puts headline + CTA before oversized decorative graphics."
      ]
    }
  ],
  "rules": [
    "5-Second Clarity Formula: [Outcome Verb] + [Target Object/Workflow] + [Without Key Pain] (e.g., 'Automate month-end close in hours, not spreadsheets').",
    "CTA Hierarchy: Maximum 1 primary filled CTA and 1 secondary ghost/link CTA in the hero; never 3+ competing buttons.",
    "UI Crop Rule: Show zoomed, legible 1.2x-1.5x product crops with subtle callouts instead of unreadable full-screen 1440px screenshots."
  ],
  "pitfalls": [
    "Writing vague poetic headlines ('Reimagine the future of work') that force visitors to guess what the software actually does.",
    "Burying the primary CTA below a giant 900px hero illustration on standard laptops.",
    "Using unattributed generic quotes ('Great product! - John D.') that feel fabricated."
  ],
  "checklist": [
    "Full-page narrative wireframe from Hero to Closing CTA with section-by-section goals.",
    "Above-the-fold copy & visual composition passing the 5-second clarity check on 1280x720 and 375x812.",
    "Proof placement map pairing logos, metrics, and attributed testimonials with conversion points.",
    "Performance & asset checklist (hero image LCP optimization, legible UI crops, zero auto-playing noisy video)."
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
