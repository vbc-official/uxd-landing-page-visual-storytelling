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
