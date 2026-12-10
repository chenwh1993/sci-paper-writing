# Figure & Subpanel Distribution and Main-vs-Supplement Content Architecture (`n = 1,215` CNS Manuscripts)

Empirically distilled from **1,215** high-impact tumor-omics manuscripts (2023–2026, spanning 22 journals), **50,030** Main-Figure-only vs **22,709** Supplement/Extended-Data-only Results sentences, and **3,965** Main vs **2,771** Extended Data full captions.

---

## 1. Journal-Specific Main Figure, Extended Data / Supp Figure & Subpanel Budgets

### 1.1 Overall High-IF Benchmarks
- **Main Figures / paper**: **`5–7`** (strictly journal-dependent: *Nature/Nat Med* = **`5`**, *Science/Nat Methods/Nat Genet* = **`6`**, *Cell/Cancer Cell/Immunity/Nat Cancer/Nat Immunol/Nat Commun* = **`7`**).
- **Panels per Main Figure**: Median **`8` panels** (IQR **`6–11`**, P10–P90 `4–14` — typically `a–h` / `A–I`). Total main panels per paper: **~40–63 panels**.
- **Extended Data / Supplementary Figures / paper**: Median **`7–10`** peer-reviewed ED/S-Figs (Cell Press strictly enforces **1:1 pairing `Fig. 1–7 ↔ Fig. S1–S7`**; Nature Portfolio allows up to **`10` Extended Data Figs** plus additional Supplementary Figs).
- **Panels per Extended Data / Supp Figure**: Median **`6–8` panels** (IQR `4–11`; full-page ED/Cell S-Figs hold **`8` panels**!).

### 1.2 Exact 20-Journal Budget Matrix (Verified 2023–2026)

| Target Journal | Main Figs Median (IQR) | Extended Data Figs (IQR) | Supplementary Figs (IQR) | Panels / Main Fig | Panels / Supp/ED Fig | Architectural Signature |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nature** | **`5`** (`5–5`, P10–P90 `4–5`) | **`9`** (`8–10`, cap `10`) | `3` (`2–9`) | **`8`** | **`8`** | Ultra-tight 4–5 Main Figs + heavy peer-reviewed Extended Data (`8–10` full plates) |
| **Nat Med** | **`5`** (`4–6`) | **`7`** (`6–10`, cap `10`) | `9.5` (`5–17`) | **`6`** | **`5`** | Cleaner clinical curves/swimmer plots in 5 Main Figs; deep trial safety/subgroups in ED+Supp |
| **Science** | **`6`** (`5–6`) | — | **`13`** (`9–14`) | **`10`** | **`6`** | Dense 10-panel Main Figs + large Supplementary PDF |
| **Cell / Cancer Cell / Immunity / Mol Cell** | **`7`** (`6–7`; *Immunity* `7–7`) | — | **`7`** (`7–8`, **exact 1:1**) | **`9–10`** | **`8`** | **Strict 1:1 pairing** (`Fig. 1 ↔ Fig. S1` ... `Fig. 7 ↔ Fig. S7`, same `8–9` panel density!) |
| **Nat Cancer / Nat Immunol / Nat Cell Biol** | **`7`** (`6–7`) | **`8–9`** (`6–10`) | `1–6` | **`8–10`** | **`6–8`** | 6–7 Main Figs backed by 8–9 Extended Data plates |
| **Nat Genet / Nat Methods / Nat Biotechnol** | **`6`** (`5–6`) | **`8–9`** (`5–10`) | `3–12.5` | **`7–9`** | **`5–6`** | 6 Main Figs; *Nat Methods/Biotechnol* offload extensive benchmarks/ablations to `11–12` Supp Figs |
| **Nat Commun** | **`6–7`** (`5–7`, `n=1,927`) | — | **`10–12`** (`7–14`) | **`8`** | **`5`** | 6–7 Main Figs + generous Supplementary Info (`10–12+` Figs) |
| **Cell Rep Med** | **`6.5`** (`6–7`) | — | **`7`** (`6–11`) | **`8`** | **`6`** | Cell Press 1:1 style (`6–7` Main + `7` S-Figs) |
| **Sci Adv / Sci Transl Med / Sci Immunol** | **`6–7`** (`5–7`) | — | **`7–10`** (`4–15`) | **`7–9`** | **`4–5`** | 6–7 Main Figs + `7–10` focused Supp Figs |
| **Cancer Discov / Cancer Res / J Clin Invest** | **`6–7`** (`6–7`) | — | **`8–10.5`** (`7–19`) | **`8–9`** | **`4–6`** | Classic 6–7 oncology Main Figs + `8–11` Supp Figs |
| **Clin Cancer Res** | **`5`** (`4–6`) | — | **`7`** (`6–14`) | **`5`** | **`3`** | Compact clinical-translational layout (`5` Main × `5` panels) |

