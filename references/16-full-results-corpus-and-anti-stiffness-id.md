# Biological Storytelling Engine, Results Positive Expression Atlas & Anti-Stiffness Playbook (`n = 1,441` Published 2025–2026 CNS Papers)

> Three engines turning data catalogs into gripping *Nature / Cell / Science / Cancer Cell* narratives:
> 0. **Part 0 — Biological Storytelling Engine (EXECUTE BEFORE M1–M14)**: Locks a **Zero-Assay 7-Sentence Spine**, **Wet-Lab Perturbation Firewall**, **Pre-Writing Concept Glossary**, **5 Inquiry Beats + 85/10/5 Quota**, and **10 Hidden Data-Report Tells**.
> 1. **Part 1 — 14-Module Results Expression Atlas (`M1–M14`, ~95% coverage)**: Phrasing dictionary used *inside* Part 0's biological inquiry beats, NEVER as a chronological assay catalog.
> 2. **Part 2 — Anti-Stiffness Playbook (Intro & Discussion) + Four-Corner Lock (`n = 162` HTML-CNS)**.

---

## Part 0 — The Biological Storytelling Engine

Empirically comparing **249 Tier-1 *Nature / Cell / Science / Cancer Cell* Results** against data-catalog drafts defines 5 narrative-DNA benchmarks:
- **Tour-Guide Openers** (`Across N cohorts... / Scanning... / Fitting... / Using Tool... / We next evaluated...`): Tier-1 med **`1.5%`** (cap `≤10–12%`).
- **QC / Grid-Sweep / Benchmark Scaffolding**: Tier-1 med **`0.0%`** (cap `≤5–6%`).
- **Bio-to-Stat Verb Ratio** (bio action verbs ÷ analytical verbs `correlated/mapped/fitted/scored`): Tier-1 med **`0.77`** (target `≥0.45`).
- **Biological Sense-Making (`suggesting/indicating/we hypothesized...`)**: Tier-1 med **`1.28 / 1kw`** (target `≥0.5–1.3 / 1kw`).
- **Headline-Numbers-Only Decimals**: Tier-1 med **`2.0 / 1kw`** (`P90 = 11.2`; *Nat Commun* med `4.4 / 1kw`) — **only decisive numbers appear in prose; secondary numbers become crisp natural language.**

### 0.1 Step 1: Zero-Assay 7-Sentence Story Spine + Wet-Lab Perturbation Firewall
Before drafting prose or locking panel order, write **`≤7` plain-English biological sentences** obeying TWO laws:
1. **Delete-All-Methods Test**: Strip every assay, algorithm, dataset, and stat (`scRNA-seq`, `Visium HD`, `VALIS`, `edgeR`, `TCGA`, `AUC`, `8-µm`). The 7 sentences MUST read as a standalone biological detective story (`Paradox → Falsified Naive Explanation → Spatial/Cellular Discovery → Upstream Candidate Cue → Causal Perturbation Rescue → Clinical Dichotomy → Diagnostic Translation`).
2. **Wet-Lab Perturbation Firewall**: Tag every claim before drafting Title/Abstract/Results:
   - **`[WET-LAB PERTURBED]`** *(direct KO/KD, inhibitor, rescue, or biochemical assay)* → Causal verbs allowed (`drives, suppresses, reverses, synergizes, regresses`).
   - **`[OMICS / SPATIAL OBSERVED]`** *(transcriptomics, spatial proximity, cohort association WITHOUT direct perturbation)* → **FORBIDDEN** from claiming established biochemical causality (`cleaves, releases bioavailable, activates, sustains, licenses`) in Title/Abstract/Results! Report co-expression/proximity faithfully in Results; frame any biochemical hypothesis strictly hedged in Discussion (`raises the testable hypothesis that...; warrants direct biochemical testing`).

### 0.2 Step 2: Pre-Writing Concept & Spatial-Zone Glossary (+ `sci-plot` Schematic Trigger)
Define biological concepts **ONCE** before drafting — never drag raw formulas, normalization units, bin jargon, or repetitive `µm` cutoffs into prose:

| Raw Data Leak (❌ NEVER Repeat) | Clean Biological Concept (✅ Define Once, Use Naturally) | `sci-plot` Trigger |
| :--- | :--- | :--- |
| `Module A − Module B` (12×) | Define once (*"a composite mesenchymal–differentiated plasticity score"*) → **`plasticity score`** / **`mesenchymal plasticity`** | Fig. 1 axis diagram |
| `within ≤50 µm vs 100–250 µm` (40+ `µm`!) | Define once (*"proximal (within 50 µm) vs distal (>100 µm) tumour regions"*) → **`perivascular` / `proximal`** vs **`distal`** | **`spatial_workflow_schematic`** (`60–85 × 30–38 mm`) |
| `lower GENE CPM` / `bin UMI depth` | ALWAYS **`*GENE* expression`** or **`*GENE* transcripts`** (`CPM/TPM/UMI` stay in Methods & y-axes) | — |
| `epithelial bins` / `stromal bins` (10×) | Define spatial spots ONCE → **`tumour epithelium`**, **`malignant cells`**, **`perivascular stroma`** | — |
| `CD31+ vessels` / `α-SMA+ stroma` (15×) | Define un-subdivided lineage markers **ONCE (`≤2×`)** → **`tumour vessels`**, **`perivascular stroma`**, **`tumour cells`** *(keep `Marker+` ONLY when distinguishing ≥2 subtypes in one lineage)* | — |
| `28.4 µm for A, 31.2 for B, 34.8 for C...` | Compress into range + contrast: **`concentrated near tumour vessels (median 28–42 µm vs 82 µm for background stroma; Fig. 4g)`** | Exact rows on Fig. 4g |

### 0.3 Step 3: 5 Inquiry Beats, Mandatory Micro-Discussion & 85/10/5 Quota (ZERO Direct `?` Questions!)
1. **Embedded Inquiry + Literature-Grounded Premise (ZERO Direct `?` Questions)**: Carry forward the prior section's open gap using declarative inquiry (`To determine whether...`, `We next asked whether...`) OR a **1-clause literature premise** (`Given that X regulates Y [Ref], we next tested whether...`). **NEVER write direct `?` sentences (`"Do all blood vessels...?"`) in Results** — **`0.0%`** of *Nature*/*Nat Cancer* (`98.5%` of 1,464 CNS papers) use direct `?` in Results! Never cold-start with `Across N cohorts...` or `We next benchmarked...`.
2. **TOP IRON RULE — Biology Happens Inside the Tumour/TME, NEVER "On Images" or "In Data" (`0.00%` in 200 CNS Results!)**:
   - Biological phenomena occur **in tumours, within the TME, inside malignant nests, along vessels, or in patients** — NEVER `"on pretreatment multiplex images"`, `"in post-treatment scRNA-seq profiles"`, `"in dissociated data"`, `"on tissue sections"`, or `"in our dataset"`. Mention the assay ONLY as *how* we measured (`Spatial profiling showed...`, `as resolved by mIHC`), NEVER as the physical place where cells live!
   - Put **biological entities** (`malignant cells`, `responding tumours`, `exhausted CD8+ T cells`, `tumour vessels`, `receptor blockade`) in grammatical subject slots — NEVER `"CR biopsies"`, `"samples"`, `"sections"`, `"C-index"`, or `"Shapley attribution"`!
   - *Before → After*: ❌ `"On pretreatment multiplex images, exhausted CD8+ T cells were excluded from target+ nests."` → ✅ `"Within the pretreatment tumour microenvironment, exhausted CD8+ T cells were excluded from target+ nests and instead resided adjacent to stroma, as resolved by multiplex spatial profiling (Fig. 2b)."`
3. **Falsification, Null-as-Specificity & Logical Scope Discipline**: Explicitly rule out naive explanations (`drug-efflux unchanged`, `monotherapy inactive`) and convert null/neutral findings (unchanged bulk abundance, neutral untreated-surgery survival) calmly into positive **biological specificity** (never defensively). Keep each subsection's closing mini-summary strictly inside what THAT subsection proved — never prematurely dismiss untested immune/microenvironmental mechanisms or collapse a combination regimen into a single agent!
4. **Mandatory Results Micro-Discussion + Subsection Mini-Summary (`小总结`) + Tail-to-Head Domino Bridge**: Never write dry, disconnected plot blocks!
   - *Mid-subsection (`0.5–1` sent every `1–2` paras)*: Translate observations into biological meaning (`suggesting that...`), anchor concordance with prior work (`Consistent with previous reports [Ref],...`), or defuse a discrepancy on the spot (`In contrast to an earlier study [Ref]...`).
   - *End of each subsection (`≥ 50–85%` of `H1..Hk`)*: Close with a **1-sentence Subsection Mini-Summary** using varied stems (`Together, these findings...`, `Collectively, these observations...`, `Overall, this spatial organization...`, `These data nominate...`) that summarizes the biological takeaway AND hands off an open tension to the next section (avoid stamping `Thus,` on every *internal* paragraph, but NEVER strip subsection-end summaries!).
   - *Opening of `H2 → Hk` (`≥ 60–80%`)*: Catch the upstream subsection's baton in 1 crisp clause (`M14`: `Having established...`, `Given that...`, `Although X..., whether Y remained unclear...`, `To directly test whether...`).
