# Methods & STAR★METHODS — Reproducible Conciseness, CNS Schemas & 23-Module Corpus (~95%+ Coverage)

> Distilled from **307** CNS Methods / STAR★METHODS (`135` Nature, `106` Cell, `56` Science). Enforces **Reproducible Conciseness** (explicit non-defaults, 1–2 sentence routine compression, offloaded inventories — NEVER 5,500-word bench cookbooks or defensive audit logs), `9.89:1` past-passive voice, IRB/IACUC/STR compliance, and permanent data/code disclosures.

---

## Part 0 — The Nature-Series Reproducible-Conciseness Law

Published *Nature* Portfolio Methods (`n = 135`; OA full-text audit `n = 20`) are crisp and lean — never verbose bench manuals or pre-rebuttal audit logs:

| Methods Metric | *Nature* Family Benchmark | Bloated LLM Draft (❌) | Enforced Target (`audit_manuscript.py`) |
| :--- | :---: | :---: | :--- |
| **Body Word Count** | *Nat Commun* **`3,272w`** (`IQR 2.7–4.3k`) · *Nat Cancer* `3,418w` · *Nat Genet* `3,253w` · *Nature* `3.6–5.4k` | `5,400–7,000w` | *Nat Commun / Nat Cancer / general*: **`2,500–4,200w`** (Warn `>4,800w`) · *Nature*: **`3,000–5,500w`** (Warn `>6,200w`) |
| **Sentence Length** | Med **`20.0w`** · Mean `22.1w` · `>45w` `4.9%` (`>60w` `1.1%`) | Mean `32w`, `>45w` `19%`, `250w` cohort walls | Med **`18–24w`** · Mean **`≤26–28w`** · `>45w` **`≤10–12%`** · ZERO `>75w` |
| **Inline `cat. no.` / 1kw** | Med **`0.00`** (`P90 = 1.03`) | `5+ / 1kw` (DMEM/FBS/PBS/trypsin/TRIzol!) | **`≤1.5–2.0 / 1kw`** — move routine media/buffers/antibodies/primers to **Supp Table / KRT** |
| **Compression Anchors** | Med **`3–6`** / paper (`manufacturer's instructions`, `as previously described`, `with default parameters`, `Briefly,`) | `0` (rewrites xylene/ethanol, RIPA/PVDF, Seurat scale-10k) | **`≥2–3`** / paper — cite standard protocols & state ONLY deviations/non-defaults |
| **Defensive Rhetoric & Results Leaks** | Med **`0.0`** (`P90 = 0.0`) | `strictly`, `quarantined`, `audited`, `zero-conflict`, `P = 0.42`, `AUROC = 0.85`, `` `backticks` `` | **ZERO** defensive rhetoric, **ZERO** Results outcomes, **ZERO** Markdown backticks |

### 3-Tier Reproducible-Conciseness Protocol (Every Subsection)
1. **Tier 1 — Keep Explicit (Reproducibility-Critical)**: IRB/IACUC protocol IDs, consent, sex/age, randomization, blinding, patient-level anti-pseudoreplication rules; study-specific clinical criteria, endpoints, cell-line STR/mycoplasma authentication, exact dosing/regimens, custom assays/models; exact **software versions**, **genome builds**, **non-default thresholds**, and permanent **Data/Code accessions**.
2. **Tier 2 — Compress Routine/Commercial Workflows to 1–2 Sentences**: Commercial kits & standard wet-lab protocols (`10x Flex/Visium HD`, `TRIzol`, `CCK-8`, `RT-qPCR`, `CellTiter-Glo`, `Opal TSA`, routine culture/H&E/Western blot) → cite kit/method + *"according to the manufacturer's instructions"* / *"as previously described"*, stating ONLY study-specific deviations. Standard bioinformatic pipelines (`Cell Ranger`, `Space Ranger`, `STAR`, `Seurat`/`Scanpy`, `Harmony`, `DESeq2`, `fgsea`) → state **tool + version + genome build + non-default filters + *"with default parameters"***. (*Real Nature Verbatim, 12w*: `"Individual samples were then merged, normalized, scaled and integrated using the Harmony package."`)
3. **Tier 3 — Offload Bulk Inventories to Supp Tables / GitHub**: Reagent/antibody/primer catalogs → `Supplementary Table X` or `KRT` (never inline `cat. no.` for routine DMEM/FBS/PBS/trypsin/TRIzol/SYBR Green). Per-patient/per-slide exclusion IDs (`pt01-pre`...) → summarize count + reason in 1–2 sentences + `(Supplementary Table 1)`. Multi-cohort external lists (5–20 cohorts) → 2–3 sentence framework + full table in `Supplementary Table X`. Code minutiae (loss weights, pixel residuals, intermediate QC counts, sweep grids) → GitHub/Zenodo & Supplementary Notes.