---

## 2. What Goes into Main Figures vs Extended Data / Supplementary Figures? (Empirical Decision Matrix)

Derived from **`50,030`** Main-only vs **`22,709`** Supp-only Results sentences AND **`3,965`** Main vs **`2,771`** Extended Data captions:

> **The 3-Second Triage Law**:
> - **MAIN Figure** = Any panel whose removal **breaks the core logical causal chain** (the headline discovery, schematic/working model, representative spatial/mIF proof, decisive *in vivo* KO/rescue, or primary clinical validation).
> - **EXTENDED DATA / SUPPLEMENTARY Figure** = Any panel that answers a **reviewer's rigor, QC, control, validation-repeat, or granular breakdown question** without advancing a brand-new plot twist.

| Content Category | Empirical Signal (Main vs Supp/ED) | Verdict | Exact Split Rule (What Stays in Main vs Moves to Supp/ED) |
| :--- | :--- | :---: | :--- |
| **1. Study Design Schematic & Final Working Model** | **`7.44×`** in text / **`2.23×`** in caps (`35.8%` Main vs `16.0%` ED) | **MUST BE MAIN** | Put cohort/experiment workflow in **`Fig. 1a`** and final mechanistic synthesis diagram in the **last panel of final Main Fig** (or Cell Graphical Abstract). |
| **2. Decisive *In Vivo* Efficacy, KO/Depletion Rescue & ICB Synergy** | **`1.69×`** in caps (`20.8%` vs `12.3%`) / **`1.27×`** in text | **STRONG MAIN** | Put primary tumor growth curves, endpoint burden, survival, and anti-PD-1 synergy in **Main (`Fig. 5–7`)**; put secondary mouse models, dosing pilot curves, and individual spider plots in **Supp/ED**. |
| **3. Core Single-Cell / Spatial Discovery UMAP & Cell-State Shift** | **`1.59×`** in text / **`1.19×`** in caps (`24.1%` Main) | **STRONG MAIN** | Put the headline atlas UMAP + key compositional shift bar/boxplot in **Main (`Fig. 1–2`)**; put UMAP split by sample/batch/donor and secondary subclusters in **Supp/ED**. |
| **4. Headline Cell–Cell Communication / Niche Hub** | **`1.67×`** in caps (`1.19×` in text) | **MAIN (Headline)** | Put the focal ligand–receptor circuit/circle or niche heatmap in **Main**; put full all-pair CellChat/CellPhoneDB interaction matrices in **Supp/ED**. |
| **5. Clinical Survival (KM), Multivariable Cox & Predictive ROC/AUC** | **`1.41×`** in caps (`17.8%` vs `12.6%`) | **MAIN (Primary)** | Put primary discovery + lead external validation KM/AUC/forest plot in **Main (`Fig. 6–7`)**; put extra validation cohorts, cutoff sensitivity, and sex/stage subgroup KMs in **Supp/ED**. |
| **6. Spatial Map, Multiplex IF / IHC / CODEX Histology** | **`1.24×`** in text / **`1.22×`** in caps | **DUAL (Split!)** | Put **1 representative high-impact ROI + cohort quantification** in **Main**; put uncropped fields, single-channel grayscale splits, antibody controls, and extra patient slides in **Supp/ED**. |
| **7. Pathway / GSEA / TF Regulon & Trajectory / CNV** | **`1.41×`** (Pathway) / `0.94–1.14×` (Trajectory) | **DUAL (Curated)** | Keep ONLY the **1–2 causal pathways / key trajectories** in **Main**; move exhaustive GO/KEGG tables, alternate trajectory tools (Slingshot vs Monocle), and per-sample inferCNV heatmaps to **Supp/ED**. |
| **8. Exhaustive Marker-Gene Annotation Dotplots / FeaturePlots** | **`0.96×`** in caps (nearly 1:1 ED vs Main) | **MOSTLY SUPP/ED** | Keep a **compact 3–6 key-marker feature/dotplot** in Main only when defining a novel cell state; move the full 30-gene lineage annotation dotplot & top-DEG heatmap to **`Fig. S1 / ED Fig. 1–2`**. |
| **9. Method Benchmarks, Hyperparameter Ablations & Runtime** | **`0.88×`** in caps (for biology papers) | **SUPP/ED** *(Main only in *Nat Methods*)* | In biological papers, move clustering resolution sweeps, integration benchmarks, and tool comparisons to **Supp/ED**. In *Nat Methods*, lead benchmark goes to Main; stress tests & ablations go to Supp. |
| **10. Per-Patient / Per-Sex / Per-Cancer Subgroup Breakdowns** | `1.06×` caps (space-heavy) | **SUPP/ED** | Move individual donor stacked bars, patient-level heatmaps, replicate correlation scatters, and clinical covariate tables to **Supp/ED**. |
| **11. scRNA-seq / Spatial QC, Filtering, Batch & Depth Metrics** | **`0.55×` (`1.82×` enriched in ED caps!)** | **STRICTLY SUPP/ED** | **NEVER put QC violin plots (nFeature, nCount, %MT), doublet rates, Harmony pre/post-integration UMAPs, or sequencing depth in Main Figures!** Always `ED Fig. 1–2` / `Fig. S1`. |
| **12. Negative Controls, Vehicle/Isotype & Null Findings** | **`0.62×` (`1.61×` enriched in Supp text!)** | **STRICTLY SUPP/ED** | Move `"did not significantly differ"` controls, sham/isotype controls, baseline sanity checks, and unperturbed normal-organ readouts to **Supp/ED**. |
| **13. Flow Gating Strategy, KO/KD Efficiency, Indels & Mouse Toxicity** | **`0.51×` (`1.96×` enriched in Supp!)** / **`0.58×`** ED caps | **STRICTLY SUPP/ED** | **ALWAYS put in Supp/ED**: FACS sequential gating trees, CRISPR indel/WB/qPCR knockdown efficiency verification, mouse body-weight curves, serum ALT/AST/BUN, and normal-organ H&E safety panels! |