5. **Question-Grouped Multi-Cohort Synthesis & 85/10/5 Quota**: **85%** biological discovery & reasoning · **≤10%** brief method framing · **≤5%** QC/stability checks (condense any stability grid/retention gate to `≤1` sentence + `(Supplementary Fig. X)`). Group 5–10 external cohorts under 2–3 biological questions (*Generality? → Treatment inversion? → Therapy adaptation?*), NEVER a dataset-by-dataset roll-call.

### 0.3b The 10 Hidden "Data-Analysis Report" Tells (`0.00%–0.96%` in 1,464 CNS Papers)
| Hidden Tell (❌ NEVER in Story Prose) | CNS Rate | Authentic *Nature* Biological Rewrite (✅) | Belongs In |
| :--- | :---: | :--- | :--- |
| **1. Engineering/platform badges** (`zero-conflict mIHC`, `strict endothelial vessels`, `native 8-µm`, `single-backbone/pure ModelX`, `locked/unseen validation`, `zero-retraining`, `zero-stroma`, `antibody-stable`) | `0.41%` *(Cap `0.00%`)* | `multiplex imaging`, `tumour vessels`, `high-resolution spatial transcriptomics`, `the pathology foundation model`, `independent validation cohort`, `cancer cell-line databases` | Methods |
| **2. R/Python package roll-calls in Results** (`decontX, CopyKAT, UCell, ESTIMATE, RCTD, VALIS, InstanSeg, edgeR` ≥3 pkgs) | `0.20%` | State the biology (*"copy-number inference"*, *"spatial deconvolution"*, *"differential expression"*) — not `library()` imports! | Methods |
| **3. Curve-fitting & stats-mechanics jargon** (`three-parameter logistic`, `Day 21 log-ANCOVA`, `per-mouse linear growth slopes`, `exact Euclidean distances`, `Delaunay coupling`, `without batch confounding`, `macrodissection alignment`) | `0.20%` | *"EMT nearly doubled the drug IC₅₀"*; *"combination therapy regressed tumours by 41% synergistically"*; *"measured distance to the nearest vessel"* | Methods & Captions |
| **4. DL architecture & tissue-mask engineering** (`patch-token U-Net`, `skip stems`, `isotropic-texture tissue mask`, `scanner seams`, `without sharing weights`, `FOV AUCs`, `diagonal specificity`, `RGB/HSV colour control`) | `0.00%` | *"A pathology foundation model trained on routine H&E slides accurately predicted vascular, stromal and tumour niches (Fig. 7)"* | Methods & Supp Fig |
| **5. Unrounded 6–8 digit counts & console `nrow` genes** (`350,412 nuclei` in Abstract; `across 18,450 genes`, `spanning 15,210 expressed genes`) | `0.96%` | `"over 350,000 nuclei"` (or `"single-nucleus profiling"`); `"unbiased differential expression"` / `"whole-transcriptome RNA-seq"` | Methods / Supp Table |
| **6. `X of Y` vote-counting spam** (`in 8 of 10`, `in 10 of 12`, `in 32 of 36` ≥4×) | `0.34%` | *"Across nearly all tumours, residual lesions shifted toward mesenchymal plasticity (Fig. 6g)"* — show `32/36` on the panel! | Figure Panel |
| **7. Hardware specs, mouse headcounts, dosing routes & ROI boxes** (`3T MRI`, `across 20 mice`, `daily oral`, `650 × 500 µm region`, `Panel 2`) | `0.00–0.89%` | `"serial MRI"`, `"pharmacological inhibition in vivo"`, `"in representative non-responding tumours"`, `"multiplex fluorescence microscopy"` | Figures & Methods |
| **8. Sub-count inventory walls** (`spanning 48 baseline, 30 post-treatment and 75 external slides`) | Rare | One crisp scale phrase (`"across our institutional and external cohorts (Fig. 1a)"`) | Fig. 1a & Supp Table 1 |
| **9. Discussion Limitations citing minor assay glitches** (`two-batch murine RNA-seq`, `sparse 8-µm capture`, `multi-scanner`) | `0.00%` | Focus Limitations on **biological, mechanistic & clinical scope** (retrospective cohort, direct enzyme perturbation, prospective trials) | Methods |
| **10. Raw patient/slide IDs in Captions & Results** (`(pt01, top)`, `(pt08-pre)`, `NCT00000000` in prose) | `0.00%` | `"a responder (top) and a non-responder (bottom)"`; `"a prospective neoadjuvant trial"` | Source Data / Supp Table 1 |