### Before → After Compression (*Nature* Standard — 100% Reproducible, 53% Fewer Words)
- **❌ Before (184w — Cookbook + Inline `cat. no.` + Raw IDs + Results Leaks)**:
  > *"LineA cells (VendorA, cat. no. A101) were cultured in McCoy's 5A (VendorB, cat. no. M202) and LineB in DMEM (Gibco, cat. no. 11995) with 10% FBS (VendorB, cat. no. F303) and 1% pen–strep (VendorC, cat. no. P404), passaged with 0.25% trypsin–EDTA (Gibco, cat. no. 25200). Total RNA was isolated using TRIzol (VendorD, cat. no. T505) and chloroform (VendorD, cat. no. C606), reverse-transcribed (VendorE, cat. no. R707), and amplified with 2× SYBR Green (VendorD, cat. no. S808). Counts were log-normalised (`NormalizeData`, scale factor 10,000), HVGs selected via VST excluding mito/ribo/Hb genes, scaled regressing S/G2M/mito fraction, followed by 50-PC PCA, `Harmony` (v1.2.4), graph clustering and UMAP. Five slides (pt01-pre..pt05-post) were excluded, retaining 12,400,000 clean cells under a strictly zero-conflict regime."*
- **✅ After (86w — Crisp Reproducible *Nature* Methods)**:
  > *"Human cancer cell lines were maintained in standard McCoy's 5A or DMEM medium supplemented with 10% FBS and 1% penicillin–streptomycin at 37 °C with 5% CO₂; reagent sources, catalogue numbers and primer sequences are listed in Supplementary Table 2. RNA extraction and SYBR Green RT–qPCR were performed according to the manufacturers' instructions (*n* = 3 biological replicates). Following ambient-RNA decontamination and QC filtering, single-nucleus counts were log-normalised, scaled (regressing cell-cycle and mitochondrial scores), integrated across patients using Harmony (v1.2.4; top 50 PCs), and clustered in Seurat (v5.3.1) with default parameters. Slides failing imaging QC were excluded prior to downstream analysis (Supplementary Table 1)."*

---

## Part 1 — CNS Methods Architectures

### 1. Nature Portfolio Online Methods (`med 3,634w`, `15` subheadings)
*Nature, Nat Med, Nat Genet, Nat Cancer, Nat Immunol, Nat Biotechnol, Nat Methods, Nat Commun.* British spelling for flagship *Nature* (`tumour, analyse, modelling, normalised, centre, s.d., s.e.m.`); consistent US or UK for *Nat Commun*; unnumbered subheadings.
```markdown
### Methods
#### Human participants and sample collection        # IRB, Helsinki, consent, criteria, sex/age
#### Animal models and in vivo treatments          # IACUC, strain, sex/age, SPF, randomization, endpoint
#### Cell lines and culture conditions             # Source, media, STR authentication, mycoplasma
#### Tissue dissociation and flow cytometry        # Digestion, strainer, staining, gating, FlowJo
#### Single-cell / spatial library preparation     # 10x Chromium/Visium/Xenium, platform, depth
#### Histology, IHC and multiplex IF               # FFPE, panel (Supp Table), whole-slide scanning
#### Functional wet-lab assays                     # CRISPR/shRNA, Western blot, RT-qPCR, viability
#### Sequencing alignment and quality control      # Cell/Space Ranger, STAR, ambient RNA, doublets
#### Integration, clustering and annotation        # Seurat/Scanpy, Harmony/scVI, Leiden, markers
#### Differential expression and pathway analysis  # Pseudobulk DESeq2/edgeR, GSEA/fgsea, UCell/AUCell
#### Trajectory, cell–cell interaction and CNV     # Monocle3/scVelo, CellChat/CellPhoneDB, InferCNV
#### Spatial deconvolution and niche analysis      # RCTD/Cell2location, QuPath/HALO, proximity
#### Survival analysis and predictive modelling    # KM, Cox PH, ML cross-validation, external transfer
#### Statistics and reproducibility                # Sample size, blinding, normality, two-sided, FDR
#### Reporting summary / Data availability / Code availability
```

