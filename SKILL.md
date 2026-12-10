---
name: sci-paper-writing
description: >-
  Architect, draft, polish, translate, and audit publication-grade scientific
  manuscripts (Nature, Cell, Science, Cancer Cell, Nature Medicine, Immunity,
  Nature Methods standard) across ALL nine manuscript components: Title,
  Abstract, Introduction, Results, Results Subheadings, Discussion, Figure
  Captions, Methods / STAR Methods, and Cover Letter. Empirically distilled
  from 2,725 titles, 1,464 full-text 2025-2026 high-impact biomedical/oncology
  articles, 2,990 CNS figure captions, and 307 CNS Methods/STAR Methods,
  benchmarked against Nature, MIT/Harvard, Science, and Elsevier editorial
  standards. Use whenever designing manuscript storyline from Results,
  choosing Title/Abstract/Intro/Discussion framing, drafting or polishing any
  manuscript section with authentic CNS grammar/verbs/transitions, writing a
  Cover Letter, or auditing a manuscript before submission.
---

# `sci-paper-writing` — Full-Manuscript CNS Scientific Writing Skill

Empirically distilled from **6,665** oncology titles, **5,667** Results/Figure maps, **1,960** full-text CNS manuscripts (`1,464` 2025–2026 + `496` 2020–2024 hold-out), **2,990** captions, and **307** Methods/STAR★METHODS sections.

- **Single Ground-Truth Hierarchy**: Published 2020–2026 CNS literature (`14`, `15`, `16`) ALWAYS overrides generic writing blogs. Load ONLY the reference file(s) needed for the active section/mode.

---

## Four Operating Modes

### Mode A — Storyline Architect (From Results / Outline / Revision)
1. **Lock Pre-Writing Spine, Firewall & Glossary ([16](./references/16-full-results-corpus-and-anti-stiffness-id.md) Part 0)**:
   - **Zero-Assay 7-Sentence Story Spine**: Distill the paper into `≤ 7` plain biological sentences with zero assay/tool/dataset/stat names.
   - **Wet-Lab Perturbation Firewall**: Tag every mechanistic claim `[WET-LAB PERTURBED]` (causal verbs allowed in Title/Abstract/Results) vs `[OMICS/SPATIAL OBSERVED]` (co-expression/spatial co-enrichment ONLY in Results; hedged hypothesis ONLY in Discussion).
   - **Pre-Writing Concept Glossary (+ Schematic Trigger)**: Map algebraic scores, normalization units, spatial zones, and un-subdivided lineage markers to ONE biological term defined once (depict complex zones in a compact vector schematic via `sci-plot`).
2. **Match Entry Point, Gap, Novelty & Live Local Corpus**: Run `python scripts/audit_manuscript.py match-storyline --file notes.md` ([12](./references/12-oncology-storyline-and-gap-playbooks.md), [13](./references/13-novelty-engineering-and-reviewer-defense.md)). **Auto-probe local corpus first**: run `python scripts/query_local_corpus.py status`; whenever configured (`READY`), **automatically** run `learn --file notes.md --journal <target>` (plus `results-plan` / `argument` as needed) to ground subheadings, Main↔Supp splits, and Intro Gaps in real peer papers before locking the outline (if unconfigured, silently fall back to built-in `references/`).
3. **Classify Archetype & Target Journal**: Lock 1 of 5 archetypes ([00](./references/00-strategic-narrative-design.md)) and journal profile (`general` `~6,000w` default when unspecified, or exact journal in [15](./references/15-journal-format-and-standards-matrix.md)). Reverse-engineer Title (3 ranked options), Abstract, reverse-pruned Intro funnel, `6–7` Results subheadings, and 4-layer Discussion from Results.

