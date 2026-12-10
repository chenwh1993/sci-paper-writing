# Discussion & Limitations Writing Rules, MIT/Harvard Architecture & Idiomatic Corpus

Empirically distilled from **1,429** 2025–2026 high-impact Discussions (**627** explicit Limitations blocks), benchmarked directly against the **MIT/Harvard CommKit *Journal Article: Discussion*** standard (including its annotated *Cell* and *Science Translational Medicine* exemplars).

---

## 1. Journal Length & Limitations Specifications (`n = 1,429`)

| Target Journal | Median Words | Median Paragraphs | Explicit Limitations Rate | Exact Editorial Requirement |
| :--- | :---: | :---: | :---: | :--- |
| **Cell / Cancer Cell / Immunity / Cell Rep Med / Cell Genom** | **861–1,124w** | **7–10** | **85.0–98.3%** (*Cell/CRM/CG*; ~100% in final print) | **MANDATORY dedicated `Limitations of the study` subheading** at the end of Discussion! |
| **Nat Med / Clin Cancer Res** | **1,175–1,209w** | **4–9** | **55.0–70.0%** | Strong clinical expectation of a dedicated penultimate Limitations paragraph (`Our study has several limitations...`). |
| **Nature** | **640w** | **2–4** | 25.9% | Ultra-concise conceptual elevation; weave 1–2 caveats gracefully without a standalone heading. |
| **Nat Cancer / Nat Immunol / Nat Genet / Nat Cell Biol** | **727–915w** | **3–4** | 20–38% | Tight 3–5 paragraph conceptual & translational discussion; concise inline caveats. |
| **Nat Methods / Nat Biotechnol** | **586–828w** | **2–3** | 30–44% | Focus sharply on method generality, scalability boundaries, and extension scenarios. |
| **Science / Sci Transl Med / Sci Adv / Cancer Discov / Nat Commun** | **880–1,242w** | **4–7** | 33–48% | Classic 5-block MIT/Harvard structure; concise caveats in penultimate paragraph. |

---

## 2. The MIT/Harvard 5-Block Discussion Architecture (Mirroring Introduction)

Introduction moves **Broad → Narrow** (posing the *Big Question*); Discussion mirrors it **Narrow → Broad** (showing how your findings answer the *Big Question*):

| Block | Paragraph Slot | Core Mission | Hard Rule |
| :--- | :--- | :--- | :--- |
| **Block 1: Conceptual Summary** | **P1** (1 para) | State the paper's overarching conclusion in 2–4 sentences and explicitly answer the big question posed in Introduction. | **ZERO raw P values, HRs, AUCs, or exact percentages!** (`99.6%` of 2025–2026 top Discussions obey this!) |
| **Block 2: Literature Triangulation & Paradox Reconciliation** | **P2–P3** (1–2 paras) | Explain **how and why** your findings confirm, extend, refine, or reconcile contradictions with prior studies/theories. | Never merely list citations; diagnose the **biological or technical reason** for any discrepancy (e.g., tissue compartment, disease stage, treatment timing, assay resolution). |
| **Block 3: Scientific, Mechanistic & Translational Implications** | **P3–P5** (Largest share: 40–50% of Discussion!) | Unpack **1 distinct conceptual or translational theme per paragraph**: (a) new mechanistic principle / open upstream–downstream questions, (b) therapeutic targeting / drug delivery / combination strategy / patient stratification (`76.8%` of oncology papers), or (c) pan-cancer / platform generality. | Keep each paragraph anchored to a concrete, testable implication — ban empty clichés (`"has great potential"`). |
| **Block 4: Limitations in Scope** | **Penultimate P** or **Cell Press `Limitations of the study` subheading** | Candidly identify scope boundaries that leave parts of the big question open — paired constructively with existing mitigations and next steps. | Follow the **3-Part Constructive Limitations Formula** below; never self-sabotage your core claim. |
| **Block 5: Forward-Looking Horizon** | **Closing 2–3 sentences** | Project how extending this work (prospective trials, spatial perturbation, cross-cancer profiling, engineering) will advance the field. | Grounded, restrained optimism — zero hype (`revolutionize`, `cure`). |