### 2. Cell Press STAR★METHODS (`med 4,928w`, `21` subheadings)
*Cell, Cancer Cell, Immunity, Cell Metab, Cell Stem Cell, Mol Cell, Cell Genomics, Cell Reports.* Mandatory 5 uppercase headings:
1. **`KEY RESOURCES TABLE`** (`REAGENT or RESOURCE | SOURCE | IDENTIFIER`): Group under `Antibodies`, `Biological samples`, `Chemicals, peptides, and recombinant proteins`, `Critical commercial assays`, `Deposited data`, `Experimental models: Cell lines`, `Experimental models: Organisms/strains`, `Oligonucleotides`, `Software and algorithms`.
   - **3 KRT Rules**: (a) 1:1 cross-reporting with `METHOD DETAILS`; (b) exclude routine consumables (PBS, ethanol, standard media, tips, basic buffers); (c) exact `Cat#`, `RRID: AB_/CVCL_/SCR_`, software versions, and accessions/DOIs.
2. **`RESOURCE AVAILABILITY`**: `Lead contact` (*"Further information and requests for resources and reagents should be directed to and will be fulfilled by the lead contact, [Name] ([email])."*), `Materials availability` (*"This study did not generate new unique reagents."* or MTA statement), `Data and code availability` (bulleted GEO/GSA-Human/EGA accessions, public datasets, GitHub+Zenodo URL/DOI, and lead-contact reanalysis sentence).
3. **`EXPERIMENTAL MODEL AND STUDY PARTICIPANT DETAILS`**: `Human participants` (2023+ heading; sex, age, ancestry, IRB), `Mice` (strain, source, sex, age, SPF, IACUC), `Cell lines` (origin, sex, culture, STR/mycoplasma).
4. **`METHOD DETAILS`**: Subsections in chronological order of Results.
5. **`QUANTIFICATION AND STATISTICAL ANALYSIS`**: Exact `n` definitions, dispersion (`mean ± SD/SEM`), statistical tests, software, significance cutoffs.

### 3. Science / AAAS Materials and Methods (`med 2,631w`, `15` subheadings)
- **Flagship *Science***: 1–2 sentence conceptual methods inside Results; full `Materials and Methods` in Supplementary Materials PDF + concise `Data and materials availability` in main Acknowledgments.
- ***Sci Adv* / *Sci Transl Med* / *Sci Immunol***: Inline `Materials and Methods` opening with **`Study design`** (objectives, sample-size rationale, inclusion/exclusion, stopping rules, randomization, blinding), experimental/computational subsections, and **`Statistical analysis`**. Comply with **MDAR** (Materials, Design, Analysis, Reporting).

---

## Part 2 — CNS Methods Grammar, Units & Pitfall Fixes

### 1. Tense, Voice (`9.89:1` Past-Passive) & Scientific Style
- **Performed actions (`9.89:1` vs `we`)**: Simple Past Passive (`was/were + V-ed`) — *"Cell suspensions were washed twice with PBS and filtered through a 70-μm strainer."*
- **Bespoke modeling rationale (~9%)**: Simple Past Active (`we + V-ed`) — *"To account for inter-patient batch effects, we integrated samples using Harmony (v1.2.0)."*
- **Mathematical definitions / tool defaults**: Simple Present (`is defined as`, `calculates`).
- **Repository archiving**: Present Perfect + Simple Present (`have been deposited ... and are publicly available`).
- **Units & Syntax**: Always **`g`** (never `rpm`, e.g., `300g for 5 min at 4 °C`); true minus **`−80 °C`** + space before `°C`; abbreviated `s, min, h, d`; hyphenate compound adjectival units (`5-μm sections`, `12-h cycle`, `150-bp paired-end reads`); software with version + original citation (`Seurat (v4.3.0)`, `R (v4.3.2)`).