### 0.3c Senior-PI Prose Craft & Clean Syntax Checklist (Distilled From Real CNS Polishing)
1. **Separate Assays into Crisp `18–24w` Sentences**: Give distinct assays (`scRNA-seq`, spatial profiling, mIHC) their own clean, unadorned sentences rather than tangling 3 modalities into one 50-word run-on.
2. **Zero Mid-Sentence Colons (`:`) in Results** *(CNS med `0/paper`)*: Never write `review: patients with...`; split into two crisp sentences.
3. **Unpack Stacked 4–5 Pre-Modifier Nouns**: Replace clunky noun piles (`35 paired pre- and post-treatment whole-slide mIHC sections`) with natural biological clauses (`by mIHC in 35 patients with paired pre- and post-treatment tumours`).
4. **Protein `+`/`-` vs Italic Gene `-expressing` / `-low` Notation**: Use consistent baseline `+`/`-` for upright protein/lineage markers matching figure labels (`CD8+ T cells`, `α-SMA+ stroma`, `CD31+ vessels`); **NEVER glue `+` directly onto an italic gene** (`*GENE*+` ❌ → write `*GENE*-expressing CD8+ T cells`, `*GENE1*- and *GENE2*-expressing macrophages`, `*GENE*-low`).
5. **Living Tissue Anatomy & Restrained Senior-PI Hedging**: Describe spatial patterns via real tissue geography (`vessel-bordering`, `immediately adjacent to vessels`, `distal tumour nests`, `intermingled vs segregated territories`); keep QC covariates (`matched for sequencing depth`), wet-lab durations (`for 72 h`), and repeated platform brand names strictly in Methods/Captions. Prefer calm verbs (`indicate`, `suggest`, `appear to`, `are consistent with`, `warrant prospective validation`) over AI-hype clichés (`robustly` overuse, `tracks` overuse, `exposes a layer invisible to...`, `reconciling molecular depth with clinical scalability`).
6. **Single-Topic Discussion Paragraphs (`110–155w`)**: Focus each Discussion paragraph on ONE biological theme with candid historical context (e.g., prior unselected clinical trials).

### 0.4 Live Before → After Transformation (Data Catalog → Authentic *Nature* Story)
- **❌ Before**: *"Testing paracrine proximity directly at 8 µm demonstrated that epithelial bins within ≤50 µm of EnzymeA+ stroma exhibited higher Module A and lower TargetX CPM than distal 100–250 µm bins in 9 of 10 patients (Fig. 4h). Across all 12 spatial biopsies, marker-positive stromal bins assembled a perivascular niche with median vessel distances of 28.4 µm for EnzymeA+, 30.1 µm for FactorB+, 34.8 µm for MatrixC+, 36.2 µm for MatrixD+, 39.5 µm for ProteaseE+ and 42.0 µm for LigandF+ stroma vs 82.4 µm for background stroma (Fig. 4g). Together, these data define a perivascular protease niche that cleaves extracellular binding proteins to release bioavailable LigandF, sustaining malignant ReceptorY signalling."*
- **✅ After**: *"To examine whether this perivascular stroma spatially coincides with malignant plasticity in intact tissue, we compared tumour regions adjacent to enzyme-enriched stroma with distal regions inside the same biopsy. Across nearly all profiled tumours, proximal tumour epithelium displayed higher mesenchymal plasticity and reduced TargetX expression (Fig. 4h). Consistent with a localized paracrine zone, stromal cells expressing LigandF, EnzymeA and ProteaseE clustered tightly around tumour vessels compared with background stroma (median 28–42 µm versus 82 µm; Fig. 4g). Together, these spatial patterns map a ligand- and metalloproteinase-enriched perivascular niche directly onto sites of local TargetX loss, nominating malignant ReceptorY signalling for direct functional testing."*