### Mode B — Two-Pass Corpus-First Drafting & Humanization
1. **Pass 1 (Biological Story + Corpus-First Draft)**: Load target section reference(s) + [08](./references/08-comprehensive-phrasebank-and-collocations.md) (Scenarios 19–25) + [16](./references/16-full-results-corpus-and-anti-stiffness-id.md) (Part 0 + `M1–M14`). When a local corpus is `READY`, query `query_local_corpus.py corpus --query "<biology>" --section R/I/D --context` for live peer phrasing and candidate PMIDs. Structure Results around the **5 Inquiry Beats** (embedded declarative inquiry — zero `?`), **85/10/5 quota** (`85%` biology, `≤10%` method framing, `≤5%` QC), and verified caption/Methods blocks ([06](./references/06-figure-captions.md), [07](./references/07-methods-and-star.md)).
2. **Pass 2 (Read-Aloud Humanization, De-clutter & Audit)**: Split overloaded sentences (`>38w` Results, `>32w` Disc, `>41w` Abs, `>45w` Intro, `>75w` Methods; target crisp `18–24w` single-assay sentences); apply Headline-Numbers-Only & Paired-Stat Law, 6-Layer Abstraction Pyramid, and 10 Data-Report Tell cleanup ([14](./references/14-anti-ai-prose-stat-restraint-and-rule-harmony.md), [16](./references/16-full-results-corpus-and-anti-stiffness-id.md)); purge Markdown backticks `` ` `` and defensive shields; preserve strict invariants (verified stats, `n`, ethics IDs, sequential ref/panel order). During interactive section-by-section polishing, present one round at a time and await explicit user approval before writing to `.md`/`.docx`. Iterate `audit_manuscript.py audit` (and `sync-figures` once PDFs exist) until clean.

### Mode C — Automated Audit, Figure-Text Sync & Scaffolding
```bash
python scripts/audit_manuscript.py audit --section all --journal general --file manuscript.md
python scripts/audit_manuscript.py audit --section all --journal nat_commun --file manuscript.md
python scripts/audit_manuscript.py sync-figures --figures-dir figs_pdf/ --legends legends.md --manuscript manuscript.md
python scripts/audit_manuscript.py scaffold --archetype mechanistic --journal cancer_cell
```

### Mode D — Data/Results-Doc → Millimeter Figure Packing → Full Manuscript (`sci-plot` Linkage)
Follow [11](./references/11-results-to-manuscript-and-figure-packing.md): extract atomic verified findings (zero fabrication; `[TODO]` if missing) → triage Main vs ED/Supp with strict `1-Panel = 1-Unique-Letter` (`90.4%`), `35–55%` real-visual Hero zones, and **BioRender-First Schematic Slots** (assign exact panel letters for study design, assay timelines, spatial workflows & working models FIRST, insert synchronized Results citations + display-only legend entries immediately, and reserve exact `1:1 mm` placeholder frames in `sci-plot` rather than crude code text-boxes) → run `python scripts/audit_manuscript.py plan-figures --journal <target> --input draft_storyboard.json --rebalance --out final_storyboard.json` until `0 OVERFLOW` → expand synchronized manuscript and pass exact `(w_mm, h_mm)` specs to `sci-plot`.

---

## Thirteen Non-Negotiable CNS Laws (SSOT Pointers)

1. **Titles** ([01](./references/01-title-and-abstract.md)): *Nature* `~9w / 0% colons`, *Science* `~10w / 0%`, *Cell/Cancer Cell* `11–12w` causal clause, *Nat Med* `~14w / 46% clinical colon`, *Nat Methods* `ToolName: ...`; `0–1` acronym, zero `"Study on..."` or internal codes.
2. **Abstracts** ([01](./references/01-title-and-abstract.md)): *Nature* `~200w`, *Nat Med* `~218w`, *Nature* sisters / *Cell* `≤150w`, *Science* `≤125w`; `~50%` findings, `≤1s` methods, `0` raw `P`/stat equations (`98.2%`), `≥60–75%` Title signature-term recall, conceptual tech class only (zero model brand names, exact `µm`, or 6-digit counts).
3. **Introduction** ([02](./references/02-introduction.md)): `3–4` paras reverse-pruned to Results' 2–3 core entities (`≤6–7` acronyms/100w); zero `"few studies"` weak gaps (`1.1%`); `55/31/15%` Present/Past/Pres-Perf; conceptual P4 preview (zero `µm`/backbone specs).
4. **Results Subheadings** ([03](./references/03-results-and-subheadings.md)): `6–7` domino modules (*Nature* `5–7w` phrase; *Cell* `10–12w` active clause).
5. **Inline Figure Citations, Past Tense, Results Micro-Discussion & Domino Handoffs** ([03](./references/03-results-and-subheadings.md), [09](./references/09-citation-and-reference-architecture.md)): Parenthetical `(Fig. 1a)` (`765:1`, NEVER `"Fig. 1a shows"`); Simple Past (`4.9:1`); avoid `data not shown` (`2.9%`). **Results is a chained biological story, NOT disconnected plot blocks**: weave **`0.5–1` sentence micro-discussions** (`≥0.6–1.3/1kw` reasoning; `29.1%` of all paper refs in Results) for literature-grounded inquiry, prior-study concordance/contrast, and biological meaning; close **`≥50–85%` of Results subsections (`H1..Hk`)** with a varied **1-sentence mini-summary (`小总结`)** setting up the next tension, and open **`≥60%` of `H2..Hk`** by catching that baton in 1 clause (`M14`).
6. **4-Tier Certainty Verb Ladder** ([03](./references/03-results-and-subheadings.md)): Match verb strictly to evidence tier (`demonstrated/rescued` > `showed/identified` > `indicated/suggested` > `associated with`); avoid `"proved"`.
7. **Elevated Discussion** ([04](./references/04-discussion.md)): MIT/Harvard 5 blocks; zero raw stats in P1 (`99.6%`); concise rhythm (`20–26w` med, formulaic openers `≤18%`, max `1` `First/Second` para); `+10–14` NEW refs; **Strategic Limitations (`2–3` major scope boundaries ONLY — prospective validation / next-stage extension — with minimal impact on core Results reliability; ZERO minor technical details or self-sabotage**; Cell Press requires `Limitations of the study`); zero `µm` ranges or multi-cohort roll-calls.
8. **Cover Letter** ([05](./references/05-cover-letter.md)): `300–500w` (`1` page), targeted Editor greeting, strategic advance (never paste Abstract), 1–2 recent target-journal citations, 4 compliance statements, zero hype.
9. **Figure Captions** ([06](./references/06-figure-captions.md)): `5:1` `-ing` syntax, exact journal style (`Fig. 1 |` UK `≤350w` vs `Figure 1.` US), `n` + unit, boxplot/error-bar anatomy, two-sided + FDR, verified scale bars only; **display-only panel descriptions** (`97.9%` of `24,447` CNS captions NEVER narrate Results findings/conclusions in `a, b, c...`; `99.7%` NEVER list inline `HR/AUC/ρ` outcomes — stats live on figure panels & Source Data); zero preprocessing tools (`decontX/VALIS`), `Panel 2`, raw `ptXX` IDs, 6-digit counts, or `Unbiased NxN` jargon (`0.00%`).
10. **Concise Reproducible Methods** ([07](./references/07-methods-and-star.md) Part 0): `9.89:1` past-passive; *Nature* (`Nat Commun/Nat Cancer` `2.5–4.2k w`, med `20w`/sent) vs *Cell* STAR+KRT vs *Science*; **3-Tier Compression Law** (keep ethics/versions/non-defaults explicit; compress standard kits/pipelines via `"according to the manufacturer's instructions"` / `"as previously described"` / `"with default parameters"`; offload routine `cat. no.` [`≤1.5/1kw` inline], sample-ID lists & 10+-cohort tables to Supp Tables/code repo).
11. **Reference Waterfall & Live Retrieval Linkage** ([09](./references/09-citation-and-reference-architecture.md)): `Med = 62` Main refs (`Intro 20–24`, `Results +21–32`, `Disc +11–15`, `Methods +12–25`); `95%` `1–3` refs/anchor, sequential numbering, `0` orphans, zero fabricated citations. **Active Resolution**: when literature-search tools are available in the environment (PubMed/CrossRef/Scopus MCP, `nature-academic-search`/`nature-citation` skills, `search_web` DOI check, or local `query_local_corpus.py` PMID index), **actively invoke them** to resolve `[CITE: ...]` slots into verified primary references (real Authors, Journal, Year, PMID/DOI); keep `[CITE: topic]` placeholders only when no search tool is available or user requests a placeholder draft.
12. **Corpus-First Realism, Pure-Prose Budgets & Readability** ([08](./references/08-comprehensive-phrasebank-and-collocations.md), [14](./references/14-anti-ai-prose-stat-restraint-and-rule-harmony.md), [15](./references/15-journal-format-and-standards-matrix.md)): Retrieve positive CNS phrasing first; hit journal raw & pure-prose floors (`general ~6,000w / ≥4,600w pure`, paren share `≤18%`); enforce all-sentence opener diversity, `CV 0.44–0.55`, generalized defensive cap `≤4.5–5.5/1k`, compound cap `≤32/1k`, buzzword cap `≤3.0/1k`, zero direct `?` rhetorical questions, zero backticks, and `sync-figures` alignment (25-pair Conflict Matrix in `14`).
13. **Storytelling DNA, Top Iron Rule ("In Tumours, Never On Images"), Abstraction Pyramid & Firewalls** ([14](./references/14-anti-ai-prose-stat-restraint-and-rule-harmony.md), [16](./references/16-full-results-corpus-and-anti-stiffness-id.md) Part 0):
    - **TOP IRON RULE (`0.00%` violations in 200 CNS Results)**: Biology happens **inside tumours, the TME, malignant nests, vessels, or patients** — NEVER `"on multiplex images"`, `"in scRNA-seq profiles/data"`, or `"CR biopsies exhibited..."`; put cells/tumours/niches/patients in grammatical subject slots and cite assays strictly as *how* it was measured!
    - Lock the 7-Sentence Story Spine, Wet-Lab Perturbation Firewall, and Concept Glossary; keep tour-guide openers `≤10–12%`, QC `≤5–6%` (`85/10/5`), bio-to-stat verbs `≥0.45`, reasoning `≥0.5–1.3/1k`.
    - **Headline-Numbers-Only & Paired-Stat**: `decimals ≤11–14/1k`, `µm ≤12`, zero `CPM/TPM/UMI`, `within ≤`, or 4+-row recitals; pair every inline inferential effect size (`HR/OR/ρ/C-index`) with `P` or `95% CI`; frame null/neutral findings calmly as biological specificity.
    - **6-Layer Abstraction Pyramid & Senior-PI Prose Hygiene**: Keep Results free of mid-sentence colons (`:`), 4–5 pre-modifier noun stacks, `*GENE*+` (use upright `+`/`-` for proteins, `*GENE*-expressing` / `*GENE*-low` for italic genes), wet-lab durations (`for 72 h`), QC covariates (`matched for sequencing depth`), repeated platform brands, hardware specs (`3T MRI`), mouse headcounts/oral routes, R-package roll-calls, DL/curve-fit jargon, `X of Y` spam, defensive badges, and subsection scope overclaims; define canonical single-lineage markers (`CD31+`, `α-SMA+`, `PanCK+`) ONCE (`≤2×`).

---

## Reference Library (Load On Demand)

| File | Load When Working On |
| :--- | :--- |
| [00-strategic-narrative-design.md](./references/00-strategic-narrative-design.md) | 5 Study Archetypes × 6 sections & end-to-end CNS blueprints |
| [01-title-and-abstract.md](./references/01-title-and-abstract.md) | Title, Abstract & companion micro-texts (`Highlights`, `In brief`, `Teaser`) |
| [02-introduction.md](./references/02-introduction.md) | 4-para reverse-pruned Intro funnel, 5 strong Gaps, 3-tense rules |
| [03-results-and-subheadings.md](./references/03-results-and-subheadings.md) | Subheadings, `(Fig. 1a)` rule, 4-tier verb ladder, Results taboos |
| [04-discussion.md](./references/04-discussion.md) | MIT/Harvard 5-block Discussion, rhythm/anti-template rules, Limitations |
| [05-cover-letter.md](./references/05-cover-letter.md) | 1-page Editor-focused Cover Letters & 4 compliance declarations |
| [06-figure-captions.md](./references/06-figure-captions.md) | Journal legend specs, 21 chart-type templates, cleanliness & scale-bar rules |
| [07-methods-and-star.md](./references/07-methods-and-star.md) | Nature Reproducible-Conciseness Law, Cell STAR+KRT, Science & 23 modules |
| [08-comprehensive-phrasebank-and-collocations.md](./references/08-comprehensive-phrasebank-and-collocations.md) | 1,960-paper verb matrices, positive CNS retrieval bank (Scenarios 1–25) |
| [09-citation-and-reference-architecture.md](./references/09-citation-and-reference-architecture.md) | 20-journal reference waterfall, `1–3` anti-stuffing & recency |
| [10-figure-and-supplement-architecture.md](./references/10-figure-and-supplement-architecture.md) | Main vs ED/Supp budgets, triage matrix & `Fig. 1–7` pairing |
| [11-results-to-manuscript-and-figure-packing.md](./references/11-results-to-manuscript-and-figure-packing.md) | Mode D millimeter figure packing (`plan-figures`) & `sci-plot` linkage |
| [12-oncology-storyline-and-gap-playbooks.md](./references/12-oncology-storyline-and-gap-playbooks.md) | 30-Entry-Point oncology encyclopedia (`match-storyline`) |
| [13-novelty-engineering-and-reviewer-defense.md](./references/13-novelty-engineering-and-reviewer-defense.md) | `X, rather than Y` novelty archetypes, `P1–P6` proof triangle & firewall |
| [14-anti-ai-prose-stat-restraint-and-rule-harmony.md](./references/14-anti-ai-prose-stat-restraint-and-rule-harmony.md) | **SSOT** for stat restraint, rhythm/burstiness bullseyes, anti-AI lexicon & 24-Pair Conflict Matrix |
| [15-journal-format-and-standards-matrix.md](./references/15-journal-format-and-standards-matrix.md) | **SSOT** for 18-dimension × 9-journal standards, pure-prose budgets & conversion checklists |
| [16-full-results-corpus-and-anti-stiffness-id.md](./references/16-full-results-corpus-and-anti-stiffness-id.md) | **SSOT** for Biological Storytelling Engine (Part 0 + 10 Data-Report Tells), `M1–M14` Atlas & Anti-Stiffness I/D |
| [scripts/audit_manuscript.py](./scripts/audit_manuscript.py) | CLI linter (`audit`, `sync-figures`, `match-storyline`, `scaffold`, `plan-figures`) |
| [scripts/query_local_corpus.py](./scripts/query_local_corpus.py) | Auto-probed local-corpus bridge (`status`, `learn`, `results-plan`, `argument`, `corpus`) |