> **Structural Flexibility & Anti-Template Rhythm Rules (`n = 1,409` CNS / `176` *Nat Commun* Discussions, v1.5)**:
> - **Standard Sequential Model (*Sci Transl Med* style)**: Summary (P1) → Literature comparison (P2) → Scientific implications (P3) → Engineering/translational utility (P4) → Limitations (P5) → Forward-looking closing.
> - **Interleaved Thematic Model (*Cell* style)**: Summary + immediate mechanistic caveat (P1) → Theme 1 implications (P2) → Theme 2 implications (P3) → Theme 3 implications (P4) → `Limitations of the study` (dedicated subheading) → Closing horizon.
> - **Single-Topic Paragraph Discipline & Sentence Rhythm**: Keep each Discussion paragraph focused on **ONE biological theme (`~110–155w`)** with candid historical clinical-trial context; keep sentences crisp (`median 20–26 words` vs CNS `23.5w` / *NC* `22.0w`; `≥ 20%` short `≤ 18w` sentences; `≤ 15%` sentences `≥ 40w`). Split multi-clause walls at `;`, `whereas`, and `while V-ing`.
> - **Anti-Template Opener Cap (`≤ 18%`)**: Real CNS Discussions use formulaic transition openers (`Consistent with`, `In line with`, `In contrast to`, `Whereas`, `Taken together`, `Furthermore`, `Importantly`, `Notably`, `Similarly`, `Finally`) in only **`4.5%` (P90 `11.1%`)** of sentences! Lead most sentences directly with the biological idea or question.
> - **Genuine New Literature Depth (`disc_new ≥ 10`)**: Introduce **`+10–14` brand-new references** (clinical trials, cross-cancer comparisons, alternative mechanisms) rather than merely recycling Intro/Results references and re-listing your own numbers.
> - **Wet-Lab Boundary Honesty**: Place mechanistic hypotheses for **unperturbed** omics/spatial observations here in Discussion ONLY, clearly marked with epistemic hedging (`raises the testable hypothesis that...`, `warrants direct biochemical interrogation`).
> - **Macro-Conceptual Zoom Level (ZERO Micrometer Ranges, Cohort-Inventory Recaps, Assay-Glitch Limitations, or Model Brand Names!)**: Discussion sits at 30,000-ft conceptual altitude — **NEVER** repeat micrometer sub-ranges (`steep 25- to 50-µm gradients` → write *"steep perivascular gradients"*!), **NEVER** stack `≥ 3` slide/biopsy/hospital counts in one sentence (`Across 24 external slides, 79 multicentre slides from 24 hospitals and 28 paired biopsies` — only **`0.61%`** of 1,464 CNS Discussions! → write *"across independent multi-centre cohorts"*!), **NEVER** name specific pretrained AI backbones (`pure ModelX` → write *"pathology foundation models"*!) or defensive badges (`zero-conflict`, `single-backbone`), and keep **Limitations focused on biological/clinical scope** (retrospective cohort, unperturbed mechanism, prospective trials) rather than minor lab/assay housekeeping glitches (`two-batch RNA-seq`, `sparse 8-µm capture` — **`0.00%`** in 1,464 CNS Discussions; put those in Methods!).

---

## 3. Authentic CNS Discussion Phrasebank (`n = 1,429`)

