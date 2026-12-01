# CNS Prose Realism, Statistical Restraint, Median-Bullseye Calibration & Cross-Rule Harmonization (`n = 1,436` Published 2025–2026 High-IF Papers)

> **Purpose**: Eliminate the exact "AI-generated manuscript" signatures that separate rigid LLM drafts from effortless, human-authored *Nature / Nature Cell Biology / Cell / Cancer Cell / Science* prose — **calibrating every stylistic metric toward the real human CNS MEDIAN (never merely hugging the redline ceiling!)** while explicitly resolving every potential conflict between competing writing rules.
>
> **Anti-Boundary-Hugging Principle**: LLMs habitually stop editing the instant a metric crosses a "safe ceiling" (e.g., leaving `3.7 P/1kw` against a `4.0` ceiling when the *Nat Cell Biol* median is `0.4`, or stopping at `CV = 0.36` when the human CNS median is `0.49`). Every table below therefore specifies **TWO tiers**:
> 1. **`Human CNS Median Bullseye`** — the active drafting & polishing target (`Median` / tight `IQR` core) you MUST aim for.
> 2. **`Hard Redline Ceiling`** — the outer boundary that triggers an automatic `[WARN]` / `[FAIL]` in `audit_manuscript.py`.

> **Corpus-First Principle (Retrieve Positive CNS Corpus FIRST — Never Whack-a-Mole Free Generation!)**: Blocking a few AI words without supplying rich positive exemplars merely pushes LLMs to coin *new* non-CNS words (`erodes`, `collars/cuffs`, `plasticity-reversing`, `biomarker-agnostic`), stack acronyms in Title/Abstract/Intro, repeat `We next / To [verb]` across 70% of Results paragraphs, or repeat `First/Second/Third` in 3 Discussion paragraphs! **ALWAYS retrieve verified verbs, prepositional 3/4-gram connectors, paragraph transitions, and sentence skeletons from [`08-comprehensive-phrasebank-and-collocations.md` Part 5 (Scenarios 19–25)](./08-comprehensive-phrasebank-and-collocations.md) FIRST** before drafting or polishing!

---

## Part 1 — The Prose vs. Figure Statistical Division of Labor (`n = 1,436` Papers)

### 1.1 Empirical `P/q`-Value Density in Published 2025–2026 High-IF Journals

Across **`1,436` published 2025–2026 high-IF oncology manuscripts**, real CNS authors **NEVER** turn Results prose into an automated statistical printout! Exact `P`/`q` values belong **on the figure plots, in Figure Captions, and in Source Data** — NOT after every clause in the main text:

| Journal (`2025–2026`) | `n` | Total `P/q` in Results — Med (IQR) | `P/q` per 1,000w — **Med** (`P90`) | **Abstract Raw `P` (%)** | **Median Bullseye Target** (`P/q` / 1kw) | Hard Redline Ceiling |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Cell** | 46 | **`0.0`** (`0–4`) | **`0.0`** (`3.3`) | **`0.0%`** | **`0.0–1.0 / 1kw`** (`0–4` total) | `> 3.5 / 1kw` |
| **Immunity / Sci Immunol** | 36 | **`0.0`** (`0–1`) | **`0.0`** (`1.0`) | **`0.0%`** | **`0.0–0.8 / 1kw`** (`0–3` total) | `> 2.5 / 1kw` |
| **Cancer Cell** | 75 | **`1.0`** (`0–5`) | **`0.3`** (`6.3`) | **`0.0%`** | **`0.0–1.5 / 1kw`** (`0–6` total) | `> 6.0 / 1kw` |
| **Nat Cell Biol** | 23 | **`2.0`** (`0–7`) | **`0.4`** (`3.6`) | **`0.0%`** | **`0.0–1.5 / 1kw`** (`0–6` total) | `> 4.0 / 1kw` |
| **Nature** | 119 | **`4.0`** (`0–11`) | **`1.0`** (`5.5`) | **`0.8%`** | **`0.3–2.0 / 1kw`** (`1–8` total) | `> 5.5 / 1kw` |
| **Nat Cancer / Nat Genet** | 117 | **`5.0–6.5`** (`0–17`) | **`1.1–1.7`** (`8.4–11.2`) | `0.0–1.6%` | **`0.8–2.8 / 1kw`** (`3–11` total) | `> 8.0 / 1kw` |
| **Nat Med** *(clinical trials)* | 39 | **`10.0`** (`2–22`) | **`2.8`** (`8.6`) | `0.0%` *(trial HR/CI ok)* | **`1.5–4.5 / 1kw`** (`6–18` total) | `> 9.0 / 1kw` |
| **Sci Transl Med** | 25 | **`18.0`** (`8–31`) | **`4.7`** (`14.3`) | `0.0%` | **`3.0–6.5 / 1kw`** | `> 12.0 / 1kw` |
| **All 1,436 Papers Overall** | **1,436** | **`2.0`** (`0–8`, `P90 = 22`) | **`0.6`** (`P90 = 5.9`, `P95 = 8.6`) | **`0.3%`** | **`0.0–2.0 / 1kw`** | **HARD FAIL: `> 10 / 1kw`** |

### 1.2 Exact Division of Labor & Flexible All-Metric Restraint (`n`, `ρ`, `AUC`, `HR`, `OR`, `log2FC`, `NES` — `n = 1,436` Papers + `775` Abstracts!)

Reducing `P/q` alone is NOT enough if Results prose still prints `n = ...`, `ρ = ...`, `AUC = ...`, `HR = ...`, `OR = ...`, `C-index = ...`, `NES = ...`, and `log2FC = ...` after every clause (`26–30` inline stat equations per 1,000 words!) or if the Abstract crams 8–12 numbers into 6 sentences! Across **`1,436` published 2025–2026 Results** and **`775` published Abstracts**:

| Metric Density Category (`2025–2026` Published Norms) | *Cell / Immunity* Med (`P90`) | *Cancer Cell* Med (`P90`) | *Nat Commun / Nature / NCB* Med (`P90`) | *Nat Cancer / Nat Med* Med (`P90`) | **Flexible Target (By Paper Type)** |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Results Non-`P` Stat Eq (`n=`, `ρ/r=`, `AUC=`, `HR=`, `OR=`, `NES=`, `log2FC=`) `/1kw`** | **`0.0`** (`2.1–4.2`) | **`0.6`** (`4.5`) | **`2.4–3.1`** (`6.5–9.5`) | **`2.8–4.7`** (`8.8–12.5`) | Mechanistic: **`≤ 5–8/1kw`** · Multi-cohort/Clinical/AI: **`≤ 8–14/1kw`** (Warn **`> 15/1kw`**) |
| **Results `n =` inline tags `/1kw`** | **`0.0`** (`1.5–1.9`) | **`0.4`** (`4.2`) | **`1.7–3.1`** (`6.2–9.5`) | **`2.2–3.9`** (`8.8–9.6`) | State cohort size naturally **once** per module (`across 24 patients`); NEVER repeat `(n = 24)` 5×! |
| **Results `ρ/r/AUC/HR/OR/log2FC =` `/1kw`** | **`0.0`** (`0.3–0.7`) | **`0.0`** (`0.8`) | **`0.0`** (`0.0–0.9`) | **`0.0`** (`2.3–3.1`) | Keep **1 headline effect size** per major claim; move secondary `ρ/log2FC/NES/sub-AUC` lists onto figures! |
| **Abstract Quantitative Numbers (total)** | **`0.0`** (`Q75 1`, `P90 2`) | **`0.0`** (`Q75 1`, `P90 2`) | **`0.0`** (`Q75 1–2`, `P90 5–7`) | **`1.0`** (`Q75 3`, `P90 4–9`) | Mechanistic: **`0–3`** · Clinical/Atlas/AI: **`2–5`** (Warn **`≥ 7`** crammed numbers!) |
| **Abstract Stat Equations (`ρ=`, `r=`, `AUC=`, `HR=`, `n=`, `P=`)** | **`0.0`** (`100%` zero!) | **`0.0`** (`98.2%` zero!) | **`0.0`** (`99.2–100%` zero!) | **`0.0`** (`100%` zero!) | **`0`** (`≤ 1` headline `AUC`/`HR` only in clinical/AI papers; NEVER `ρ = −0.58` + `AUC = 0.90` + `P = ...`!) |