---

## Part 1 — 14-Module Full-Paper Results Positive Expression Atlas (`M1–M14`)

Match each paragraph's analytical job to `M1–M14`, use **Starter + Core Readout + Bridge** inside Part 0's biological beats, and keep secondary stats on Figures & Source Data ([`14-...md`](./14-anti-ai-prose-stat-restraint-and-rule-harmony.md)).

- **M1 — Clinical Cohort, Baseline Balance & Imaging Readout**:
  - *A*: `We assembled a discovery cohort of [N] patients with [disease] treated with [regimen], alongside an independent validation cohort of [M] patients (Fig. 1a; Supplementary Table 1).`
  - *B*: `Baseline clinical characteristics, including age, sex, tumour stage and grade, were balanced between responders and non-responders (Supplementary Fig. 1b).`
  - *C*: `Serial imaging documented complete radiological regression in responders, whereas non-responders retained progressive tumour masses despite comparable baseline burden (Fig. 1b).`
  - *CNS*: `"Pathological response rates were assessed according to microscopic examination of H&E slides of the resected tumor (Figures 1A and S1A–S1C)."` (*Cell*, 2025)
- **M2 — Single-Cell / Single-Nucleus Atlas, QC & Annotation**:
  - *A*: `Single-nucleus RNA sequencing of [N] tumour biopsies yielded [K] high-quality nuclei after quality filtering (Fig. 1d).`
  - *B*: `Unsupervised clustering resolved [M] major cellular lineages and [S] subpopulations spanning malignant, stromal, endothelial and immune compartments (Fig. 1d; Supplementary Fig. 2a).`
  - *C*: `Copy-number inference separated [K] malignant cells from diploid epithelial cells across all profiled lesions (Supplementary Fig. 1d).`
  - *CNS*: `"A total of 137,133 CD8+ TIL were identified, which were further divided into 12 transcriptionally defined subclusters (Figure 4A)."` (*Cancer Cell*, 2025)
- **M3 — Differential Expression, Gene Programmes & GSEA**:
  - *A*: `Patient-level pseudobulk differential expression comparing non-responders with responders identified [N] upregulated and [M] downregulated genes, with [Gene A] among the top induced transcripts (Fig. 4a).`
  - *B*: `Consensus matrix factorization across individual tumours recovered [K] recurrent transcriptional programmes organized into [M] shared malignant states (Fig. 1e).`
  - *C*: `Gene set enrichment analysis revealed strong enrichment of [Pathway A] and [Pathway B] in [Group 1], accompanied by suppression of [Pathway C] (Fig. 1f).`
  - *CNS*: `"BACH1 expression was downregulated in non-responder tumors and radioresistant cells compared to responders and parental cells (Fig. 5A–C)."` (*Cancer Cell*, 2025)
- **M4 — Spatial Microanatomy, Distance Gradients & Neighbourhoods**:
  - *A*: `Across [N] spatially profiled tumours, malignant [Program A] peaked adjacent to blood vessels and declined with distance, whereas [Target] expression increased distally (Fig. 2b,c).`
  - *B*: `Cellular neighbourhood analysis partitioned single cells into [K] reproducible multicellular territories separating tumour, vascular, stromal, lymphoid and myeloid niches (Fig. 2i,j).`
  - *C*: `Adjacent to tumour vessels, [Cell A] were markedly depleted, whereas [Cell B] and [Cell C] accumulated along the vascular interface (Fig. 2h).`
  - *CNS*: `"Within this cohort, Xenium data showed lower representation of intratumoral antigen-presenting cell subsets and exhausted CD8+ T cells in IS tumors (Figure S14A)."` (*Cell*, 2025)
- **M5 — Cell–Cell Communication & Paracrine Niches**:
  - *A*: `Comparing ligand expression across lineages confirmed that [Fibroblasts] and [Macrophages], rather than [Endothelial cells], served as the primary source of [Ligand] (Fig. 4d).`
  - *B*: `Cell–cell communication analysis predicted selective [Ligand–Receptor] signalling between [Sender] and malignant cells within [Niche X], confirmed in intact tissue sections (Fig. 4e,f).`
  - *C*: `Tumour epithelium proximal to [Marker]+ stroma displayed higher [Program A] and lower [Target] expression than distal regions within the same biopsy (Fig. 4h).`
  - *CNS*: `"sEV treatment did not alter the frequency of b2+ IMs in the lungs (Figures S6F and S6G), suggesting that paracrine tumor-derived factors drive..."` (*Cell*, 2025)