### 3.1 Block 1 — Zero-Repetition Conceptual Synthesis Openers (`99.6%` clean!)
- `In this study, we identified [key entity] as a central organizer of [phenotype], bridging [concept A] and [concept B].` *(Top #1 opener)*
- `Here, we demonstrate that [pathway/strategy] is feasible/essential for [outcome], providing a unified framework for understanding [big question].`
- `A defining paradox in [cancer] is [X vs Y]. Our findings resolve this tension by showing that [mechanism].`
- `Collectively, our multi-omic and functional analyses establish a [A–B–C] axis that governs [process].`

### 3.2 Block 2 — Literature Triangulation & Paradox Reconciliation Stems
- **Confirmation / Extension**:
  - `Consistent with previous studies showing that [X], we observed that...` (`39.5%`)
  - `In line with / In agreement with recent reports in [cancer B], ...` (`15.8%`)
  - `Our findings complement and extend the work of [Author] et al. by demonstrating that...`
- **Nuanced Contrast / Paradox Reconciliation (HIGHEST EDITORIAL PRESTIGE)**:
  - `In contrast to earlier bulk studies that attributed [Y] solely to [cell A], our spatially resolved profiling demonstrates that [cell B] locally...` (`8.8%`)
  - `Whereas prior work focused on [stromal/systemic source], our data identify [tumour-intrinsic source] as sufficient to establish...`
  - `This apparent discrepancy may reflect differences in [disease stage / treatment exposure / anatomical compartment / assay resolution].`
  - `Together, these studies reconcile earlier observations and point to a context-dependent dual role of [X].`

### 3.3 Block 3 — Implications & Concrete Translational Roadmap Stems
- **Mechanistic / Conceptual**:
  - `The observation that [X] occurs across [contexts] suggests that...` (`66.1%`)
  - `These findings raise the intriguing possibility that...`
  - `Our data provide a mechanistic explanation for why [clinical trial / therapy] exhibits limited durability...`
  - `This work sheds light on the cellular plasticity underlying...`
- **Therapeutic / Clinical Translation (`76.8%` of oncology Discussions)**:
  - `From a translational perspective, targeting [X] may provide dual therapeutic opportunities by [action 1] and [action 2].`
  - `Notably, our biomarker signature could enable prospective patient stratification to identify individuals most likely to benefit from [regimen].`
  - `Translating [agent] into clinical practice will require addressing [delivery/toxicity hurdle], for example by engineering [systemic formulation / bispecific / combination schedule].`
- **Method / Resource Generality**:
  - `Although demonstrated here in [cancer A], our computational/experimental framework is broadly applicable to other malignancies characterized by [feature].`

---

## 4. Strategic Limitations Law (Only `2–3` Major Scope Boundaries, Zero Minor Details, Zero Self-Sabotage)

**Golden Selection Rule — Every Limitation MUST Pass BOTH Filters**:
1. **High-Level & Important**: Address ONLY the **`2–3` biggest, naturally expected scope boundaries** (e.g., *prospective multi-centre clinical validation*, *generalizability across additional tumour types/regimens*, *future mechanistic dissection of an upstream step beyond the study's scope*).
2. **Minimum Impact on Core Results Reliability (ZERO Self-Sabotage!)**: Frame limitations strictly as **external generalizability or next-stage extensions** — NEVER cast doubt on the internal validity of your main Results, and **NEVER volunteer minor technical/experimental details** (batch effects, capture sparsity, segmentation/registration tolerances, scanner heterogeneity, panel coverage, normalization tweaks, or tiny subgroup caveats — routine methodology belongs in **Methods**, NOT Limitations!).

Structure each of the `2–3` points with the **3-Part Constructive Formula**:
> **[1. High-Level Scope Boundary]** → **[2. Internal Mitigation / Existing Validation]** → **[3. Actionable Next-Stage Study]**

### Authentic Strategic Limitations Stems (`n = 627`; Keep to `2–3` Points Max!)
> **Anti-Stiffness Rule (`n = 1,401` CNS Discussions)**: Reserve `First, ... Second, ...` for **at most ONE paragraph** across the entire Discussion (typically Limitations, or weave organically without numbering); never repeat `First/Second/Third` across multiple Discussion paragraphs (`0.0%` in *Nat Commun*!).
- `Our study has several limitations that warrant consideration.` / `Several limitations of scope merit note.`
- **Point 1 (Retrospective / Prospective Clinical Translation)**: `Although our clinical analyses were retrospective, the core association replicated consistently across independent external cohorts; prospective biomarker-stratified clinical trials will be needed to establish clinical utility.`
- **Point 2 (Preclinical-to-Human / Mechanistic Extension)**: `While our functional models establish causal necessity for [X] in vivo, longitudinal pharmacodynamic biopsies in treated patients will be required to confirm target engagement clinically.`
- **Point 3 (Optional — Cross-Cancer / Upstream Horizon)**: `Finally, whether this axis operates identically across [other tumour lineages / combination regimens] warrants dedicated investigation in future pan-cancer cohorts.`

### Block 5 — Forward-Looking Closing Stems
- `Looking ahead, integrating [our framework/signature] into prospective adaptive clinical trials will be essential to translate these insights into improved patient outcomes.`
- `Ultimately, clarifying how [local niches / metabolic circuits] shape [resistance] provides a basis for rational combination therapies across solid tumours.`
- `Collectively, this resource and mechanistic framework provide a foundation for intercepting [cancer progression] and overcoming immunotherapy resistance.`

---

## 5. Discussion Anti-Patterns & Rewrites

| Weak / Amateur Draft (❌) | CNS Publication-Grade Rewrite (✅) |
| :--- | :--- |
| `In conclusion, in this study we found Gene X increased 3.4-fold (P = 0.0002), AUC was 0.87, and survival HR was 2.1 (P = 0.01).` *(Repetitive P1 stat dump!)* | `In this study, we establish Gene X as a spatially restricted driver of myeloid-mediated immune exclusion, offering both a mechanistic explanation for anti-PD-1 resistance and a stratification biomarker in advanced NSCLC.` |
| `Wang et al. (2023) found X was good, which is opposite to our results. Maybe their experiments had problems.` *(Hostile & unscientific!)* | `Whereas Wang et al. reported a tumour-suppressive role for X in early-stage lesions, our longitudinal profiling shows that X acquires immunosuppressive activity specifically after hypoxic niche remodeling, underscoring its stage-dependent plasticity.` |
| `A limitation is our sample size is small (n = 18), so our results may not be reliable.` *(Self-sabotage!)* | `Although our discovery cohort comprised 18 longitudinally profiled patients—limiting subgroup power for rare genomic subtypes—the core clonal selection trajectory was independently corroborated across two external multi-center cohorts (n = 214) and warrants prospective validation in larger trials.` |
