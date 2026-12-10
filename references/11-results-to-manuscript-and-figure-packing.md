# End-to-End Pipeline: Data/Results Notes → Millimeter-Bounded Figure Storyboard → Full Manuscript Expansion (`sci-paper-writing` × `sci-plot` Linkage)

> **Purpose**: Transform raw experimental/omics analysis notes, result tables, and candidate plots into a **physically valid, journal-calibrated Main + Extended Data/Supplementary Figure Storyboard** (zero page-size overflow!), and expand the approved storyboard into a **complete, synchronized CNS manuscript** with zero fabricated numbers.

---

## 1. The 5-Stage End-to-End Expansion Pipeline (Mode D)

When the user provides **data files, analysis summaries, or a Results description document** (`.md`, `.docx`, `.csv`/`.tsv`, or free-form notes) and asks to plan figures and write the manuscript, execute these 5 stages in strict order:

### Stage 1 — Atomic Evidence Extraction & Grounding Audit
- Parse the user's data/results document into an **Atomic Finding Table**:
  - `Finding ID` | `Biological Claim` | `Assay / Modality` | `Sample Size n (biological unit)` | `Key Quantitative Stats (fold/HR/AUC/r/P/FDR)` | `Causal Evidence Tier (Tier 1–4)` | `Candidate Chart Type`
- **Strict Anti-Fabrication Rule**: NEVER invent unverified `P` values, sample sizes `n`, fold changes, gene rankings, or ethical protocol numbers. Whenever a critical stat or reagent detail is missing from the source document, insert an explicit `[TODO: confirm exact n / P / catalog no.]` placeholder and list all TODOs at the end.