- **M6 — Trajectory, Lineage Plasticity & Longitudinal Dynamics**:
  - *A*: `Malignant cells spanned a transcriptional continuum from [differentiated State A] to [mesenchymal State B], inversely coupled to [Target] expression at the patient level (Fig. 1g).`
  - *B*: `Trajectory reconstruction and RNA velocity indicated that [State B] emerged progressively from [Progenitor A] along the differentiation axis (Fig. 3a).`
  - *C*: `In paired pre- and post-treatment biopsies, the [high-plasticity state] persisted or expanded in residual non-responding lesions (Fig. 1h; Supplementary Fig. 5g).`
  - *CNS*: `"These trajectories were supported by marker genes expressed along their pseudotime and confirmed using RNA velocity, an independent method (Figure 3B)."` (*Cancer Cell*, 2025)
- **M7 — Genomics, CNV, Epigenetics & Molecular Subtypes**:
  - *A*: `Alignment against consensus molecular subtypes mapped [State A] onto [Subtype 1] and [State B] onto [Subtype 2], even after removing shared signature genes (Fig. 1j).`
  - *B*: `Increased chromatin accessibility at [enhancer/locus] paralleled transcriptional induction of [Gene/Program] across malignant states (Fig. 3e).`
  - *C*: `Recurrent driver mutations and chromosomal alterations were similarly distributed between groups, excluding a purely genetic basis for [phenotype] (Supplementary Fig. 2c).`
  - *CNS*: `"As expected, increased chromatin accessibility of the ERVs was generally associated with increased ERV expression (Figure 5E)."` (*Cell*, 2025)
- **M8 — *In Vitro* Perturbation, `IC50`, Co-Culture & Organoids**:
  - *A*: `Induction of [EMT/pathway] in [Line A] and [Line B] suppressed [Target] expression while upregulating mesenchymal markers (Fig. 5a,b).`
  - *B*: `Viability assays demonstrated that [perturbation] increased the IC₅₀ of [Drug] across independent cell lines (Fig. 5c).`
  - *C*: `Across cancer cell lines lacking stroma, high [State A] correlated with genetic dependency on [Gene] knockout and greater sensitivity to [Inhibitor] (Fig. 4c).`
  - *CNS*: `"Notably, it also improved killing in Karpas-422, a cell line resistant to single-agent CART19 (Figure 1C)."` (*Cancer Cell*, 2025)
- **M9 — *In Vivo* Efficacy, Rescue, Synergy & Endpoint RNA-seq**:
  - *A*: `Whereas [Drug] monotherapy modestly slowed tumour growth and [Gene] knockdown alone had minimal effect, combining both induced net tumour regression (Fig. 5f,g).`
  - *B*: `Pharmacological blockade of [Target] with [Inhibitor] synergized with [Drug] to regress orthotopic tumours (interaction P = [val]; Fig. 5h,i).`
  - *C*: `Endpoint tumour RNA sequencing showed that combination therapy suppressed adaptive [Pathway A] while activating interferon and cytotoxic T-cell programmes (Fig. 5j).`
  - *CNS*: `"Tumor growth was significantly reduced in avapritinib-treated mice bearing PPK tumors (Figures 3B and 3D)."` (*Cancer Cell*, 2025)
- **M10 — Clinical Stratification, Survival & Multivariable Cox/ROC**:
  - *A*: `High [Signature] score was strongly associated with prolonged disease-free survival (C-index = [val], P = [val]; Fig. 3h).`
  - *B*: `In multivariable Cox regression adjusting for clinical [Marker], stage, age and sex, [Model] remained independently prognostic (HR = [val], 95% CI [low–high], P = [val]; Fig. 3i).`
  - *C*: `Combining [Feature A] and [Feature B] outperformed single-marker scoring in discovery and independent validation cohorts (validation AUC = [val]; Fig. 3g).`
  - *CNS*: `"Univariate Cox regression analysis revealed that s3-CAFs significantly correlated with poor overall survival across combined cohorts (Figure 6A)."` (*Cancer Cell*, 2025)
