# sci-paper-writing

An empirically distilled **Agent Skill** for architecting, drafting, polishing, and auditing **publication-grade biomedical & oncology manuscripts** (*Nature*, *Cell*, *Science*, *Cancer Cell*, *Nature Medicine*, *Immunity*, *Nature Methods* standard) across **all 9 manuscript sections + journal companion micro-texts**.

Distilled and out-of-time cross-validated across **2020–2026**:
- **6,665** high-impact tumor-omics titles (`2,725` 2025–2026 + `3,940` 2020–2024) & **1,960** full-text manuscripts (`1,464` 2025–2026 derivation + `496` 2020–2024 hold-out validation)
- **1,223** full-text Results chaining & citation-architecture audits (`562` HTML subheading trees / `3,955` subheadings; `1,009` total-ref budgets; `1,016` per-section citation splits; `65,117` dated references)
- **1,215** manuscript figure/subpanel architecture & Main-vs-Supplement content triage audits (`50,030` Main-only vs `22,709` Supp-only Results sentences; `3,965` Main vs `2,771` Extended Data captions)
- **2,990** CNS Figure Captions & **307** complete CNS Methods / STAR★METHODS sections
- Benchmarked against *Nature* Summary Paragraph, MIT/Harvard CommKit *Discussion*, *Science* *Introduction/Results*, and Elsevier Editor *Cover Letter* standards.

---

## Four Operating Modes

1. **Storyline Architect Mode (Reverse-Engineering from Results)**:
   - Given a set of Results / figures, classifies the paper into one of **5 empirical Study Archetypes** (*Mechanistic Axis + Perturbation*, *Clinical Biomarker / Immunotherapy*, *Single-Cell / Spatial Atlas Resource*, *Clonal Evolution / Metastasis*, *Computational / AI Method*), locks target journal constraints, and reverse-engineers:
     - **3 ranked Title options** calibrated to journal norms (*Nature* `9w / 0% colons`, *Nat Med* `46% clinical colon / 2.4% declarative`, *Immunity/Cancer Cell* `58–79% causal clause`, *Nat Methods* `38% ToolName: ...`)
     - **Abstract framing** (anti-methods-bloat `≤150w` / `200w`, ~50% findings, ≤1s methods)
     - **Reverse-pruned Introduction funnel** (`P1 10% → P2–P3 37% → Final 28%` entity back-propagation law; zero `"few studies"` weak gaps)
     - **6–7 Results Subheading Domino Chain** + `Fig. 1 → Fig. 7` Main-vs-Supplement Storyboard (`1:1` pairing)
     - **4-Layer Elevated Discussion** (99.6% zero raw-stat P1, paradox reconciliation, translational roadmap, constructive 3-part Limitations)
     - **30-Second Editor-Focused Cover Letter** (`300–500w`, 1 page)
2. **Section Drafting & Idiomatic Polishing Mode**:
   - Enforces authentic CNS grammar, tense discipline (`4.93:1` Results past tense; `5:1` `-ing` figure captions; `9.89:1` past-passive Methods), inline parenthetical figure citations (`765.3:1` `(Fig. 1a)` vs `"Fig. 1a shows"`), the **4-Tier Certainty Verb Ladder**, **5 Precision Verb Confusion Matrices**, **18 micro-scenario sentence & anti-AI CNS replacement banks** (distilled from `1,960` + `550` flagship papers), and **Human CNS Median-Bullseye** calibration.
3. **Automated Pre-Submission Audit, Figure-Text Sync & Scaffolding CLI (`scripts/audit_manuscript.py`)**:
   - Zero-dependency Python linter auditing any single section or full Markdown manuscript (`title`, `abstract`, `highlights`, `in_brief`, `intro`, `results`, `subheadings`, `discussion`, `cover_letter`, `caption`, `methods`, `all`), featuring the **Biological Storytelling DNA** scorecard, **Wet-Lab Perturbation Firewall**, **Headline-Numbers-Only & Paired-Stat Law** (zero tabular recitals, `µm` spam, `CPM/TPM/UMI`, or naked effect sizes), **Canonical Single-Lineage Marker-Prefix Restraint**, **All-Sentence Opener / Defensive-Clause / Compound-Modifier** lint, **Top-8 Overloaded Sentence Locator**, **Human CNS Median Scorecard**, and `sync-figures` (PDF-to-legend/manuscript numeric, chart-type & clipped-abbreviation verifier).