### 2.1 The `1 : 1` Section↔Main-Figure Lock & 8 High-Confusion Role Split Refinements (`n = 5,667` Papers, `39,677` Sections)

Cross-validated across **`5,667` structured tumor-omics papers (`39,677` Results sections)** from 2020–2026:
- **Exact `1 : 1` Section-to-Main-Figure Cadence (`median = 1.00`, `mean = 1.15`)**: **`81.2%`** (`32,217/39,677`) of Results subsections cite **BOTH a primary Main Figure AND a paired Supp/ED Figure**, `13.0%` cite Main only, and **only `4.2%`** cite Supp/ED only. **Actionable Law**: Avoid creating orphan Supp-only Results subsections — anchor every Results subsection to its primary Main Figure and pair its controls/replicates in the matching Supp/ED Figure!
- **8 Surgical Main-vs-Supp Refinements (Harmonized with the 13-Row Matrix Above)**:
  1. **Pivotal Negative Control (`exclude` — Only Exception to Row 12)**: Routine negative controls belong in Supp (`0.62×`), **EXCEPT when ruling out a competing mechanism directly dictates the next Results section's pivot** — keep that pivotal null comparison side-by-side in **Main**!
  2. **Combination / Synergy (`combo`)**: Main MUST display all 4 arms (`Ctrl`, `Drug A`, `Drug B`, `Combo`) on the same endpoint; never claim *"synergy"* without a reference model (`Bliss`/`Loewe`) or formal statistical interaction test.
  3. **Treatment Response & Longitudinal Change (`response` / `longitudinal`)**: Align sampling timepoints, treatment regimen, and response criteria; when claiming treatment-induced remodeling, plot the **between-group delta** in Main (move missing-pair audits and alternate time windows to Supp; never equate a single-arm correlation with treatment-specific benefit).
  4. **Biomarker Prediction & Independent Replication (`predict` / `replica`)**: Strictly separate training vs external evaluation cohorts in Main and plot Discovery and Validation side by side using the **exact same estimator, threshold, and direction**; move threshold sensitivity curves and multi-model sweeps to Supp.
  5. **Spatial Neighborhoods & Distance Gradients (`neighbor` / `distance`)**: Define cellular neighborhoods → show composition → project labels back onto tissue; always pair a representative tissue ROI right next to sample-level distance/compartment quantification in Main; move tissue masks, window/radius sensitivity, extra FOVs, and spatial null models to Supp.
  6. **Cell–Cell Talk & Trajectories (`talk` / `lineage`)**: Explicitly name sender→receiver and starting→ending states in Main, keeping computational inference strictly separate from physical colocalization or functional dependence; offload full predicted L–R pair tables and alternate trajectory algorithms to Supp.
  7. **Perturbation & Rescue (`perturb` / `restore`)**: Prove `X` was actually altered before showing downstream `Y` under matched controls (and show baseline + perturbation + rescue on the identical readout); put secondary clones/doses and knockdown efficiency checks in Supp.
  8. **Human Tissue Presence vs Independent Prognosis (`human` / `prognosis`)**: Clearly distinguish showing an axis *exists* in patient specimens from proving *independent* clinical prognosis (which requires multivariable covariate adjustment in Main; move subgroup/cutoff checks to Supp).