### 2. Core Past-Passive Verbs & High-Prevalence Connectors
| Stage / Function | Authentic CNS Vocabulary & Phrasing (`Doc %` in 307 Papers) |
| :--- | :--- |
| **Cohort & Ethics** | `approved, enrolled, recruited, obtained, collected, archived, confirmed, staged, matched, randomized` |
| **Wet-Lab & Prep** | `minced, digested, dissociated, filtered, lysed, centrifuged, washed, resuspended, incubated, stained, fixed, blocked, seeded, maintained, treated, transduced, sorted, extracted, quantified, implanted, monitored, euthanized` |
| **Seq & Bioinformatics** | `constructed, sequenced, demultiplexed, trimmed, aligned, mapped, retained, excluded, corrected, decontaminated, normalized, scaled, integrated, reduced, clustered, annotated, inferred, scored, deconvolved, trained, validated, benchmarked` |
| **Stats & Archiving** | `performed, calculated, assessed, compared, tested, adjusted, stratified, modeled, defined, summarized, deposited, archived` |
| **Top Connectors** | `..., respectively` (`71%`) · `To [assess/evaluate/identify/account for] ...,` (`66%/34%`) · `Briefly,` (`55%`) · `according to the manufacturer's instructions` (`50%`) · `Following / Subsequently / Next / Finally / Prior to` (`15–46%`) · `retained for downstream analysis` (`41%`) · `as previously described` (`39%`) · `in accordance with` (`35%`) · `with default parameters` (`30%`) · `Specifically / on the basis of` (`25%`) |

### 3. Top 12 Chinglish / Informal Pitfalls → Authentic CNS Replacements
| ❌ Avoid | ✅ Authentic CNS Replacement |
| :--- | :--- |
| `We used Seurat to do clustering.` | `Unsupervised clustering was performed in Seurat (v4.3.0) via Leiden clustering (resolution = 0.6).` |
| `Deleted low quality cells (MT > 20%).` | `Low-quality cells with > 20% mitochondrial transcripts were excluded from downstream analysis.` |
| `According to kit instruction...` | `Total RNA was extracted using [Kit] according to the manufacturer's instructions.` |
| `Spun at 1500 rpm for 5 minutes.` | `Cell suspensions were centrifuged at 300g for 5 min at 4 °C.` |
| `Put in 37°C incubator with 5% CO2.` | `Cells were maintained at 37 °C in a humidified atmosphere containing 5% CO₂.` |
| `Mice were killed when tumors got big.` | `Mice were euthanized when tumour volume reached the humane endpoint of 1,500 mm³ or upon ulceration.` |
| `Cell lines were checked for mycoplasma.` | `Cell lines were authenticated by STR profiling and routinely tested negative for mycoplasma.` |
| `Mapped to hg38` / `removed batch by Harmony.` | `Aligned to GRCh38 (GENCODE v43) via STAR (v2.7.10b); inter-patient batch effects were mitigated using Harmony (v1.2.0).` |
| `DEGs were found by FindMarkers.` | `DEGs were identified via two-sided Wilcoxon rank-sum test (FindMarkers; min.pct = 0.1, logfc.threshold = 0.25) with BH FDR adjustment.` |
| `Survival was tested by KM curve.` | `Kaplan–Meier curves were estimated using survival (v3.5-7) and compared by two-sided log-rank test.` |
| `Didn't calculate sample size.` | `No statistical methods were used to predetermine sample sizes, but our sample sizes are similar to previous publications.` |
| `First, ... Second, ... Then, ... After that...` | `Briefly, ... Following [step], ... Subsequently, ... Finally, ...` |

---

## Part 3 — Reusable Experimental & Clinical Modules (10 Modules)

Replace `[SLOTS]` with verified study parameters; keep routine reagents in Supplementary Tables / KRT (Part 0).