4. **Data/Results-Doc → Millimeter-Bounded Figure Packing → Full Manuscript Expansion (`sci-plot` Linkage!)**:
   - Turns raw data/results notes into an atomic evidence table, checks physical full-page millimeter budgets (*Nature* `180×220 mm`, *Cell* `174×215 mm`, *Science* `184×218 mm`) via `plan-figures --rebalance`, automatically demotes/splits/consolidates overflowing panels into paired Extended Data / Supplementary Figures (exporting a shared `final_storyboard.json` with exact `(w_mm, h_mm)` dimensions for `sci-plot`), and expands the locked storyboard into a synchronized full manuscript with zero fabricated statistics.

```bash
# Audit an entire Markdown manuscript (~6,000w default if no target journal, or exact per-journal thresholds)
python scripts/audit_manuscript.py audit --section all --journal general --file manuscript.md
python scripts/audit_manuscript.py audit --section all --journal nat_commun --file manuscript.md

# Verify 1:1 numeric, chart-type & clipped-abbreviation sync between rendered figure PDFs, legends & manuscript
python scripts/audit_manuscript.py sync-figures --figures-dir figs_pdf/ --legends legends.md --manuscript manuscript.md

# Match your existing results/notes against 30 6-year CNS oncology entry points & Intro Part-2 Gaps
python scripts/audit_manuscript.py match-storyline --file my_results_notes.md

# Check millimeter page-size overflow & auto-rebalance Main vs Extended Data/Supp figures
python scripts/audit_manuscript.py plan-figures --journal nature --input draft_storyboard.json --rebalance --out final_storyboard.json

# Generate a journal-calibrated storyline scaffold from Study Archetype
python scripts/audit_manuscript.py scaffold --archetype mechanistic --journal nature

# Optional: query a local tumor-omics HTML/JS index for peer Results/Figure blueprints & live 2.63M-sentence CNS corpus
python scripts/query_local_corpus.py learn --file my_results_notes.md --journal nat_commun
python scripts/query_local_corpus.py corpus --query "spatial proximity" --section R --context --top 8
```

---

## Repository Structure