> **Live Peer Lookup (Optional Local Corpus)**: When a local tumor-omics index is configured, run `python scripts/query_local_corpus.py results-plan --query "<your biology/assay>" --journal <target>` (or `learn --file my_results.md`) to inspect real peer papers' exact `H1 → Hk` subheadings, Main↔Supp figure pairings, and matched role guidelines!

---

## 3. The `Fig. 1 → Fig. 7` Main Storyboard & 1:1 `Main ↔ Supp/ED` Pairing Blueprint

Empirically, Main Figures follow a strict **Discovery → Mechanism → Causal In Vivo Rescue → Clinical Translation** arc (notice *In Vivo Efficacy/Rescue* climbs monotonically from `21.2%` in `Fig. 1` → `26.5%` in `Fig. 5` → `34.0%` in `Fig. 6` → **`39.3%` in `Fig. 7`**, while *Clinical Survival/ROC* surges to **`13.8%` in `Fig. 7`**!):

| Main Figure Slot | Median Panels | Main Figure Narrative Mission | Paired Companion `Fig. S_X` / `ED Fig. X` Mission (Real CNS Pairing!) |
| :--- | :---: | :--- | :--- |
| **`Fig. 1`** | **8** (`6–11`) | **Cohort / Experimental Design (`1a`) + Core Landscape Discovery**: Study schematic, scRNA-seq/spatial UMAP atlas, primary abundance/phenotype shift across clinical groups. | **`Fig. S1 / ED Fig. 1–2`**: QC violins (UMI/gene/%MT), batch-correction check, full canonical marker dotplot/heatmap, per-patient cellular composition breakdown, cohort clinical baseline. |
| **`Fig. 2`** | **8** (`6–11`) | **Zoom-In on Lead Subpopulation / Trajectory / Spatial Niche**: Subclustering of focal myeloid/T/malignant compartment, pseudotime trajectory, signature scoring, spatial localization. | **`Fig. S2 / ED Fig. 3–4`**: Subcluster marker FeaturePlots, alternate trajectory/velocity validation, full spatial ROI gallery, per-sample reproducibility & negative subsets. |
| **`Fig. 3`** | **9** (`6–11`) | **Intercellular Crosstalk & Microenvironmental Architecture**: Spatial neighborhood/colocalization quantification, representative mIF/CODEX/Visium images, focal ligand–receptor circuit. | **`Fig. S3 / ED Fig. 5`**: Single-channel mIF splits, antibody/isotype controls, full CellChat/NicheNet interaction matrices, spatial distance sensitivity thresholds. |
| **`Fig. 4`** | **9** (`6–12`) | **Molecular Mechanism & Downstream Pathway Dissection**: GSEA/TF regulon, *in vitro* co-culture / biochemical proof (WB, ChIP, metabolomics, phosphorylation, reporter assays) defining the causal axis. | **`Fig. S4 / ED Fig. 6–7`**: Full uncropped/auxiliary blots, qPCR primers/KD efficiency checks, dose–response/time-course pilots, off-target/alternative pathway exclusion controls. |
| **`Fig. 5`** | **9** (`6–12`) | **Causal Genetic Perturbation *In Vivo***: Conditional KO / CRISPR deletion / lineage depletion showing necessity & rescue on tumor growth, immune infiltration, and survival. | **`Fig. S5 / ED Fig. 8`**: Flow cytometry gating trees, genetic KO/depletion validation in mice, unchanged baseline immune compartments (negative controls), second cell-line/model repeat. |
| **`Fig. 6` *(or `Fig. 5` in Nature)*** | **9** (`6–12`) | **Pharmacological Targeting & Combination Therapy Synergy**: Drug/antibody blockade alone and combined with anti-PD-1 / chemo / RT across orthotopic/PDX/syngeneic models. | **`Fig. S6 / ED Fig. 9`**: Mouse body-weight monitoring, liver/kidney H&E & blood chemistry toxicity panels, individual tumor spider curves, pharmacokinetic/dosing schedules. |
| **`Fig. 7` *(optional in 6–7 Fig journals)*** | **8** (`6–11`) | **Human Clinical Validation, Biomarker Prognosis & Working Model**: Multi-cohort KM survival, multivariable Cox, ICB responder ROC/AUC, human mIF confirmation + **final graphical working model (`last panel`)**. | **`Fig. S7 / ED Fig. 10`**: Additional independent cohorts (TCGA/GEO), subgroup/stage/sex stratification, biomarker cutpoint sensitivity, comparison against PD-L1/TMB. |