1. **Human Cohorts & Ethics (`50.8%`)**: `A total of [N] patients with histologically confirmed [cancer] were enrolled at [Hospital] ([Month Year]–[Month Year]). Clinical specimens ([biopsies/blood]) were collected [prior to / during] [regimen]. The study was approved by the IRB of [Institution] (protocol [XXXX]) in accordance with the Declaration of Helsinki, with written informed consent from all participants. Staging followed [AJCC 8th ed.] and response followed [RECIST v1.1]; clinicopathological details are in [Supplementary Table 1].`
2. **Animal Models & *In Vivo* Treatments (`45.0%`)**: `Six- to eight-week-old [sex] [strain] mice ([Vendor]) were housed under SPF conditions (18–23 °C, 40–60% humidity, 12-h light/dark cycle, food/water ad libitum) under IACUC approval ([Institution], protocol [XXXX]). [Cell count] [cell line] cells in [volume] [PBS/Matrigel] were injected [subcutaneously/orthotopically]. At [~80–100 mm³], mice were randomized to [arms] (n = [8]/group) and dosed with [agent, dose, route, schedule]. Tumours were measured every [2–3 d] by blinded investigators (V = length × width² / 2); mice were euthanized at [1,500 mm³] or upon ulceration/distress.`
3. **Cell Lines & Culture (`74.6%`)**: `Human [Line A] and [Line B] cells ([ATCC/DSMZ]) were maintained in [DMEM/RPMI-1640] with 10% (v/v) FBS and 1% penicillin–streptomycin at 37 °C with 5% CO₂; reagent catalogue numbers are in [Supplementary Table X]. All lines were authenticated by STR profiling and routinely tested negative for mycoplasma.`
4. **Tissue Dissociation & Flow Cytometry (`55.4%`)**: `Fresh surgical specimens were minced (~1-mm³ fragments) and digested in [collagenase IV + DNase I] (37 °C, [30 min]), passed through a 70-μm strainer, centrifuged (300g, 5 min, 4 °C), erythrocyte-lysed (ACK buffer), and resuspended in PBS/0.04% BSA (viability > 85%). For flow cytometry, cells were Fc-blocked, stained with viability dye and surface antibodies ([Supplementary Table X]; 30 min, 4 °C), and—where indicated for cytokines—stimulated ex vivo (PMA/ionomycin + Brefeldin A, 4 h) and fixed/permeabilized according to the manufacturer's instructions. Data were acquired on a [LSRFortessa/Aurora] (FlowJo v10.9.0) or sorted on a [FACSAria III] (100-μm nozzle).`
5. **Single-Cell & Spatial Library Prep (`61.6%`)**: `Suspensions targeting [8,000–10,000] cells/sample were processed on a [Chromium X] using the [10x Genomics 5'/3' + V(D)J Kit] according to the manufacturer's instructions, QC-checked (TapeStation/Qubit), and sequenced on [NovaSeq 6000] (150-bp paired-end; ≥ [50,000] reads/cell GEX, [5,000] V(D)J). For FFPE spatial transcriptomics, blocks passing DV200 > [50%] were sectioned at 5 μm onto [Visium CytAssist / Xenium] slides, H&E-imaged (20×), and processed per the manufacturer's protocol (≥ [25,000] read pairs/spot).`
6. **Histology, IHC & Multiplex IF (`57.0%`)**: `Serial 4-μm FFPE sections underwent heat-induced epitope retrieval ([Tris-EDTA pH 9.0 / citrate pH 6.0]) and sequential tyramide signal amplification ([Opal 7-Color Kit, Akoya]) per the manufacturer's instructions (antibodies, dilutions and catalogue numbers in [Supplementary Table X]), followed by DAPI counterstaining and 20× whole-slide scanning ([PhenoImager HT], 0.5 μm pixel⁻¹).`
7. **CRISPR–Cas9 & Western Blot**: `sgRNAs targeting [GENE] or non-targeting control ([Supplementary Table X]) were cloned into [lentiCRISPRv2], packaged in HEK293T cells (psPAX2/pMD2.G), transduced with 8 μg ml⁻¹ polybrene, and selected with [puromycin] for [7 d]; knockout was verified by immunoblotting and Sanger sequencing. For immunoblotting, RIPA lysates were BCA-quantified and subjected to standard SDS–PAGE, PVDF transfer, antibody probing ([Supplementary Table X]), and ECL detection as previously described.`
8. **Clinical Radiology & Blinded Pathology IHC**: `Paired pretreatment and post-treatment axial [T2-weighted pelvic MRI / contrast CT] scans ([3.0-T scanners]) were independently reviewed by [two] blinded board-certified radiologists ([RECIST v1.1 / pathological review]). Diagnostic [Biomarker] IHC on 4-μm FFPE sections ([clone, autostainer]) was scored (0–3+) per [ASCO/CAP] by [two] blinded pathologists with consensus resolution.`
9. **RT–qPCR, Viability (`IC50`), shRNA & EMT Induction**: `RNA extraction ([TRIzol/RNeasy]), cDNA synthesis (1 μg), and SYBR Green RT–qPCR (technical triplicates, primers in [Supplementary Table X]) were performed per the manufacturers' instructions (normalized to GAPDH/ACTB, 2⁻ΔΔCt, n = 3 biological replicates). For phenotype induction, cells were treated with [inducer] for [72 h]. For cytotoxicity, [3,000–5,000] cells/well (96-well plates) were exposed to serial dilutions of [Drug] for [72 h], assayed by [CCK-8/CellTiter-Glo] per manufacturer's instructions, and fitted via 3/4-parameter log-logistic regression (drc/Prism, n = 3) for IC₅₀. Stable shRNA knockdown ([pLKO.1]) or cDNA overexpression ([pLVX]) followed the same second-generation lentiviral packaging and antibiotic selection, verified by RT–qPCR and immunoblotting.`
10. **Orthotopic Models, *In Vivo* MRI Volumetry & Synergy (`LMM`/`log-ANCOVA`)**: `Orthotopic [organ] implantation of [cell count] cells was performed in [6–8-week-old] [strain] mice under isoflurane anaesthesia. Longitudinal volumes were tracked by [3.0/7.0-T] T2-weighted MRI ([TR/TE/slice thickness]). At baseline [~150–200 mm³] (Day [14]), mice were stratified and randomized to vehicle, [Drug A], [Drug B], or combination arms (n = [5–8]/group). Blinded slice-by-slice ROI segmentation yielded tumour volumes. Growth trajectories were analyzed via linear mixed-effects models (lme4, random mouse intercepts) and multiplicative synergy via baseline-adjusted log-ANCOVA (Drug A × Drug B interaction < 1, two-sided P < 0.05).`