### Stage 2 — Study Archetype Lock & Initial Main/Supp Triage
- Classify the work into one of the **5 Study Archetypes** ([00-strategic-narrative-design.md](./00-strategic-narrative-design.md)) and lock the **Target Journal** (`nature`, `nat_med`, `cell`, `cancer_cell`, `science`, `nat_cancer`, `nat_commun`, `clin_cancer_res`).
- Triage every atomic finding into **Main Figure (`Fig. 1–N`)** vs **Extended Data / Supplementary (`ED Fig. 1–M` / `Fig. S1–SN`)** using the empirical 3-Second Triage Law ([10-figure-and-supplement-architecture.md](./10-figure-and-supplement-architecture.md)):
  - **Main**: Schematic/working model, **flagship real visual anchors (`MRI/CT`, `H&E`, `IHC`, `mIF/CODEX`, `gross excised tumors / IVIS`, `organoids` — reserving `35–55%` of the Main Figure's physical space!)**, headline UMAP/spatial discovery, core crosstalk/pathway, decisive *in vivo* KO/rescue/ICB synergy, primary clinical validation.
  - **Proactive Visual Anchor Recommendation (When Unclear)**: If the user's source document contains ONLY statistical/omics outputs without mentioning real imaging, explicitly recommend `1–3` concrete "Seeing-is-Believing" visual anchors (clinical MRI/CT, H&E, mIF/IHC boundary FOV, gross tumor/IVIS photos) suited to the study archetype, and reserve exact Hero Visual placeholder frames if the user plans to insert them!
  - **Strict `1-Panel = 1-Unique-Letter` Synchronization**: Every independent statistical/omics chart MUST be its own panel entry receiving its own unique letter (`a, b, c...` / `A, B, C...`) — NEVER bundle multiple distinct charts under one index (`Fig. 1a`). Pair a real image (`a`) with its cohort quantification (`b`) as adjacent separate letters.
  - **Supp/ED**: QC/batch metrics, flow gating, KO/KD efficiency, toxicity/body weight, negative/null controls, exhaustive marker dotplots, extra patient imaging replicates / single-channel splits, per-patient/subgroup splits, secondary model repeats, algorithm ablations.

### Stage 3 — Physical Millimeter Page-Budget Check & Overflow Rebalancing (`sci-plot` Linkage!)
**CRITICAL**: Journals enforce strict full-page physical width and height ceilings. Cramming 12–15 complex panels into one Main Figure destroys typography (`< 5 pt` unreadable labels) and triggers editorial revision.

Run the built-in millimeter shelf-packing checker BEFORE drafting prose or rendering final figures:
```bash
python scripts/audit_manuscript.py plan-figures --journal nature --input draft_storyboard.json --rebalance --out final_storyboard.json
```

#### 3.1 Journal Physical Full-Page Canvas & Figure Count Limits (Synced with `sci-plot`)

| Target Journal | Full-Page Width (`W_max`) | Usable Plate Height (`H_max`, excl. caption/margins) | Max Main Figs (Ideal) | Max Panels / Main Fig (Ideal) | Paired Supp / ED Limit |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Nature** | **`180 mm`** | **`220 mm`** *(full page 247 mm)* | **`5–6`** *(ideal `5`)* | **`8–10`** *(ideal `8`)* | Up to **`10` Extended Data Figs** (`180×220 mm` each) |
| **Nat Med** | **`180 mm`** | **`215 mm`** | **`5–6`** *(ideal `5`)* | **`6–8`** *(ideal `6`)* | Up to **`10` ED Figs** + Supp Figs |
| **Nat Cancer / Genet / Immunol / Methods / Commun** | **`180 mm`** | **`220 mm`** | **`6–7`** *(ideal `6–7`)* | **`8–10`** *(ideal `8`)* | Up to `10` ED Figs (*Nat Commun*: unlimited Supp) |
| **Cell / Cancer Cell / Immunity / Cell Rep Med** | **`174 mm`** | **`215 mm`** *(full page 230 mm)* | **`7`** *(strict ceiling `7`)* | **`9–11`** *(ideal `9`)* | **Exact `1:1` pairing** (`Fig. S1–S7`, `174×215 mm` each) |
| **Science / Sci Transl Med / Sci Adv** | **`184 mm`** | **`218 mm`** *(full page 235 mm)* | **`6–7`** *(ideal `6`)* | **`8–10`** *(ideal `9–10`)* | Generous Supplementary PDF (`8–14` Figs) |
| **Clin Cancer Res** | **`178 mm`** | **`210 mm`** | **`5–6`** *(ideal `5`)* | **`5–7`** *(ideal `5`)* | `6–10` Supp Figs |

#### 3.2 Minimum Readable Panel Footprints (`w_mm × h_mm`, Synced 1:1 with `sci-plot`)

| Chart Type (`chart_type` key) | Minimum Readable `(W × H mm)` | Typical Row Slot (`180 mm` wide) | Space-Saving `sci-plot` Upgrade When Tight |
| :--- | :---: | :---: | :--- |
| `schematic` / `working_model` | **`165–177 × 70–85 mm`** *(or half-row `88 × 46`)* | Full or 1/2 row | BioRender / Illustrator vector art (cite in text first + reserve `1:1 mm` placeholder!) |
| `mouse_timeline_schematic` / `cell_assay_schematic` / `spatial_workflow_schematic` | **`76–90 × 28–44`** / **`62–72 × 28–34`** / **`76–112 × 36–42 mm`** | Compact strip (`15–22%` H) | *In vivo* dosing timeline, *in vitro* assay setup, or spatial/CN workflow (`add_schematic_placeholder()` / `plot_schematic_placeholder_r()` when BioRender art pending!) |
| **`hero_pathology_strip` / `hero_mif_codex_panel` / `hero_radiology_mri_ct`** | **`174–180 × 66–78 mm`** *(Full-Width Hero Band!)* | **Full row (`35–45%` height!)** | Never squish! Multi-group H&E/IHC/mIF + zoom or Pre/Post MRI/CT (`create_visual_hero_layout()`) |
| **`pathology_he_ihc` / `mif_hero` / `radiology_mri_ct` / `gross_tumor_ivis`** | **`115 × 58–68 mm`** *(2/3-Width Visual Hero!)* | **2/3 row** (pair w/ 1/3 quant!) | Representative H&E/mIF/MRI/excised tumors with ruler; never shrink `< 80 mm` wide! |
| `spatial_zoom_mif` / `histology` / `ihc` / `organoid_microscopy` / `western_blot` | **`86–88 × 52–60 mm`** | **1/2 row** | Minimum readable single-FOV histology/organoid/blot; move single-channel splits & extra patient slides to Supp |
| `umap` / `spatial_map` | **`58 × 55 mm`** | 1/3 row | Use `add_umap_corner_axes()` (recovers ~12 mm!) + inline labels |
| `heatmap` / `pseudotime_cascade` | **`86 × 60 mm`** | 1/2 row | Show top 20–30 genes; put full gene matrix in Supp |
| `dotplot` (grouped markers) | **`88 × 55 mm`** | 1/2 row | Use `+90°` tilted italic genes; full 40-gene panel → `Fig. S1` |
| `oncoprint` / `km_risk_table` | **`86 × 68 mm`** | 1/2 row | Merge clinical tracks cleanly; secondary cohorts → Supp |
| `forest_plot` / `swimmer` | **`86 × 54 mm`** | 1/2 row | Trim non-significant covariates into Supplementary Table |
| `chord` / `alluvial` / `upset` | **`64 × 56 mm`** | 1/3 row | Limit to top 6–8 interactions/sets |
| `bar` / `box` / `violin` / `raincloud` / `paired_slope` | **`43 × 42 mm`** | **1/4 row** (4 per row!) | Use `smart_rotate_xticklabels()` (`+45°`); combine 2 conditions via `plot_split_violin()` |
| `lollipop` / `diverging_enrichment` | **`62 × 46 mm`** | 1/3 row | Use **`plot_diverging_enrichment()`** (opposite-embedded labels save **40% width**!) |
| `volcano` / `scatter` / `roc` / `boundary_gradient` / `ripley` | **`46 × 46 mm`** | **1/4 row** (1:1 square) | Merge 4–8 cluster volcanoes into **1 `plot_multi_cluster_volcano()` (`88 × 48 mm`)**! |
| `roe_matrix` / `corr_matrix` / `neighborhood_matrix` | **`54 × 52 mm`** | 1/3 row | Merge upper/lower correlations into **1 `plot_split_corr_matrix()`** |
| `waterfall` / `spider` / `milo` / `shap` | **`58 × 46 mm`** | 1/3 row | Compact ticks (3–5) & zero background gridlines |

#### 3.3 The 4-Tier CNS Overflow Rebalancing Protocol (Apply in Strict Priority Order!)

Whenever a Main Figure exceeds `H_max` (e.g., packed height `> 220 mm` in *Nature* or `> 215 mm` in *Cell*) OR total panels exceed the journal cap OR total Main Figures exceed the journal cap (`> 5` in *Nature*, `> 7` in *Cell*):

1. **Tier 1 — Priority Demotion to Paired `ED Fig. X` / `Fig. S_X` (First Resort!)**:
   - Demote panels strictly in reverse causal priority: `QC/Batch` (`0.55×`) → `Gating/KO Efficiency/Toxicity` (`0.51×`) → `Negative/Null Controls` (`0.62×`) → `Per-Patient/Subgroup Splits` → `Exhaustive Marker Dotplots` → `Secondary Model / Extra Validation Cohort`.
   - Maintain **1:1 logical pairing** (`Fig. 3` overflow moves to `Fig. S3` or `ED Fig. 5–6`, NEVER dumped randomly into an unrelated supplement!).
2. **Tier 2 — `sci-plot` High-Density Chart Consolidation (Recover 35–60% Area Without Losing Information!)**:
   - `≥ 3` per-cluster Volcano plots (`3 × 46×46 mm`) ⟹ **1 `plot_multi_cluster_volcano()`** (`88 × 48 mm`).
   - `≥ 2` side-by-side group Violins (`2 × 43×42 mm`) ⟹ **1 `plot_split_violin()`** (`56 × 42 mm`).
   - Long-label GSEA Bar + separate NES bar (`110 mm` wide) ⟹ **1 `plot_diverging_enrichment()`** with opposite-embedded labels (`68 × 48 mm`).
   - Separate abundance bars + statistical heatmap ⟹ **1 `plot_roe_bubble_heatmap()`** (`56 × 52 mm`).
   - Separate UMAP + separate lineage bar + separate legend ⟹ **1 `plot_atlas_umap_composite()`** (`88 × 60 mm`).
3. **Tier 3 — Split Dense Main Module into 2 Consecutive Main Figures (Only When `Current Main Figs < Journal Cap`)**:
   - Example: A 5-figure *Cancer Cell* draft (cap `7`) has an overflowing 14-panel `Fig. 3` (Spatial Niche + L–R Mechanism + In Vitro Co-culture). Split cleanly into **`Fig. 3` (Spatial Niche Architecture, 7 panels)** + **`Fig. 4` (L–R Mechanism & Co-culture, 7 panels)**, and shift `Fig. 4–5` → `Fig. 5–6`!
4. **Tier 4 — Cross-Journal Main-Figure Compression (When `Current Main Figs > Journal Cap`, e.g., 7-Fig Draft → 5-Fig *Nature*)**:
   - Merge adjacent discovery figures (`Fig. 1 + Fig. 2` → condensed `Fig. 1`; `Fig. 5 + Fig. 6` → combined Genetic + Pharmacological `Fig. 4`) and promote orthogonal assays into *Nature*'s generous **`8–10` Extended Data Figures**!

#### 3.4 Pre-Flight Quality Gate & `sci-plot` Handoff (SSOT: [10-...md](./10-figure-and-supplement-architecture.md) §4–§5 & `sci-plot`)
Before locking `storyboard.json`, verify all 5 items (full rules in [`10`](./10-figure-and-supplement-architecture.md) §5 & [`15`](./15-journal-format-and-standards-matrix.md)):
1. **Anti-Sparse**: Every Main Fig has ≥1 real visual Hero or high-density composite (`52–72%` white; flag `>76%`); primary survival uses `km_risk_table`; `0` dropped real visuals on disk.
2. **Relaxed Supp/ED**: Keep Supp/ED clean (`≤88%` white, unadorned small-`n` scatters — no KDE padding); merge only fragmented `≤4`-panel `<50%`-height siblings.
3. **BioRender-First Multi-Figure Schematics (Cite First → Reserve `1:1 mm` Placeholder)**: Assign exact panel letters for `study_design`, `mouse_timeline_schematic`, `cell_assay_schematic`, `spatial_workflow_schematic`, and `working_model` BEFORE drafting so Results text & Figure Legends already cite them cleanly; during Main Figure layout, either tight-crop the user's BioRender `.pdf`/`.ai` OR insert a clean `1:1 mm` dashed placeholder (`add_schematic_placeholder()` / `plot_schematic_placeholder_r()`) — NEVER crude code box-and-arrow flowcharts — and cross-check 100% numeric & spelling sync once BioRender art is dropped in.
4. **Zero LLM Image Generation + R-First `sci-plot`**: Ban direct LLM/diffusion image generation for ALL plots, plates, real images, and schematics; hand off to `sci-plot` (R-first when available/data-native, Python for `.h5ad`/Python-native).
5. **Plate QA**: Run `python sci_plot_py.py --audit-plate <assembled_dir> --journal <target>`.

### Stage 4 — Lock Shared `storyboard.json` (Single Source of Truth!)
Present the rebalanced Storyboard Table to the user for 1-turn confirmation before full-text expansion: exact Main Fig count (`Fig. 1..N`), packed height (`e.g., 196 / 220 mm — OK`), panel letters (`a–h` / `A–I`), chart types & `(w_mm, h_mm)` specs for `sci-plot`, and paired `ED Fig. / Fig. S` allocation.

### Stage 5 — Synchronized Full-Manuscript Expansion
Expand all sections in strict sequence using finalized panel IDs + the **Main-Text Reference Waterfall** (`≥50–68` unique Main-Text refs; see [`09`](./09-citation-and-reference-architecture.md)):
1. **Results** ([`03`](./03-results-and-subheadings.md), [`08`](./08-comprehensive-phrasebank-and-collocations.md), [`16`](./16-full-results-corpus-and-anti-stiffness-id.md)) — 1:1 panel sync, 4-tier certainty verbs, `3–5` unique refs/subheading (`22–32` total via verifiable `[CITE: topic]` slots, never fabricated).
2. **Figure Captions** ([`06`](./06-figure-captions.md)) — 1:1 panel letter alignment, `5:1` `-ing` syntax, stats & scale-bar disclosures.
3. **Reverse-Engineered Introduction** ([`00`](./00-strategic-narrative-design.md), [`02`](./02-introduction.md)) — `P1 10% → P2–P3 37% → Final 28%`, `18–26` unique refs.
4. **4-Layer Discussion & Limitations** ([`04`](./04-discussion.md)) — zero raw stats in P1, `+11–15` brand-new refs (`16–25` total).
5. **Title (3 ranked options), Abstract & Micro-Texts** ([`01`](./01-title-and-abstract.md)).
6. **Methods / STAR★METHODS + Cover Letter** ([`07`](./07-methods-and-star.md), [`05`](./05-cover-letter.md)) — Reproducible Conciseness + `+12–25` Methods refs (`68–90` total paper refs).
7. **Automated Gate**: Run `python scripts/audit_manuscript.py audit --section all --journal <target> --file full_manuscript.md` until `0 FAIL`.