> **Compression Rule for 5-Figure *Nature / Nat Med* Papers**: Merge `Fig. 2+3` (Subpopulation + Spatial Niche) and `Fig. 5+6` (Genetic KO + Therapeutic Blockade), and lean heavily on **`8–10` full-page Extended Data Figures** to house orthogonal mechanistic assays, second models, and human cohort validations!

---

## 4. Real Visual / Imaging Evidence ("Seeing is Believing") & Strict `1-Panel = 1-Letter` Law

Empirically audited across **`2,091` CNS Main Figures (`8,852` panel descriptions)**:

### 4.1 Real Visual Evidence Quota (`65.1%` of Manuscripts; `39–49%` of Flagship Main Figures!)
Reviewers and readers trust direct physical visual evidence far more than abstract statistical plots alone:
- **`65.1%` (`235/361`) of CNS manuscripts** anchor key Main Figures with real visual imaging (`Cancer Cell 42.4%`, `Nature 39.4%`, `Nat Commun 44.7%`, `Cell Reports 48.7%` of all Main Figures!).
- Modality breakdown: **mIF / CODEX / IMC / confocal (`25.2%`)**, **gross excised tumors / IVIS bioluminescence / organoid / colony photos (`8.5%`)**, **H&E histopathology (`7.3%`)**, **immunoblots (`4.4%`)**, **IHC (`2.9%`)**, and **clinical radiology (MRI / CT / PET-CT)** in clinical/neoadjuvant/metastasis cohorts.
- **Planning Rules (Synced with `sci-plot`)**:
  1. **When the user HAS real imaging data**: Protect `1–2` flagship representative real-image panels per relevant Main Figure at **Tier-1 Hero Priority** (NEVER demote representative MRI/H&E/mIF/gross-tumor photos to Supplement while keeping dry barplots in Main!), and **reserve `35–55%` of the Main Figure's physical area** (`174–180 × 65–92 mm` full-width band or `115–122 × 58–82 mm` 2/3-width hero block) so morphology, lesions, and scale bars remain crystal-clear. Move extra patient slides, single-channel fluorescence splits, and uncropped blots cleanly to paired `ED Fig. / Fig. S`.
  2. **When it is UNCLEAR whether the user has real imaging**: Proactively **recommend `1–3` highest-impact "Seeing-is-Believing" visual anchors** matched to their study type:
     - *Clinical / Neoadjuvant / Response Cohort* → Paired **Pre- vs Post-treatment tumor MRI / CT / PET-CT** + matched **H&E pathologic response (pCR/MPR vs non-MPR)**;
     - *Single-Cell / Spatial TME Study* → **H&E whole-slide overview + magnified tumor–stroma boundary mIF / CODEX / IHC FOV** (`50–100 μm` scale bar) paired with adjacent cohort quantification;
     - *In Vivo Mouse / Preclinical Efficacy* → **Gross excised tumors (with physical ruler) or IVIS bioluminescence images** + representative **IHC/mIF** (`CD8`, `Ki67`, `CC3`) of Control vs Treated;
     - *Organoid / Mechanistic / AI-Pathology* → **Brightfield/IF organoid morphology**, **Western blot**, or **WSI H&E paired with AI attention/predicted spatial overlay**.