- **M11 — Multi-Cohort Clinical-Trial Validation & Pan-Cancer Generality** *(No `GSE` catalog fatigue)*:
  - *A*: `We next asked whether this axis generalises across independent cohorts. Across multiple [cancer] cohorts totalling [N] patients, the inverse [Plasticity]–[Target] relationship replicated after adjusting for tumour purity (Fig. 6a).`
  - *B*: `Whereas high [Signature] was unassociated with survival in untreated surgical patients (Fig. 6c), it predicted longer survival under neoadjuvant chemotherapy (interaction P = [val]; Fig. 6d,e) and inferior outcomes under checkpoint blockade (Fig. 6b).`
  - *C*: `Across TCGA epithelial cancers, inverse [Target] coupling was selective for stratified epithelial lineages, whereas [Axis B] co-regulation was conserved broadly (Supplementary Fig. 6a).`
  - *CNS*: `"This association was validated in multiple independent cohorts across a range of cancers (Figure S3B–D)."` (*Cancer Cell*, 2025)
- **M12 — Computational Pathology & Multimodal Translation**:
  - *A*: `A pathology foundation model applied to routine H&E slides accurately predicted vascular, stromal and lymphoid compartments across discovery and validation cohorts (Fig. 7b,c).`
  - *B*: `By contrast, routine H&E morphology alone did not reliably distinguish intratumoural [Marker]+ from [Marker]− tumour cells, approaching chance accuracy (Fig. 7c).`
  - *C*: `Applied to independent diagnostic slides, inferred stromal and vascular scores correlated with matched bulk RNA expression and stratified progression-free survival (Fig. 7g,h).`
  - *CNS*: `"Classifiers developed using gene expression feature inputs significantly outperformed models derived using the next best single data types in 10 out of 12 cohorts (Figure 3A)."` (*Cancer Cell*, 2025)
- **M13 — Orthogonal Protein Validation, Confounder Exclusion (`P4`) & Null Controls**:
  - *A*: `Multiplex immunofluorescence confirmed these transcriptional differences at the protein level, contrasting [Marker A]+ nests in responders against [Marker B]+ nests in non-responders (Supplementary Fig. 2b).`
  - *B*: `Within-patient multivariable regression confirmed that [Sender]+ stroma, unlike [Control]+ stroma, remained independently associated with malignant [State] (Fig. 4i).`
  - *C* *(Crisp `11–17w`)*: `The remaining malignant transcriptional programmes did not differ systematically between responders and non-responders (Supplementary Fig. 2d).`
  - *CNS*: `"Further, incorporating tazemetostat during CART19 manufacturing did not affect CART19 viability, expansion, or killing capacity (Figures S1E–S1G)."` (*Cancer Cell*, 2025)
- **M14 — Biological Logic Bridges** *(Never mechanical `We next` chains or cold method drops)*:
  - *Anomaly*: `Global transcriptional profiles alone, however, could not explain why tumours with comparable clinical [Marker] staining diverged in response.`
  - *Mechanistic Cause*: `Because circulating therapeutics must extravasate across tumour vessels before engaging malignant cells, we examined how [Target] distributes along the vascular interface.`
  - *Scale-to-Function*: `To identify actionable upstream receptors sustaining this [State A], [Target]-low population without candidate bias, we performed patient-level differential expression analysis.`
  - *Causal Perturbation*: `To directly test whether [Program A] causes drug resistance in human cancer cells, we induced [perturbation] across independent cell lines.`
  - *Generalization*: `We next asked whether this [Pathway] axis generalises across independent clinical cohorts and distinguishes treatment-specific resistance from generic prognosis.`
  - *Clinical Deployment*: `Although multiplex imaging resolved spatial predictors of response, routine pathology relies on H&E slides; we therefore evaluated which tissue compartments can be inferred directly from routine histology.`

---

## Part 2 — Defeating Stiffness in Introduction & Discussion + Four-Corner Lock