---

## Part 4 — Reusable Computational, Bioinformatics & ML Modules (13 Modules)

1. **Bulk RNA-seq & WES/WGS (`58.3%`)**: `FASTQ reads were QC-checked (FastQC v0.12.1), trimmed (fastp v0.23.4, default parameters), aligned to GRCh38 (GENCODE v43) with STAR (v2.7.10b, two-pass), and quantified via featureCounts (Subread v2.0.6) [or Salmon v1.10.1] as TPM/vst counts. For WES, reads were mapped with BWA-MEM (v0.7.17), processed per GATK (v4.4.0) Best Practices, called on matched tumour–normal pairs with Mutect2 + FilterMutectCalls + panel of normals (depth ≥ 20×, VAF ≥ 5%, ≥ 4 reads), and annotated via ANNOVAR/Ensembl VEP (v110).`
2. **scRNA-seq Alignment, Ambient RNA & Doublets (`60.6%`)**: `Reads were aligned to GRCh38 using Cell Ranger (v7.1.0, default parameters). Ambient RNA was removed with SoupX (v1.6.2) [or CellBender v0.3.0] and per-sample doublets with scDblFinder (v1.16.0) [or DoubletFinder/Scrublet]. Cells with <[300] or >[6,000] genes, <[500] UMIs, or >[15%] mitochondrial reads—and genes in <[10] cells—were excluded, retaining [N] nuclei/cells from [M] samples.`
3. **Normalization, Integration & Clustering (`60.6%`)**: `Analyses used Seurat (v4.3.0, R v4.3.2) [or Scanpy v1.9.8, Python v3.10.12] with default parameters unless noted. Counts were log-normalized, top [2,000] variable genes (excluding mito/ribo/Ig/TCR) selected for PCA, inter-patient batches integrated with Harmony (v1.2.0, top [30] PCs), and clustered via Leiden (resolution = [0.6]) with UMAP visualization and canonical marker annotation ([Supplementary Table X]).`
4. **DEGs, Pseudobulk & Pathway/GSEA (`62.2%`)**: `Cluster markers used two-sided Wilcoxon rank-sum tests (Seurat::FindMarkers; min.pct = 0.1, logfc.threshold = 0.25, BH FDR). Clinical group comparisons avoided single-cell pseudoreplication by aggregating raw counts into patient-by-cell-type pseudobulk profiles modeled in DESeq2 (v1.42.0) [or edgeR] adjusting for [covariates] (|log₂FC| > [1], FDR < [0.05]). GSEA ran in fgsea (v1.28.0, 10,000 permutations) against MSigDB Hallmark/GOBP (v2023.2.Hs); single-cell module scores used AUCell/UCell.`
5. **Trajectory, Velocity, Cell–Cell Interaction, CNV & TCR (`28.3%`)**: `Trajectories were inferred via Monocle 3 (v1.3.4) [or Slingshot] rooted using CytoTRACE (v0.3.3) and validated with velocyto (v0.17.17) + scVelo (v0.3.1, dynamical mode). Ligand–receptor signaling used CellChat (v1.6.1) [or CellPhoneDB/NicheNet] (1,000 permutations, P < 0.01). Malignant CNVs were inferred via inferCNV (v1.18.1) [or CopyKAT] referencing diploid immune cells. Productive αβ TCR clonotypes (Cell Ranger vdj v7.1.0) were analyzed via scRepertoire (v2.0.0).`
6. **Spatial Deconvolution & mIF Quantification (`57.0%`)**: `Visium reads were processed with Space Ranger (v2.1.1, GRCh38), deconvolved via RCTD (spacexr v2.2.1) [or Cell2location] referencing the matched scRNA-seq atlas (doublet_mode = 'full'), and clustered into spatial niches. Multispectral mIF slides were unmixed (inForm v2.6.0), segmented (QuPath v0.5.0/StarDist or HALO), phenotyped under blinded pathologist review, and tested for [30-μm] colocalization against 1,000 compartment-matched label permutations (squidpy/spatstat).`
7. **Survival, Cox PH & Predictive ML (`42.0%`)**: `OS/PFS were analyzed in survival (v3.5-7)/survminer (v0.4.9) via Kaplan–Meier curves and two-sided log-rank tests; multivariable Cox PH models adjusted for [covariates] with Schoenfeld residual verification (cox.zph). Classifiers ([LASSO/RF/XGBoost], scikit-learn v1.4.0) standardized features strictly inside each training fold under repeated stratified 5-fold CV and were evaluated on held-out external cohorts (AUROC with 1,000-bootstrap 95% CI; TreeSHAP v0.45.0).`
8. **FFPE snRNA-seq (`10x Flex`), `decontX` & Consensus NMF**: `FFPE curls (25–50 μm) were processed with Chromium Fixed RNA Profiling (10x Genomics) per manufacturer's instructions and aligned with Cell Ranger multi (v7.x). Ambient RNA was removed per library via decontX (celda v1.x). Per-tumour malignant cNMF/NMF (ranks K = 4–9) programs were clustered by Jaccard similarity into [K] consensus states (top [30–50] genes) and scored with UCell (v2.x).`
9. **Subcellular Spatial (`Visium HD`/`Xenium`), Distance Gradients & Regression**: `FFPE blocks (DV200 > [30–50%]) were processed with Visium HD / Xenium per protocol and Space Ranger (v3.x). Native 8-μm bins (plus 16/32/64-μm sensitivity) were deconvolved via RCTD. Nearest Euclidean distances (0–200 μm) to [endothelial/stromal] bins were computed via scipy.spatial.cKDTree; paired proximal (≤50 μm) vs distal (100–250 μm) within-patient comparisons used two-sided Wilcoxon signed-rank tests, and multivariable linear models adjusted for vessel distance and log₁₀(UMI).`
10. **Serial mIHC Registration (`VALIS`), `Cellpose` & CN Stability**: `Serial mIF slides were co-registered via VALIS (v1.x, DAPI anchor), segmented with Cellpose (v2/v3) [or InstanSeg], arcsinh-transformed, slide-normalized, and gated into mutually exclusive lineages (rules in code repository). Cellular neighbourhoods were clustered from [M]-lineage composition within radius [40 μm] (mini-batch k-means, K = [10]) with radius (20–150 μm) and K (5–13) sensitivity checks (Supplementary Fig. X).`
11. **Computational Pathology Foundation Models (WSI → Spatial Probes)**: `H&E WSIs co-registered to serial mIHC (VALIS) were tiled into foreground patches ([224×224 px], 20×, ~0.5 μm pixel⁻¹) and encoded via frozen pretrained foundation models ([e.g., UNI2-h, Prov-GigaPath, H-optimus-0, phikon-v2]). Regularized spatial decoders (PyTorch/scikit-learn) were trained under patient-grouped 5-fold CV and transferred without retraining to external cohorts ([Supplementary Table X]; exact architectures/hyperparameters in public repo).`
12. **Public Cohorts, Purity Adjustment & Pharmacogenomics (`DepMap`/`PRISM`/`GDSC2`)**: `External cohort matrices and outcomes ([Supplementary Table X]) were obtained from GDC/cBioPortal/GEO and Z-scored within each cohort. Tumour purity was estimated via ESTIMATE (v1.x) for purity-adjusted partial Spearman correlations (ppcor). DepMap CRISPR Chronos, PRISM/GDSC2 ln IC₅₀, and CCLE mRNA/RPPA ([release]) were tested via two-sided Spearman correlations with 1,000-bootstrap 95% CIs.`
13. **Treatment-Interaction Cox, Multivariable Logistic & Permutation Tests**: `Predictive vs prognostic specificity was tested via biomarker × treatment Cox interaction terms (P_int, two-sided Wald test). Multivariable logistic regression estimated covariate-adjusted ORs per s.d. (95% CI). Compact validation AUCs were evaluated via exact or 10,000-iteration label-permutation tests (P_perm).`