- **In the Abstract (Narrative First, Restrained Numbers!)**: Let the Abstract read as a crisp biological story, NOT a statistical table. Use **`0–3` concise scale/effect anchors** in mechanistic papers (up to **`2–5`** in multi-cohort/clinical/AI papers), with **ZERO inline correlation/P equations (`ρ =`, `P =`)** (`98.2–100%` of real CNS Abstracts contain zero stat equations; reserve Abstract `P`/HR strictly for randomized clinical-trial primary endpoints in *Nat Med / Clin Cancer Res*).
- **In Results Prose — The Headline-Numbers-Only & Paired-Stat Law (`n = 1,440` CNS Papers, v1.5)**:
  > **Core Principle**: In a landmark paper, numbers appear sparingly and deliberately — **only decisive headline numbers appear in prose, while secondary numbers become crisp natural language** (`Tier-1 CNS` decimal density median = **`2.0 / 1kw`**, `P90 = 11.2`; *Nat Commun* median = **`4.4 / 1kw`**, `P90 = 16.5`; inline effect equations `ρ=/AUC=/HR=/OR=` `P90 = 0.61 / 1kw`!).
  1. **Keep `≤ 2.5` inline effect-size equations `/ 1kw` (WARN `> 3.5 / 1kw`) & `≤ 11–14` decimals `/ 1kw`**: State direction + biological meaning first, keeping ONLY 1 headline number where it genuinely shifts clinical/biological interpretation (primary clinical `AUC`, primary multivariable `HR`, decisive *in vivo* `%` regression).
  2. **Paired-Stat Law (NEVER Leave Naked Inferential Effect Sizes!)**: Do NOT mechanically strip `P` values to hit `P/q ≤ 2.0/1kw` while leaving naked `ρ = −0.55`, `HR = 1.42`, or `adjusted OR = 0.59` without `P` or `95% CI` (in published CNS/*NC* papers, **`66.7%`** of sentences reporting an inferential effect size pair it with `P` or `95% CI`!). Follow a strict binary rule: **EITHER** describe secondary associations qualitatively in natural language + `(Fig. X)` (zero inline equation), **OR** pair headline `HR`/`OR`/`ρ`/`C-index` with exact `P` and/or `95% CI`!
  3. **Zero Tabular Chart Recitals (`≥ 4` paired `number + label` items in 1 sentence)**: NEVER read a bar/dumbbell/AUROC table row-by-row out loud (*"28.4 µm for MarkerA+, 31.2 µm for MarkerB+, 34.8 µm for MarkerC+..."* or 9 AUROCs in 1 sentence). Compress into a clean range + biological anchor: *"concentrated near tumour vessels (median 28–42 µm versus 82 µm for background stroma; Fig. 4g)"*.
  4. **Zero Micrometer/Resolution Spec Spam (`≤ 12` hits / `≤ 3.0 / 1kw`)**: Even across 321 spatial-omics/imaging CNS papers, `µm` mentions average **`0.0` (P90 = `6`, `1.43 / 1kw`)**! State platform resolution (`8-µm spatial bins`, `55-µm spots`, `40-µm` radius) ONCE (or in Methods), keep only `1–2` biologically meaningful physical cutoffs, and write natural spatial prose (`perivascular`, `adjacent to vessels`, `distal`) thereafter.
  5. **Concept-Glossary, Zero Normalization-Unit & Zero Prose-Math Rule**: Pre-define algebraic scores (`Module A − Module B` → `plasticity score`), spot/bin abstractions (`epithelial bins` → `tumour epithelium`), and distance zones (`≤50 µm` vs `100–250 µm` → `proximal/perivascular` vs `distal`) ONCE before Results (and depict complex cutoffs visually in a compact schematic subpanel via `sci-plot`!). NEVER write `GENE CPM`, `TPM`, `UMI depth`, or redundant `within ≤50 µm` inside biological Results prose — write `*GENE* expression` / `*GENE* transcripts` and `within 50 µm` / `perivascular`.
  6. **Canonical Single-Lineage Marker-Prefix Restraint (`n = 1,464` CNS)**: When a canonical marker defines ONE un-subdivided lineage (`CD31` = vessels, `α-SMA` = stroma, `PanCK` = epithelial tumour, `FOXP3` = Tregs, `CD11c` = DCs), state the marker **ONCE** on panel introduction (`≤ 2×` in Results; CNS `P90 = 2–3×`, total `Marker+` `≤ 14 / 1kw` vs CNS med `1.4 / 1kw`), then write plain biology (`vessels`, `perivascular stroma`, `tumour cells`). Retain `Marker+` ONLY when distinguishing ≥2 functional subtypes within the same lineage (`PD-L1+` vs `PD-L1−`, `CD163+` vs `CD163−`, `POSTN+` vs `COL14A1+`).
- **In Figure Panels, Captions & Source Data**: Put **100% of exact two-sided `P`/`q` values, `n`, `ρ`/`r`, `AUC`, `HR (95% CI)`, test names, and Source Data tables** here — complete statistical rigor with effortless human-grade prose!

### 1.3 Per-Journal Section Length (Raw vs Paren-Stripped Pure Prose), Parenthesis Budget & Default `~6,000`-Word Standard (`n = 1,436` Papers)

**The Parenthesis Hollow-Out Trap**: When LLM drafts cram 150–200 stat-heavy parentheses into Results, **`22%–28%` of the entire Results word count sits inside `(...)`** (vs only **`10.1%–16.8%`** in real published CNS papers!). Once bloated inline stats are moved to figures and captions, an apparently "3,300-word" Results section collapses to only `~2,450` words of pure narrative prose — far below published high-IF norms! Always calibrate **BOTH raw word count AND parenthesis-stripped pure-prose word count**, strictly **by target journal** (or default to **`general` = `~6,000` words Main Text** when no target journal is set!):

| Target Journal (`audit --journal`) | Main Text Raw Target (**Pure-Prose Floor**) | Abstract Cap | Intro Med (Pure) | Results Med → **Pure Prose** (`%` in `()`) | Disc Med (Pure) | Results `()` `/1kw` (Med / Warn) | Non-Fig Num `()` `/1kw` (Med / Warn) | `≥3` Parens/Sent (Med / Warn) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`general`** *(no target journal — default!)* | **`~6,000w`** (`5,200–6,800`; **Pure `≥4,600w`**) | **`≤150w`** | **`620w`** (`~600`) | **`4,200w → 3,650w`** (`13.2%`) | **`1,100w`** (`~1,060`) | `37.4 / 48` | `4.0 / 12` | `7.5% / 16%` |
| **`nature`** (`n = 119`) | **`~5,430w`** (`4,500–6,200`; **Pure `≥3,950w`**) | `~200w` (`≤215`) | `401w` (`388`) | `4,293w → 3,581w` (`16.8%`) | `645w` (`634`) | `40.3 / 50` | `3.5 / 10` | `8.8% / 16%` |
| **`nat_cell_biol`** (`n = 23`) | **`~5,710w`** (`4,700–6,600`; **Pure `≥4,150w`**) | **`≤150w`** | `511w` (`506`) | `4,278w → 3,471w` (`14.5%`) | `930w` (`905`) | `40.9 / 52` | `4.1 / 11` | `7.9% / 16%` |
| **`nat_commun`** (`n = 180`) | **`~6,110w`** (`5,100–7,300`; **Pure `≥4,550w`**) | **`≤150w`** | **`723w`** (`706`) | **`4,299w → 3,698w`** (`12.4%`) | **`1,283w`** (`1,240`) | `35.8 / 46` | `4.2 / 12` | `7.1% / 16%` |
| **`nat_cancer`** (`n = 55`) | **`~5,610w`** (`4,600–6,600`; **Pure `≥4,000w`**) | **`≤150w`** | `516w` (`471`) | `4,152w → 3,483w` (`15.2%`) | `943w` (`919`) | `39.6 / 52` | `5.6 / 16` | `8.8% / 18%` |
| **`nat_med`** (`n = 39`, clinical) | **`~5,260w`** (`4,100–6,400`; **Pure `≥3,550w`**) | `~200w` (`≤225`) | `475w` (`377`) | `3,523w → 2,820w` (`19.5%`) | `1,255w` (`1,209`) | `47.1 / 56` | `11.8 / 22` | `14.9% / 22%` |
| **`nat_methods`** (`n = 42`) | **`~5,280w`** (`4,300–6,300`; **Pure `≥4,000w`**) | **`≤150w`** | `656w` (`645`) | `3,752w → 3,340w` (`11.0%`) | `590w` (`587`) | `31.0 / 42` | `2.2 / 8` | `4.8% / 12%` |
| **`cell`** (`n = 46`) | **`~5,400w`** (`4,500–6,400`; **Pure `≥4,150w`**) | **`≤150w`** | `533w` (`524`) | `3,852w → 3,420w` (`11.9%`) | `984w` (`970`) | `39.2 / 48` | `1.8 / 7` | `8.5% / 17%` |
| **`cancer_cell`** (`n = 75`) | **`~4,950w`** (`4,100–5,900`; **Pure `≥3,850w`**) | **`≤150w`** | `458w` (`446`) | `3,627w → 3,160w` (`12.3%`) | `866w` (`857`) | `40.1 / 50` | `2.7 / 9` | `10.3% / 17%` |
| **`immunity`** (`n = 20`) | **`~5,020w`** (`4,200–6,000`; **Pure `≥3,950w`**) | **`≤150w`** | `494w` (`472`) | `3,724w → 3,224w` (`10.1%`) | `943w` (`932`) | `36.4 / 48` | `1.6 / 7` | `6.9% / 17%` |
| **`science`** (`n = 9`) | **`~6,090w`** (`4,700–6,900`; **Pure `≥4,500w`**) | **`≤125w`** | `456w` (`425`) | `4,874w → 4,322w` (`12.6%`) | `786w` (`743`) | `37.6 / 50` | `1.9 / 7` | `6.3% / 14%` |

- **Empirical Parenthesis Composition Law (`n = 1,436` Papers)**: In published high-IF Results, **`~48%` of non-figure parentheses are brief acronym definitions** (e.g., `(TME)`, `(CAFs)`), `~16%` are concise clarifications/examples (`(such as ...)`), and **only `1.6–5.6/1kw`** (except clinical *Nat Med* `11.8/1kw`) are standalone numeric/stat blocks! Never invert this ratio into `15–30/1kw` stacked stat parentheses, and never pack `≥ 3` parenthetical blocks into `> 15%` of Results sentences!
- **Per-Subheading Citation Hygiene**: In `85.3%` of published CNS Results subheadings, every `≥ 250w` subsection anchors `≥ 1` inline reference (named tools, published signatures, external cohorts, assay models, or prior concordance) — never leave an entire Results subsection with `0` citations!

---

## Part 2 — Sentence Rhythm, Burstiness & Anti-AI Punctuation Median Bullseyes (`n = 1,350` Papers)

LLMs either pack 3–5 clauses into suffocating 60–140 word walls OR over-correct into robotic "metronome prose" where every sentence is 26–30 words (`CV ≈ 0.32`). Aim directly for the **Human CNS Median Bullseye**:

| Stylistic / Structural Metric | Published 2025–2026 **Median** (IQR) | **Median Bullseye Target** | Hard Ceiling / Floor | Concrete Fix When Off-Median |
| :--- | :---: | :---: | :---: | :--- |
| **Results mean sentence length** | **`27.7`w** (`25.2–30.0`) | **`25–29` words** | `22–34`w | Split compound chains into `1 claim + 1 figure/ref` |
| **Sentence-length Burstiness (`CV = SD/Mean`)** | **`0.49`** (`0.41–0.55`) | **`0.44–0.55`** | **`≥ 0.40`** (Warn `< 0.36`) | Interleave `1` crisp `10–17w` sentence every `3–4` sentences (see [`08` Scenario 13](./08-comprehensive-phrasebank-and-collocations.md)) |
| **Short crisp sentences (`≤ 18` words)** | **`23.1%`** (`18–29%`) | **`20–28%`** | `≥ 18%` | Turn topic pivots, null controls & single readouts into punchy `10–17w` sentences |
| **Monster sentences (`> 40` words)** | **`12.2%`** (`8.1–18.0%`) | **`8–15%`** | `≤ 20%` | Break at semicolons, `whereas`, `while`, `and` |
| **Ultra-monster sentences (`> 55` words)** | **`2.7%`** (`1.1–4.9%`) | **`0–3%`** | `≤ 5%` (ZERO `> 75`w) | Never stack 3 cohorts/assays into one sentence |
| **Results median paragraph length** | **`139`w** (`108–177`) | **`120–165` words** | `100–190`w | Split 230w+ walls into 2 clean logical paragraphs |
| **Discussion total word count & sentence rhythm** | **`999`w** (`23.5w` med; *NC* `22.0w`, `≤18w` `34%`, `≥40w` `7.3%`) | **`880–1,150`w**; **`20–26w` med** (`≥20%` `≤18w`, `≤15%` `≥40w`) | `med ≤ 28w` (FAIL `> 32w`), `disc_new ≥ 10` | Split long Discussion clauses at `;`, `whereas`, `while V-ing`; add `+10–14` NEW refs instead of recapping Results |
| **Discussion formulaic transition openers** | **`4.5%`** (`P90 = 11.1%`; *NC* `3.9%`) | **`≤ 12%`** | **Cap `≤ 18%`** (FAIL `> 25%`) | NEVER force ≥55% template openers! Lead directly with thematic biological ideas/questions instead of chaining `Consistent with / Furthermore / Importantly / Notably / Whereas` |
| **Generalized Defensive Clauses (5 categories / 1kw)** | **`2.96`** (`P90 = 4.95`; *NC* `2.32`) | **`≤ 4.0–4.5 / 1kw`** | **Cap `≤ 5.5 / 1kw`** (FAIL `> 7.5`) | Move `held-out / strictly / without retraining / without parameter re-estimation / zero-conflict / purity-adjusted` shields to Methods; limit `rather than / excluding` to 1 crisp sentence per module |
| **Multi-clause glue (`while V-ing` / `alongside` / contrasts)** | `0.00` / `0.00` / `2.51` (`P90`: `0.49` / `0.21` / `4.22`) | **`≤ 0.5` / `≤ 0.3` / `≤ 4.0 / 1kw`** | `≤ 1.0` / `≤ 0.7` / `≤ 5.0 / 1kw` | Break every `while V-ing` and `alongside` piggyback into 2 crisp 1-claim sentences |
| **All-sentence openers (gerund / `Across` / `We next`)** | `2.0%` / `0.0%` / `1.5%` (`P90`: `4.2%` / `1.0%` / `3.9%`) | **`≤ 5%` / `≤ 2%` / `≤ 4%`** | `≤ 7%` / `≤ 4%` / `≤ 5.5%` | Check **ALL sentences** (not just paragraph #1); lead with biological actors or questions |
| **Non-standard hyphen & en-dash compounds / 1kw** | **`21.3`** (*NC* `17.4`, `P90 = 35.2`) | **`≤ 26 / 1kw`** | **Cap `≤ 32 / 1kw`** | Unpack `-` and `–` modifier stacks (`pathway–receptor`, `stroma-encased`, `single-modality`) into plain prepositional English |
| **Elevated AI/pseudo-CNS buzzwords / 1kw** | **`0.74`** (*NC* `0.54`, `P90 = 1.85`) | **`≤ 2.0 / 1kw`** | **Cap `≤ 3.0 / 1kw`** | Replace `decouple/archetype/paradigm/actionable/seamless/stark/compendia/dichotomy/monotonically/mesoscopic/unseen/unchanged` with plain biology |
| **Markdown code backticks `` ` `` in prose/legends/cover** | **`0`** | **`0`** | **`0`** | Never wrap gene scores, model names (`UNI2-h`), or signatures in Markdown code ticks outside code blocks |
| **Em-dashes (`—`) per 1,000w** | **`0.0`** (`0.0–0.4`) | **`0.0–0.3 / 1kw`** (`0–1` total!) | `≤ 1.0 / 1kw` | Replace `—...—` pairs with commas or a crisp period |
| **Prose semicolons (`;`) OUTSIDE `(...)` / 1kw** | **`2.4`** (`1.1–4.9`) | **`1.0–4.0 / 1kw`** | `≤ 6.0 / 1kw` | Keep `1–3` crisp contrasts/1kw; **ALWAYS keep `;` inside `(n = 39; Fig. 3f)` in *Nature***! |
| **Colons (`:`) in prose per 1,000w** | **`0.7`** (`0.3–1.5`) | **`0.3–1.2 / 1kw`** | `≤ 2.0 / 1kw` | Avoid dramatic `colon: list` reveals in prose |
| **Nested brackets `[...]` inside `(...)`** | **`0.0`** (`0.0–0.4`) | **`0`** | `≤ 1` | Move nested subgroup counts to tables or separate clauses |
| **Parentheticals `(...)` in Results / 1kw** | **`37.5`** (`32.2–43.2`) | **`32–42 / 1kw`** | `≤ 48 / 1kw` | Move inline stat parentheses onto figures |
| **Subheading `Together/Collectively` close** | **`48.6%`** of subheadings | **`45–55%`** | `35–65%` | Half explicit synthesis close, half crisp empirical readout |
| **Editorializing / AI-drama adverbs** | **`3.8 / 1kw`** (`2.6–5.4`) | **`≤ 1×` per word** | Max `2×` per paper | Delete `crucially/critically/strikingly/parsimonious/remarkably` bloat |

---

## Part 3 — Banning Notebook/Code Jargon, Defensive Audit Logs & Alien Lexicon (`Median = 0.0`)

Across `1,350` published 2025–2026 high-IF papers, **internal code/sample IDs, defensive Kaggle-style QC logs, invented 3-part hyphen stacks, and tech-blog metaphors ALL have a published median of `0.0` (`P90 = 0.0`) in Main Results!**

### 3.1 Internal Pipeline / Sample-ID Jargon Translation Table

| NEVER Write in Main Results Prose (Notebook Leak!) | Write This in Clean CNS Biological Prose Instead | Where Internal Detail Actually Belongs |
| :--- | :--- | :--- |
| `PipeV2_DropAll phenotyping framework` | `a stringent single-cell phenotyping framework` | **Methods** (full parameters & thresholds) |
| `c02_Fib_POSTN`, `c04_Fib_COL14A1`, `m01_Macro_SPP1` | `*POSTN*+` and `*COL14A1*+` fibroblasts and `*SPP1*+` macrophages | **Supplementary Table** / Extended Data heatmap |
| `Primary40`, `ValSet15`, `CohortB28`, `v2 slides` | `the discovery cohort (n = 40)`, `the independent validation cohort (n = 15)` | **Methods** & Supplementary Table 1 |
| `pt12`, `pt34`, `S08-pre`, `P19-post` | `a representative responder`, `a non-responder` *(keep sample IDs in caption/Source Data only!)* | **Figure Captions** & Supplementary Table 1 |
| `MalignantGate`, `Model_L2`, `Ensemble-5`, `Feat1 + Feat2`, `mIHC Panel B` | `copy-number-gated malignant spots`, `calibrated histological features`, `the two-feature spatial score` | **Methods** & Figure legends *(synced 1:1 with Main Text!)* |

### 3.2 Separating Biological Specificity (`P4`) From Defensive QC / Audit Prose
- **NEVER write defensive rebuttal-log phrases in Main Results**: ban *"without outcome-label leakage"*, *"outcome-blind"*, *"zero-outcome-peeking"*, *"strictly quarantined"*, *"adversarial removal of top-contributing patients"*, *"fragile antibodies excluded"*, *"guarding against technical batch structure (P = 0.614)"*, *"bidirectional rescue disabled"*, *"honest optical blind spot"*, *"zero negative penalty"*.
- **DO write 1 clean biological specificity sentence in Results** (preserving full `P4` rigor without sounding defensive!):
  - *Before (Defensive + Jargon + Stat Dump, 94w)*: `"To define higher-order tissue architecture without outcome-label leakage, we conducted an unsupervised stability sweep across 81 physical radius and cluster combinations (r = 20–150 μm × K = 5–13)... exhaustive 40-patient LOPO resampling and adversarial removal of top-contributing patients. Only K = 8 satisfied all six stability gates (ARI = 0.96 ± 0.01, LOPO ARI = 0.99, cosine ≥ 0.995)..."`
  - *After (Effortless Nat Cell Biol Prose, 33w)*: `"Unsupervised spatial neighbourhood analysis across all baseline tissues resolved eight reproducible cellular neighbourhoods (CN1–CN8) at a 40-μm radius, separating tumour, vascular, stromal, lymphoid and myeloid niches (Fig. 2h; Extended Data Fig. 3b–d)."` *(All parameter sweeps, ARI values, and leave-one-out stability checks live cleanly in **Methods** + **Extended Data Fig. 3b–d**!)*

### 3.3 Empirical CNS Phraseological Grounding & Anti-Alien-Lexicon Law (`n = 1,312` Reference Papers vs `30` Held-Out Human CNS Papers)

Even when 30 real published *Nature / Cell / Cancer Cell / Nat Cell Biol / Immunity* papers investigate completely different cancers and molecules, their **de-lexicalized sentence skeletons, academic phrasing frames, and vocabulary** remain remarkably consistent across the genre:

| Idiomaticity Benchmark (vs `1,312` Published 2025–2026 CNS Papers) | Real Human CNS **Median** (`IQR`) `[Min–Max]` | **Median Bullseye Target** | Hard Floor |
| :--- | :---: | :---: | :---: |
| **De-lexicalized 2-gram Phraseological Grounding** (`df ≥ 3`) | **`76.0%`** (`71.4–78.4%`) `[54.0–81.2%]` | **`72–78%`** | `≥ 65%` |
| **De-lexicalized 3-gram Phraseological Grounding** (`df ≥ 2`) | **`46.5%`** (`39.8–51.0%`) `[19.2–53.5%]` | **`42–50%`** | `≥ 35%` |
| **Sentence 2-Word Opener Grammar Grounded** (`df ≥ 3`) | **`73.8%`** (`68.0–78.8%`) `[38.6–82.0%]` | **`70–78%`** | `≥ 65%` |
| **100% Pure-CNS-Vocabulary Sentences (`0` rare/alien words)** | **`52.0%`** (`37.9–60.7%`) `[25.0–86.5%]` | **`48–60%`** | `≥ 40%` |

**The Three Linguistic Habits That Separate `50%` AI Grounding From the `76%` Human CNS Median**:
1. **Unpack Invented 3-Part AND AI-Tell 2-Part Compound Modifier Stacks (`0.00%` in `1,312` CNS papers!)**:
   - LLMs compress clauses into compound stacks like *"marker-stability-tiered spatial features"*, *"copy-number-confirmed"*, *"outcome-blind tile-level"*, *"out-of-fold"*, *"two-feature composite"*, *"same-section"*, *"single-marker"*, *"batch-matched"*, *"multi-compartment"*, *"macro-architectural"*, *"within-batch"*, *"per-slide"*.
   - **CNS Fix**: Unpack into plain prepositional English (`of`, `by`, `for`, `across`, `within` — full 22-row unpacking dictionary in [`08-comprehensive-phrasebank-and-collocations.md` §18.2](./08-comprehensive-phrasebank-and-collocations.md)).
2. **Replace Non-CNS Tech-Blog / Editorializing / Metaphor Lexicon (`< 0.5%` in `1,312` CNS papers!) With Plain CNS Equivalents**:

| Non-CNS / LLM-Register Word (`< 0.5%` of `1,312` Papers) | Authentic High-Frequency CNS Replacement |
| :--- | :--- |
| `audit` / `audited` / `rigorous audit` (`0.0%`) | `analysis` / `evaluated` / `assessed` / `examined` |
| `quarantined` (cohort, `0.0%`) | `held-out` / `independent validation` |
| `obliterates` (`0.0%`) | `disrupts` / `eliminates` / `abolishes` |
| `crosswalk against` (`0.0%`) | `comparison with` / `mapping onto` |
| `capitalising on` / `division of labour` (`0.0%`) | `combining` / `integrating` / `complementary roles` |
| `honest blind spot` / `over-optimistic assumption` (`0.0%`) | `limited ability to distinguish` / `prevailing assumption` |
| `upgraded clinical stratification` (`0.0%`) | `improved clinical stratification` / `enhanced risk stratification` |
| `locked atlas` / `phase cliff` (`0.0%`) | `consensus atlas` / `sharp decline` |
| `parsimonious` (`< 0.4%`) | `compact` / `minimal` / `two-feature` |
| `habitats` / `portals` / `descriptors` / `triage cascade` (`0.15–0.46%`) | `niches` / `compartments` / `features` / `two-step stratification` |
| `cleanly` (`0.38%`) / `decodes` (`< 0.5%`) | `distinctly` or `clearly` / `predicts` or `infers` |
| `out-of-fold` (`< 0.1%`) / `zero-shot` (`< 0.2%`) | `cross-validated` / `pretrained` (specify zero-shot once in Methods) |

3. **Flexible Sentence-Opener Discipline & Anti-Consecutive Bare-NP-Subject Rule**:
   - **Be flexible on domain terminology**: NEVER strip authentic study-specific terms (`peritumoural niche`, `snFFPE-seq`, tissue/disease, drug/assay names) merely to chase a blind corpus 2-gram score!
   - **DO eliminate the real unnatural AI syntax habit — consecutive bare article-less noun-phrase openings**: LLMs compress Results into 5–8 consecutive executive headlines lacking human subjects or articles (*"Serial clinical pelvic MRI illustrated... Pretreatment covariates were... Routine IHC failed... Copy-number inference identified... Unbiased consensus NMF recovered... Continuous plasticity tracked..."*).
   - **Human CNS Fix**: Across every Results module, open **`20–40%`** of sentences with active human voice (`We next...`, `Using [Tool], we identified...`, `To determine whether..., we...`), mix in natural article/bridge openings (`The...`, `Consistent with...`, `In contrast to...`, `These findings suggest...`), **never chain `≥ 4–5` consecutive bare nominalized noun-phrase openings**, and split `> 55w` paragraph-opening wall sentences (`≤ 3% > 55w`, median `2.7%`) into crisp 2-sentence pairs (`Method/cohort` → `Key finding`)! See [`08-comprehensive-phrasebank-and-collocations.md` §Part 2 & §18.1](./08-comprehensive-phrasebank-and-collocations.md).

### 3.4 Zone-by-Zone Concrete Before (AI-Tell) → After (Human CNS Median) Rewrite Gallery

Use these verified side-by-side transformations (paired with the `550`-paper verbatim corpus in [`08-comprehensive-phrasebank-and-collocations.md` §Part 4](./08-comprehensive-phrasebank-and-collocations.md)) whenever polishing drafts from "safe zone" up to the **real human CNS median**:

#### Zone 1 — Discussion & Introduction Rhetoric (Lifting Opener Grounding `36% → 74%`)
- **Before (AI-Tell — nominalized opener + metaphors + em-dash)**: `"Capitalising on this complementary division of labour—where macro-architectural histology decodes stromal exclusion while multiplex spatial profiling resolves target habitats—our study establishes a parsimonious triage cascade that obliterates the over-optimistic assumption of single-metric scoring."`
- **After (Human CNS Median — crisp 2-sentence burstiness + plain CNS verbs)**: `"In this study, we show that routine H&E histology and multiplex spatial profiling capture complementary determinants of treatment response. Whereas histology reflects macroscopic stromal architecture, spatial profiling resolves cellular niches that cannot be distinguished by conventional single-marker scoring alone."` *(16w + 22w; 0 alien words; 0 em-dashes; 100% CNS opener grounding!)*

#### Zone 2 — Results Spatial & Computational Pathology Blocks (Eliminating Hyphen Stacks + Defensive QC)
- **Before (AI-Tell — 3-part hyphen stacks + Kaggle audit prose)**: `"To perform an outcome-blind crosswalk without outcome-label leakage, we evaluated zero-shot foundation-model embeddings on same-section H&E slides and observed an honest optical blind spot when distinguishing marker-stability-tiered target-to-vascular geometry across batch-matched discovery and strictly quarantined validation cohorts (AUC = 0.89, P = 0.0004, Fig. 4b)."`
- **After (Human CNS Median — short-long rhythm + plain prepositional English + Nature `;`)**: `"We next evaluated whether pretrained pathology foundation models applied to matched H&E slides could predict treatment response. Although histology alone stratified stromal architecture across discovery and independent validation cohorts (AUC = 0.89; Fig. 4b), H&E morphology was not sufficient to resolve spatial proximity between target-expressing cells and vessels (Extended Data Fig. 6a)."` *(18w + 35w -> natural `CV`; 0 defensive logs; 0 hyphen stacks; exact `;` before `Fig. 4b`!)*

#### Zone 3 — Results Statistical Restraint & Burstiness (Pulling `P/q` From `3.7/1kw` → `0.5–1.5/1kw` & `CV` From `0.32` → `0.49`)
- **Before (AI-Tell — metronome 27w sentences + routine inline `P` values + comma before `Fig.`)**: `"Malignant cell abundance did not differ significantly between complete responders and non-responders across the baseline cohort (P = 0.642, Fig. 1d). Baseline clinical covariates including age (P = 0.991), tumour stage (P = 0.257) and histological grade (P = 0.443) similarly showed no association with pathological response (Extended Data Fig. 1b). Conversely, baseline effector T-cell density was markedly elevated in responding tumours compared with non-responding tumours (2.4-fold, P = 0.004, Fig. 1e)."`
- **After (Human CNS Median — `13w + 15w + 26w` burstiness + `0` routine inline `P` + Nature `;`)**: `"Baseline malignant cell abundance did not differ between responders and non-responders (Fig. 1d). Clinical covariates, including age, stage and grade, were similarly balanced between groups (Extended Data Fig. 1b). By contrast, effector T cell infiltration was 2.4-fold higher in responding tumours and independently predicted prolonged disease-free survival in multivariable Cox analysis (HR = 0.26, P = 0.004; Fig. 1e,f)."` *(Only the single decisive multivariable Cox `P` stays in prose; all routine `P`/`n`/tests sit cleanly on the panels and captions!)*

#### Zone 4 — Methods & Legend Format Purity (*Nature* vs *Cell Press*)
- **Before (AI-Tell — format cross-contamination + vague scale bar + broken Markdown)**: `"Primary antibodies are listed in the Key Resources Table [Supplier, Cat#]. Representative H&E and mIF images (white scale bar embedded at lower right); **q* < 0.01."`
- **After (Clean *Nature* Portfolio Standard)**: `"Primary antibodies, dilutions and RRIDs are provided in Supplementary Table 2. Representative H&E and multiplex immunofluorescence images (n = 3 independent tumours per group; scale bars, 100 µm); two-sided Wilcoxon rank-sum test with Benjamini–Hochberg correction (q < 0.01)."`

---

## Part 4 — Citation Hygiene, Sequential Order, Methods Citations & Format Purity

1. **Strict Sequential Citation Numbering (`1, 2, 3, ..., N`)**: In numbered-reference journals (*Nature* Portfolio, *Science*), citations MUST appear in **strict sequential order of first appearance** across `Introduction → Results → Discussion`, followed by `Methods`-only references (`N+1..M`). NEVER jump from ref `19` to ref `43`!
2. **Zero Orphan References (`listed − cited = 0`) & Zero Missing Citations (`cited − listed = 0`)**: Every single entry in `# References` MUST be cited in the manuscript body, and every citation number in the body MUST appear in `# References`.
3. **Every Named External Dataset, Clinical Trial, Signature & Tool in Results AND Methods Must Be Cited**: Never name public datasets or tools (`TCGA`, `GEO`, `DepMap`, `PRISM`, `GDSC2`, `Seurat`, `Scanpy`, `Harmony`, `UCell`, `edgeR`, `RCTD`, `CellChat`, `UNI`, `CONCH`) without an inline reference. In *Nature* Portfolio papers, **`32.4%` of all citations (`~15–27` refs)** belong inside **Methods** (citing every software package, genome/database, and assay protocol) — NEVER submit a 4,000-word *Nature* Methods section with only 1 citation!
4. **Zero Journal-Format Cross-Contamination & Strict Main-Text ↔ Figure ↔ Legend Sync**:
   - **Never mix Cell Press `STAR Key Resources Table` into *Nature* Portfolio Methods** (in *Nature / NCB / Nat Cancer*, use the **Nature Portfolio Reporting Summary** and put antibody RRIDs & primer sequences in a **Supplementary Table**, never referencing `"listed in the Key Resources Table"`!).
   - **Never scrub a model/cohort label out of Main Text while leaving it on Figure Legends & Axes** (e.g., calling it `"the two-feature spatial score"` in Results while Fig. 3i and its Legend say `Model_V1` and `Feat_A + Feat_B`!). Either clean internal code names across **ALL THREE** (`Main Text + Legends + Figures`), OR define clean human shorthand once on first mention in Main Text (`"a two-feature spatial score (Model A; Fig. 3i)"`).
   - **Exact Physical Scale Bars Everywhere (Zero Phantom Claims!) & 100% Plot-Axis / Schematic ↔ Text/Legend Cross-Check**: Every MRI, H&E, IHC, and mIF legend MUST state an exact numeric scale bar (`Scale bar, 100 µm` or `Scale bar, 1 cm`) **ONLY WHEN that calibrated scale bar is physically drawn and visibly verified on the image** (if raw MRI lacks a drawn bar, either stamp a calibrated vector bar or report exact FOV dimensions — NEVER claim a phantom scale bar!). Cross-verify **100%** of (a) numerical metrics (`µm`, `AUC`, `HR`, `P`, `n`, gene/cell labels) printed inside schematics against data panels, AND (b) **statistical metric types (`Spearman ρ` vs group difference `Δ` vs `OR`/`HR` vs `AUC`) and sample sizes `n`** printed on EVERY rendered Main & Supplementary plot axis against both the Results prose and Figure Legends (preventing plot-vs-legend drift after figure revisions!). Avoid Markdown star collisions (`**q* < 0.01` breaks rendering; escape `\*` or write `q < 0.01`).

---

## Part 5 — Master Cross-Skill Conflict-Resolution Matrix (22 Pairs — Zero Rule Collisions!)

Whenever two writing rules appear to pull in opposite directions, ALWAYS apply these exact precedence resolutions:

| Rule A | Potential Tension With Rule B | **Exact Conflict-Free Resolution** |
| :--- | :--- | :--- |
| **1. Abstract quantitative anchors** (`01`) | **Abstract numeric & stat-equation restraint (`98.2%` zero stat equations!)** (`14`) | Keep **`0–3` crisp scale/effect numbers** in mechanistic Abstracts (up to **`2–5`** in clinical/AI Abstracts) and **ZERO inline `ρ = / r = / P =` equations** (`≤ 1` headline `AUC`/`HR` only in clinical/AI papers; reserve `P` for *Nat Med* trial primary endpoints). |
| **2. Statistical rigor (`P`, `n`, FDR, two-sided)** (`06`, `07`) | **Headline-Numbers-Only & Paired-Stat Law** (`14`) | Put **100% of exact `P/q`, `n`, test names, and CIs** on Figures, Captions, and Source Data; in Results prose, keep **`≤ 2.5` inline effect equations `/ 1kw`** (`decimals ≤ 11–14/1kw`), AND whenever an inferential effect size (`HR`/`OR`/`ρ`/`C-index`) IS reported inline, **pair it with `P` or `95% CI`** (never strip `P` to leave naked statistics!). |
| **3. `P4` Specificity & alternative-hypothesis disproof** (`13`) | **Generalized Defensive-Clause Ceiling (`≤ 4.5–5.5 / 1kw`)** (`14`) | `P4` is an **analytical/experimental evidence requirement**, NOT lawyerly prose! State biological specificity cleanly in `≤ 1` plain sentence per module; place all leakage guards, grid sweeps, batch checks, and re-estimation notes in **Methods + Supplementary Figures**. |
| **4. `55–68` Main-Text unique refs + `3–5`/subheading** (`09`) | **Concise `25–29w` sentences & `1–3` anti-stuffing** (`09`, `14`) | Cite each named tool, signature, cohort, or trial inline (`1–2` refs) inside short 1-claim sentences across `3–4` crisp `120–165w` paragraphs per subheading — zero stuffing, zero monster sentences! |
| **5. `51.4%` subheading synthesis closures** (`03`) | **Avoid robotic LLM template repetition** (`14`) | Close **`45–55%`** of Results subheadings (3–4 of 7) with varied synthesis stems; end the remaining subheadings directly on a strong empirical finding or forward pivot. |
| **6. Tight Discussion (`20–26w` med, `≤ 18%` formulaic openers)** (`04`, `14`) | **4-Layer Elevation + `+10–14` NEW refs + Limitations** (`04`, `09`) | Target **`880–1,150` words** (`5–6` balanced paragraphs; *Nature* `700–850w`); lead with thematic biological sentences (**NEVER** force `≥55%` template openers!), add **`≥ 10` brand-new citations** (`disc_new`) rather than recycling Intro/Results refs, and keep Limitations concise (`2–3` high-level scope boundaries). |
| **7. Strict `1-Panel = 1-Unique-Letter` (`90.4%`)** (`10`, `sci-plot`) | **Track-B high-density chart consolidation** (`11`, `sci-plot`) | Track-B helpers (`plot_multi_cluster_volcano`, `plot_split_violin`, `plot_roe_bubble_heatmap`) unify homogeneous data into **ONE single plot** (= 1 unique letter); never bundle two different chart types under one letter. |
| **8. Journal Main-Figure page caps (`5–7` Figs)** (`10`, `11`) | **Real visual Hero Space (`35–55%` of plate area)** (`10`, `sci-plot`) | Protect `1–2` flagship real-image panels per relevant Main Fig at Tier-1 priority (`93`) with generous `115–174 mm` Hero zones, and cleanly offload QC, extra patient slides, single-channel splits, and secondary cohorts to paired `ED Fig. / Fig. S`! |
| **9. Memorable biological concept naming & domain terms** (`00`, `13`) | **Pre-Writing Concept Glossary & Anti-Formula/Unit Hygiene** (`14`, `16`) | Define every score (`plasticity score`), spatial zone (`perivascular/proximal` vs `distal`), and lineage marker **ONCE** before Results (or visually in a compact schematic panel) — then write natural biological nouns instead of repeating `Module A − Module B`, `GENE CPM`, `within ≤50 µm`, or `CD31+ vessels`! |
| **10. Splitting long sentences (`25–29w` Results, `20–26w` Disc)** (`14`) | **Human-median cadence burstiness (`CV 0.44–0.55`, `20–28% <= 18w`)** (`14`) | Break every `> 38w` Results / `> 32w` Discussion sentence at `;`, `whereas`, `while V-ing`, and `alongside`; interleave natural `11–17w` observational/reasoning sentences instead of metronome 28w walls. |
| **11. Banning notebook jargon & clipped plot abbreviations** (`14`, `sci-plot`) | **1:1 Text ↔ Figure ↔ Legend terminology sync (`sync-figures`)** (`06`, `11`) | Clean internal IDs (`PipeV2_DropAll`, `CohortA_39`) AND clipped period-abbreviations (`Epi.`, `Str.`, `Vasc.`, `Tum.`, `Val.`) across **ALL THREE** (`Figures + Legends + Main Text`), and verify 1:1 numeric/chart alignment with `audit_manuscript.py sync-figures`! |
| **12. Median-Bullseye prose restraint (`0–2 P/1kw`, `0` em-dashes)** (`14`) | **Journal-specific clinical reporting & valid scientific compounds** (`03`, `07`, `15`) | Match the **journal-specific** target (*Cell/NCB* `0.0–1.5 P/1kw`, *Nature/Nat Commun* `0.3–2.0`, *Nat Med* clinical trials `1.5–4.5`); preserve standard biomedical compounds (`anti-PD-1`, `non-small-cell`, `single-cell`), while unpacking ad-hoc `-`/`–` stacks (`pathway–receptor`, `stroma-encased`, `single-modality`). |
| **13. Anti-Sparse Main Plates (`≤76%` white, `KM+Risk`) vs Relaxed Supp/ED (`≤88%` white)** (`10`, `sci-plot`) | **Minimal-Text Plot Policy & Anti-Padding (`≥5 pt`, zero gridlines/fake contours)** (`sci-plot`) | Achieve Main-Figure visual substance via **real imaging anchors and genuine multi-dimensional encodings (KM + CI + Risk Table, OncoPrint, clustered heatmaps)** — NEVER by adding narrative prose boxes, background gridlines, shrinking fonts below `5 pt`, or slapping decorative 2D KDE contour lines onto small-`n` (`<300`) scatter plots! |
| **14. Headline-Numbers-Only & Zero Tabular Chart Recitals** (`14`) | **Multi-cohort / clinical / AI quantitative transparency** (`03`, `09`) | Never recite `≥ 4` paired `number + label` rows inside one sentence (`28.4 µm for A, 31.2 µm for B...` or 9 AUROCs); report clean **ranges** (`median 28–42 µm vs 82 µm`, `AUROC 0.71–0.83`) + 1–2 biological headlines in prose and let Figures/Captions carry every exact row! |
| **15. Multi-Figure Experimental / Mouse / Spatial Schematics (`≥2–3` Main Figs)** (`10`, `sci-plot`) | **Full-Page Millimeter Height Caps (`215–220 mm`) & Zero LLM Image Generation** (`11`, `sci-plot`) | Use **compact `22–38 mm` editable vector schematics** (`mouse_timeline_schematic`, `cell_assay_schematic`, `spatial_workflow_schematic` / distance-zone diagram) built via programmatic SVG / R `grid` / Illustrator / BioRender — NEVER direct LLM/diffusion image generation — to visually define spatial cutoffs and experimental timelines without bloating prose! |
| **16. Trimming stats, `µm` spam & QC scaffolding from Results** (`14`, `16`) | **Meeting Target-Journal / `~6,000w` Narrative Substance (`pure-prose floor`)** (`14`, `15`) | **NEVER pad deleted stats with Methods/QC engineering prose (registration scripts, parameter grids, skip stems)!** Reinvest freed word budget into **biological story beats**: biological phenomenon descriptions, falsification turns, mechanistic sense-making (`interp_1k ≥ 0.6–1.3/1kw`), and Discussion literature dialogue (`+10–14` NEW refs). |
| **17. Active human `"We"` voice & structured Discussion** (`03`, `04`, `14`) | **Avoiding ALL-sentence gerund/`Across`/`We next` monotony & Discussion templates** (`08`, `14`) | Enforce opener diversity across **ALL sentences** (not just paragraph #1: gerund `≤ 7%`, `Across/Within/Under ≤ 4%`, `We next/then/also/further ≤ 5.5%`); in Discussion cap formulaic transition openers at **`≤ 18%`** and `First/Second` at `≤ 1` paragraph. |
| **18. Vivid Biological Storytelling (Causality & Protagonist)** (`00`, `16`) | **Wet-Lab Perturbation Firewall (Zero Unperturbed Mechanism Overclaim)** (`13`, `14`, `16`) | Tell a gripping biological story strictly around the **experimentally perturbed causal axis (`[WET-LAB PERTURBED]`)**; for **unperturbed** omics/spatial axes (`[OMICS/SPATIAL OBSERVED]`), write faithful spatial co-enrichment in Results (`co-expressed`, `spatially coincided with`) and place biochemical mechanism hypotheses ONLY in Discussion with explicit hedging (`raises the testable hypothesis that...`). |
| **19. Lineage/Subtype Precision (`mIHC / scRNA-seq`)** (`03`, `06`) | **Canonical Single-Lineage Marker-Prefix Restraint** (`14`) | State canonical single-lineage markers (`CD31+ vessels`, `α-SMA+ stroma`, `PanCK+ tumour`, `FOXP3+ Tregs`) **ONCE** on panel definition (`≤ 2×` in Results; total `Marker+` `≤ 14/1kw`), then write plain biology (`vessels`, `stroma`, `tumour cells`); retain `Marker+` ONLY when actively distinguishing ≥2 subtypes within the same lineage. |
| **20. Spatial-Omics Quantitative Precision** (`03`, `07`) | **Zero Micrometer (`µm`) & Technical-Bin Spam** (`14`, `16`) | Report exact pixel/bin resolution (`8 µm`, `55 µm`, `40 µm`) ONCE (and in Methods/Legends) and keep Results `µm` mentions `≤ 12` (`≤ 3.0/1kw`); refer to biological tissue (`perivascular tumour cells`, `adjacent stroma`) rather than repeating `epithelial bins` / `stromal bins`. |
| **21. Comprehensive Multi-Cohort Validation (5–10 cohorts)** (`13`) | **Anti-Roll-Call Biological Narrative (No Dataset Point-by-Point Catalog)** (`16`) | Group external cohorts by **2–3 progressive biological questions** (*Generality? → Treatment-direction inversion vs prognosis? → Intrinsic vs therapy-induced?*) instead of reciting `In Cohort A... In Cohort B... In Cohort C...`; keep accession tables (`GSE/NCT`) on Figures & Methods. |
| **22. Single-Pass Efficiency** | **Human-Grade Readability & Zero Overload (`Two-Pass Rule`)** (`SKILL.md`, `16`) | **NEVER deliver single-pass LLM prose!** Always run **Pass 1** (biological story + complete evidence + citations) followed by a dedicated **Pass 2 Read-Aloud Humanization & De-clutter Pass** verified by `audit_manuscript.py` (`audit` + `sync-figures`). |