### 2.1 Three Introduction Stiffness Traps → Organic Human Fixes
1. **"Bolted-On" Final Sentence in P3** (`"Addressing these questions also requires evaluating pathology models..."`) → Keep P3 on **one coherent biological gap**; give a major computational/translational pillar its own crisp 2-sentence bridge paragraph before `Here, we...`.
2. **Final Intro Para "Mini-Abstract Clone" Over-Spoiling** (packing `30–50 µm`, internal codes, model counts, `%` into Intro) → **Tease conceptual advance only** (`"Here, we integrate single-nucleus, spatial and functional profiling to show that localized niche signalling decouples delivery from target availability..."`); save exact numbers/models for Results.
3. **Alphabet-Soup Front Matter** (`>8` acronyms/100w + Results-only codes) → Keep **Title `0–1`**, **Abstract `≤5–7/100w` (ZERO internal codes)**, **Intro `≤6–7/100w` (define ONLY acronyms reused `≥3×`)**.

### 2.2 Three Discussion Stiffness Traps → Organic Human Fixes (`n = 1,401` CNS)
1. **Multi-Paragraph `First, ... Second, ... Third, ...` PPT Lists** (`0.0%` of *Nat Commun*, `0.1%` of all CNS repeat across 3 paras!) → **Max ONE `First/Second` para in the ENTIRE Discussion**; devote each paragraph to ONE biological/translational question with fluid transitions (`Whereas earlier studies...`, `Beyond this mechanism...`, `From a clinical perspective...`, `At the same time...`).
2. **"Victory-Lap Recap" With Zero Genuine Scientific Thinking** (`<5/1kw` nuance vs CNS `6.7–8.8/1kw`: *Nature* `8.8`, *Cancer Cell* `8.6`) → Deploy the **5 Human Scholarly Moves**: (A) upstream `"why/how"` hypotheses, (B) resolving field contradictions, (C) lineage/regimen boundary conditions, (D) concrete next-step experiments/trials, (E) conversational woven caveats.
3. **Formulaic `"Thus, X..."` / `"Therefore, Y..."` Slogan at Every Para End** (`26%` in AI drafts vs `2.9%` in *Nat Commun*) → End paragraphs on concrete biological implications, literature comparisons, or open mechanistic questions; reserve `"Taken together"` for the single closing horizon paragraph.

- **Before (Stiff PPT Outline)**: *"Consistent with spatial studies, our findings extend three areas. First, whereas bulk taxonomies framed subtypes as discrete, our data reveal opposing State A and State B along a 50-µm gradient. Second, whereas unadjusted data blamed endothelial ligand, ambient correction reveals stromal cleavage. Third, our model benchmark defines an optical boundary. Thus, multimodal profiling is superior."*
- **After (Fluid Human CNS Essay)**: *"Our findings reshape how intratumoural lineage plasticity is interpreted in solid tumours. Whereas canonical bulk taxonomies classified differentiated and mesenchymal programmes as mutually exclusive tumour-wide subtypes, high-resolution spatial profiling reveals that both states coexist within individual lesions along a steep microanatomical gradient. Why adjacent fibroblasts and macrophages selectively assemble a protease-rich paracrine niche along the tissue interface remains an open mechanistic question; one plausible explanation is that endothelial-derived cues or local metabolic gradients license enzyme induction locally. Similarly, how receptor activation directly represses target transcription warrants further dissection, although prior work raises the possibility that EMT transcription factors downstream of kinase signalling mediate this lineage switch."*

### 2.3 Four-Corner Structural Tightness (`n = 162` Lossless HTML-CNS Benchmark)
1. **`Title ↔ Abstract` Signature-Term Lock (HTML-CNS med `75%`, IQR `64–87%`)**: Preserve the Title's exact anchor nouns/mechanisms verbatim in the Abstract (`≥60–75%` recall) while keeping verbatim 4-gram copying across `Abstract ↔ Intro final para ↔ Discussion P1` ultra-low (`1–2%`). Seed every major Results pillar cleanly in Intro and reflect it in Abstract's closing sentence.
2. **Anti-Gerund-Opener Overcorrection in Results (`≤15%`; HTML-CNS med `0.0%`, IQR `0.0–4.6%`)**: Do NOT replace `We next` with 25–30% impersonal gerund subjects (`Scoring...`, `Integrating...`, `Combining...`). Real CNS papers keep active **`We`** in **`60.8%` (IQR `50–71%`)** of Results paragraph openers (`To [verb], we...` `12–25%`, direct `We [verb]...` `10–20%`, `We next/then` `5–15%`).
3. **Mandatory 1-Clause Cross-Section Bridges (`H2 → Hk`)**: Never cold-drop a pipeline name or cohort count at a new Results subsection; always connect the prior section's open gap to the next assay in 1 crisp clause (`M14`).