### 4.2 Strict `1-Panel = 1-Unique-Letter` Indexing Law (`90.4%` CNS Standard)
- Across `8,852` CNS panel descriptions, **`90.4%`** map **1 unique letter (`a, b, c...` / `A, B, C...`) to 1 independent plot** (pure multi-chart bundling under one letter is only `3.0%`).
- **Rule**: NEVER bundle two distinct analytical plots under a single panel index (e.g., `Fig. 1a` = UMAP + barplot is FORBIDDEN; assign `a` = UMAP, `b` = barplot!). Even for **Real Image + Quantification**, assign **adjacent separate letters** (`a` = representative MRI/H&E/mIF hero image, `b` = quantification across `n` samples). Reserve shared letters strictly for paired overview + ROI zoom / split channels of the *exact same* tissue FOV, identical-assay small-multiple strips sharing one scale/colorbar, or inseparable widgets (`KM + risk table`, `OncoPrint`).

---

## 5. Anti-Sparse Plate Calibration, Multi-Figure Schematics & Zero-LLM Integrity (`sci-plot` Synced)

High-impact CNS figures balance density with visual clarity:
1. **≥1 Visual or High-Density Anchor per Main Figure (Target `52–72%` White; Flag `>76%`)**: Never build a Main Figure solely from `8–10` bare univariate scatterplots, 4-bar charts, and bare two-line KM curves. Anchor every Main Fig with ≥1 **real visual Hero** (`MRI/CT`, `H&E`, `mIF/CODEX/IHC`, `spatial ROI`, `gross tumor/WB`) OR a **high-density composite** (`OncoPrint`, `clustered heatmap`, `grouped dotplot`, `L–R chord`, `KM + 95% CI + Risk Table + HR`). Verify `0` dropped/buried real visuals on disk.
2. **Honest Chart Density & Zero-LLM Image Generation**: Always plan primary survival as `km_risk_table` (`95% CI + Number at risk + HR + P`). Consolidate `≥3` tiny Main scatter/bar panels into a correlation matrix, lollipop, or forest plot; keep Supp/ED small-`n` (`<300`) scatters clean and unadorned (**never decorative 2D KDE contour padding**). **Strictly ban direct LLM/diffusion image generation** (`image-generator`, Imagen, DALL·E, Midjourney) for ALL plots, plates, real images, and schematics — use programmatic vector/hybrid code or BioRender/Illustrator vector art (see `sci-plot` Rule 0).
3. **Relaxed Supp/ED Plates & Synchronized Clean Text**: Supp/ED plates stay spacious (`≤86–88%` white, `≥50%` height fine); consolidate only when `≥2` ultra-short (`≤4`-panel, `<50%` height) plates fragment the exact same theme. Purge notebook/AI jargon (`audit, crosswalk, OOF, Quarantined, phase cliff, habitat`) from all panel titles/axes/legends; cross-check [15-journal-format-and-standards-matrix.md](./15-journal-format-and-standards-matrix.md).
4. **BioRender-First Multi-Figure Schematics — Cite First, Reserve `1:1 mm` Placeholder (`52–59%` of CNS papers include `≥2` schematics/paper; mean `1.8–2.3`)**:
   - Plan schematics wherever complex workflows clarify the story: `Fig. 1a` study cohort (`165–177 × 70–85 mm`, `58–62%`), spatial/CN workflow (`76–112 × 36–42 mm`, `21–37%`), *in vitro* cell-assay timeline (`62–72 × 28–34 mm`, `20–36%`), *in vivo* mouse dosing timeline (`76–90 × 28–44 mm`, `26–45%`), computational pipeline (`174–177 × 64–74 mm`), and final `Working Model` (`24–44%`, 100% numeric match to data panels).
   - **Mandatory 2-Step Handoff**: (1) **Manuscript first** — lock each schematic's panel letter (`Fig. 1a`, `Fig. 2h`, `Fig. 5a,d`, `Fig. 7a`), cite it inline in Results prose, and write its display-only Figure Caption entry immediately; (2) **Main Figure design** — NEVER fake biological diagrams with crude matplotlib/ggplot2 box-and-arrow flowcharts or LLM images; either auto-crop the author's supplied BioRender `.pdf`/`.ai` (`assemble_cns_plate()`) OR reserve a clean `1:1 mm` dashed placeholder box (`add_schematic_placeholder()` / `plot_schematic_placeholder_r()`) displaying exact target `W × H mm` + drawing brief for seamless drop-in in Illustrator. **Zero Phantom Scale Bars**: every legend-cited `scale bar` MUST be physically drawn on the image.