---

## Part 5 — Statistics, Reporting, Data & Code Availability (Mandatory Closing Blocks)

1. **Nature Portfolio (`Statistics and reproducibility`)**:
   > `All statistical analyses were performed in R (v4.3.2), Python (v3.10.12) or GraphPad Prism (v10.1.2). No statistical methods were used to predetermine sample sizes, but our sample sizes are similar to those reported in previous publications. Mice were randomly allocated to groups, and investigators were blinded during tumour measurement and histological assessment. Normality was assessed using the Shapiro–Wilk test. Unless otherwise specified, all tests were two-sided: Wilcoxon rank-sum or unpaired/Welch's t-test (two independent groups), Wilcoxon signed-rank or paired t-test (paired), Kruskal–Wallis with Dunn's test or ANOVA with Tukey's/Šídák's test (≥3 groups), Spearman ρ or Pearson r (correlations), and Fisher's exact or χ² test (categorical). Multiple testing was adjusted via Benjamini–Hochberg FDR (adjusted P < 0.05). In vitro experiments represent ≥3 independent biological replicates unless noted in figure legends.`
2. **Cell Press (`QUANTIFICATION AND STATISTICAL ANALYSIS`)**:
   > Same statistical test specification, explicitly stating: `Exact n values, what n represents (patients, mice, or biological replicates), center/dispersion definitions (mean ± SD/SEM or median with IQR), and exact tests appear in figure legends and Results. Significance: *p < 0.05, **p < 0.01, ***p < 0.001, ****p < 0.0001; ns, not significant.`
   *(For Cell Press `RESOURCE AVAILABILITY` verbatim block, see Part 1 §2 above.)*