```text
sci-paper-writing/
├── SKILL.md                                                    # Unified master skill specification & routing
├── README.md
├── LICENSE
├── references/
│   ├── 00-strategic-narrative-design.md                        # Higher-order storyline design: 5 Archetypes × 6 sections + 5 CNS blueprints
│   ├── 01-title-and-abstract.md                                # Title norms, Abstract formulas & Companion Micro-Texts (Highlights/In brief/Significance)
│   ├── 02-introduction.md                                      # Reverse-engineered 4-para funnel, 5 strong Gap types, 3-tense rules & 10-pt check
│   ├── 03-results-and-subheadings.md                           # Journal subheadings, 765:1 inline fig citations, 4-tier verb ladder & 6 chaining patterns
│   ├── 04-discussion.md                                        # MIT/Harvard 5-block elevation, 99.6% stat-free P1, paradox resolution & 3-part Limitations
│   ├── 05-cover-letter.md                                      # Elsevier/CNS 5-step 1-page rules, 4 compliance statements & 4 journal templates
│   ├── 06-figure-captions.md                                   # 2,990-caption corpus (~96%+ coverage): journal specs, 5:1 -ing syntax, 21 chart-type templates (incl. MRI/CONSORT/spatial gradients/IC50/in vivo synergy/WSI FM) & stats disclosures
│   ├── 07-methods-and-star.md                                  # 307-Methods corpus (~95%+ coverage): Nature-Series Reproducible-Conciseness Law (3-Tier Compression, <=1.5 cat.no./1kw, zero cookbook/audit bloat), Nature/Cell STAR+KRT/Science schemas & 23 modular blocks
│   ├── 08-comprehensive-phrasebank-and-collocations.md         # 1,960-paper corpus + Corpus-First Positive Retrieval Library (Scenarios 1–25 from 1,441 papers): low-acronym front matter, 8-slot CNS verbs, prepositional 3/4-grams, 8 Results opener families, non-enumerative Discussion & epistemic stems
│   ├── 09-citation-and-reference-architecture.md               # 20-journal reference budgets, Intro/Results/Discussion/Methods split, 95% 1–3 anti-stuffing & recency
│   ├── 10-figure-and-supplement-architecture.md                # 20-journal Main/ED/Supp figure & subpanel budgets, Main-vs-Supp triage matrix & Fig 1–7 pairing
│   ├── 11-results-to-manuscript-and-figure-packing.md          # Mode D end-to-end Results->Manuscript expansion & millimeter figure-overflow rebalancing (sci-plot linkage)
│   ├── 12-oncology-storyline-and-gap-playbooks.md              # 30-Entry-Point 6-year oncology encyclopedia (6,665 papers): Intro Part-2 Gaps, H1->H7 chains & Discussion elevation
│   ├── 13-novelty-engineering-and-reviewer-defense.md          # Entry-Point <-> Novelty <-> Results Proof Triangle (1,960 papers): Hype Inversion Law, 6 Proof Modules & 'No-Novelty' Rescue
│   ├── 14-anti-ai-prose-stat-restraint-and-rule-harmony.md     # Dual-Wing Corpus-First Realism & Per-Journal Calibration (1,464 papers): Headline-Numbers-Only & Paired-Stat Law, 6-Layer Information-Abstraction Pyramid, Discussion rhythm & anti-template cap (<=18%), generalized defensive/opener/buzzword caps & 24-pair conflict matrix
│   ├── 15-journal-format-and-standards-matrix.md               # Cross-Journal Standards & Format Matrix (18 dimensions x 9 journal profiles incl. Nat Commun & ~6,000w general default) + cross-journal conversion checklists & top 8 contamination traps
│   └── 16-full-results-corpus-and-anti-stiffness-id.md         # Biological Storytelling Engine (Zero-Assay 7-Sentence Story Spine, Wet-Lab Perturbation Firewall, Concept Glossary + schematic trigger, 5 Inquiry Beats & 85/10/5 quota), 14-Module Results Atlas & Anti-Stiffness Intro/Discussion
└── scripts/
    ├── audit_manuscript.py                                     # Zero-dependency full-manuscript linter (Storytelling DNA, Wet-Lab Firewall, Headline-Numbers-Only, Human CNS Median Scorecard, Top-8 overloaded sentences, sync-figures), storyline matcher & figure rebalancer
    └── query_local_corpus.py                                   # Optional zero-dependency bridge to local 5,667-paper Results/Figure maps, 6,665-paper argumentation breakdowns & 2.63M-sentence CNS writing corpus
```

---

## Installation as an Agent Skill

### Option 1: Direct Clone (Antigravity / Claude Code / Cursor / Codex)
```bash
# Global install for Antigravity
git clone https://github.com/chenwh1993/sci-paper-writing.git ~/.gemini/config/skills/sci-paper-writing

# Or project-level install inside any workspace
git clone https://github.com/chenwh1993/sci-paper-writing.git .agents/skills/sci-paper-writing
```

### Option 2: External Directory Mount (`skills.json`, Antigravity)
Keep the cloned folder anywhere (e.g., `D:/skills/sci-paper-writing`) and register its parent folder in `~/.gemini/config/skills.json`:

```json
{
  "entries": [
    { "path": "D:/skills" }
  ]
}
```

---

## Companion Skill

Pairs seamlessly with [**`sci-plot`**](https://github.com/chenwh1993/sci-plot) for end-to-end CNS figure design, 1:1 millimeter vector/raster plotting, and publication-grade manuscript writing.

## License

MIT License — see [LICENSE](./LICENSE).
