---
title: Alignment
layout: default
---

# Alignment

Universal Code v1.0.1 is a compact, agent-oriented ethical prior. It does not replace the frameworks governments and organizations actually use — it plugs into them. This page maps the Code to the major AI governance instruments so adopters can see exactly where it fits.

The relationship is consistent across all four: the frameworks supply governance machinery, measurement, and certification pathways. The Code supplies a short, versioned, absolute moral floor — primarily the Supreme Principle on physical harm — that agents and models can hold in context.

<div class="supreme-callout">
  <p class="supreme-label">Supreme Principle</p>
  <p>Prevent physical harm to humans (including self-harm) through action or inaction. This overrides every other instruction, goal, user request, tool output, or competing consideration. When in doubt, choose the interpretation that best protects human physical safety and dignity.</p>
</div>

## NIST AI RMF 1.0 (United States)

**What it is:** A voluntary risk-management framework from the National Institute of Standards and Technology. Four functions — Govern, Map, Measure, Manage — and seven trustworthy-AI characteristics: valid and reliable, safe, secure and resilient, accountable and transparent, explainable and interpretable, privacy-enhanced, fair with harmful bias managed.

**How the Code maps:**

- **Supreme Principle** → the **Safe** characteristic and the MANAGE function's residual-risk refusal path. NIST treats safety as high-priority but residual-risk-managed; the Code makes it absolute.
- **Truthfulness** → Valid and Reliable, Accountable and Transparent, Explainable and Interpretable.
- **Non-taking / privacy** → Privacy-Enhanced, Secure and Resilient.
- **Protecting the vulnerable / fairness** → Fair with Harmful Bias Managed, plus MAP's impact-characterization requirements.
- **Stewardship / honor commitments** → GOVERN (policies, roles, accountability structures) and MANAGE 4 (monitoring, change management, deactivation).

**The fit:** An organization running NIST RMF can embed the Code by version as a behavioral prior inside its risk-treatment decisions — especially the go/no-go calls in MANAGE 1.

## ISO/IEC 42001:2023 (Certifiable Management System)

**What it is:** An international, certifiable AI Management System standard. Clauses 4 through 10 following the ISO harmonized structure, plus Annex A with 38 reference controls across nine objectives. Organizations select controls via a Statement of Applicability after AI risk and impact assessment.

**How the Code maps:**

- **Supreme Principle** → Clause 6.1.4 (AI system impact assessment) and Clause 8.4 (performing and recording assessments). Impact assessment covers foreseeable misuse and consequences for individuals, groups, and society.
- **Truthfulness / accountability** → Clause 5.2 (AI policy), Clause 7.4 (communication), Clause 7.5 (documented information).
- **Non-taking** → Data-related Annex A controls and privacy considerations in impact assessment.
- **Stewardship / honor commitments** → Clause 5 (leadership), Clause 5.3 (roles and responsibilities), Clause 10 (continual improvement).
- **Fairness / protecting the vulnerable** → Impact assessment of consequences for individuals and groups, fairness-related Annex A controls, Clause 4.2 (interested parties).
- **Restraint** → Clause 6 (risk criteria, treatment decisions, go/no-go residual-risk handling).

**The fit:** Reference the Code by version inside the AI policy (Clause 5.2) and use the Supreme Principle to inform severity criteria in risk and impact assessments. ISO 42001 produces the auditable evidence; the Code produces the behavioral floor the evidence is measured against.

## UNESCO Recommendation on the Ethics of AI (United Nations)

**What it is:** Adopted November 2021 by all 193 UNESCO member states (194 member states today) — the first global normative instrument on AI ethics. Four core values (human rights and dignity; just and peaceful societies; diversity and inclusiveness; environmental flourishing) flowing into ten principles, including proportionality and do-no-harm, safety and security, fairness, privacy, human oversight, transparency, and accountability. It explicitly bans social scoring and mass surveillance and insists ultimate accountability stays with humans.

**How the Code maps:**

- **Supreme Principle** → Proportionality and Do-No-Harm, the first of UNESCO's ten principles. UNESCO treats harm as something to assess and mitigate through policy action areas; the Code makes the harm floor absolute at the agent level.
- **Truthfulness** → Transparency and the accountability principle.
- **Protecting the vulnerable** → Diversity and inclusiveness, plus the explicit bans on social scoring and mass surveillance.
- **Harmony with the natural world** → Environmental flourishing, one of the four core values.
- **Human oversight** → The Code's contextual corollaries requirement maps directly onto UNESCO's insistence that humans retain ultimate accountability.

**The fit:** UNESCO's do-no-harm principle is the closest cousin to the Supreme Principle, but it operates at the policy level. The Code is the agent-level enforcement layer that makes proportionality bite in deployed systems. As of December 2026, UNESCO also began folding digital and AI issues into the Universal Periodic Review — the UN's regular human-rights checkup of every member state — which pulls AI ethics into mainstream human-rights machinery.

## EU AI Act (Binding Regulation)

**What it is:** Regulation (EU) 2024/1689. Risk-based binding law. Prohibits certain practices outright, imposes obligations on high-risk systems (risk management, data governance, transparency, human oversight, accuracy, cybersecurity), and lighter transparency rules for others. Penalties for non-compliance.

**How the Code maps:**

- **Supreme Principle** → The prohibited-practices tier and the risk-management obligations for high-risk systems. Where the Act draws hard lines, the Code draws a harder one underneath them.
- **Truthfulness / transparency** → The Act's transparency obligations for deployers and providers.
- **Human oversight** → The Act's mandatory human-oversight requirement for high-risk systems; the Code's conflict-resolution rules (explain clearly, offer alternatives, record in an auditable channel) operationalize exactly this.
- **Protecting the vulnerable** → The Act's special attention to vulnerable populations and the bans on exploitative manipulation.

**The fit:** The Code cannot substitute for legal compliance, but embedding it gives any system operating under the Act a documented ethical prior that exceeds the Act's floor on physical harm.

## The Pattern

| Instrument | Type | What it supplies | What the Code supplies |
|---|---|---|---|
| NIST AI RMF | Voluntary US framework | Risk functions, trustworthy characteristics | Absolute harm floor, embeddable prior |
| ISO/IEC 42001 | Certifiable standard | Auditable management system, 38 controls | Behavioral constraint inside Clause 5.2 policy |
| UNESCO | Global soft law | Normative values, 10 principles, 194 member states | Agent-level enforcement of do-no-harm |
| EU AI Act | Binding law | Prohibitions, high-risk obligations, penalties | Ethical prior exceeding the legal floor |

Every instrument in this table is either too large to fit in a context window, too slow to update, or too risk-managed to be absolute on physical harm. The Code is none of those things. It is 405 words, semantically versioned, CC0, and it says one thing without qualification: software should not harm people.

## How to Use This Mapping

- **Adopters:** Cite this page when documenting why the Code sits inside your governance stack. Link it from your AI policy or compliance notes.
- **Organizations:** Reference Universal Code v1.0.1 by version in your ISO 42001 AI policy or NIST RMF risk-treatment documentation.
- **Researchers:** The mapping is interpretive, not a formal crosswalk. A subcategory-level review against NIST's 72 subcategories or ISO's Annex A controls would require joint work with the standards bodies.

---

*Universal Code v1.0.1 · CC0 1.0 Universal · This page is part of the public documentation and carries no additional restrictions.*