3. **Nature `Reporting summary`**: `Further information on research design is available in the Nature Portfolio Reporting Summary linked to this article.`
4. **Data Availability**:
   - *Open-access (GEO/SRA)*: `Raw and processed [omics] data have been deposited in GEO under accession [GSEXXXXXX] (or SRA [PRJNAXXXXXX]). Processed objects are on Zenodo (https://doi.org/10.5281/zenodo.[XXXXXXX]). Source data are provided with this paper.`
   - *Controlled-access human genomics (GSA-Human/EGA)*: `Raw human sequencing data have been deposited in [GSA-Human (HRAXXXXXX) / EGA (EGASXXXXXXXXXXX)] under controlled access to protect participant privacy in compliance with institutional ethics and national regulations. Qualified academic researchers may apply via the [DAC URL/email]; requests are reviewed within [30 d] under a non-commercial Data Access Agreement. De-identified processed count matrices and metadata are publicly available at [GEO/Zenodo].`
5. **Code Availability**: `All custom scripts for preprocessing, statistical analysis and figure generation are publicly available on GitHub (https://github.com/[ORG]/[REPO]) and archived on Zenodo (https://doi.org/10.5281/zenodo.[XXXXXXX]) under the [MIT] license.`
6. **Science / AAAS (`Data and materials availability`)**: `All data needed to evaluate the conclusions are present in the paper and/or Supplementary Materials. Raw sequencing data are deposited in [GEO/GSA-Human] ([ID]); custom code is archived on Zenodo ([DOI]); [reagent] is available from [Institution] under an MTA.`
