#!/usr/bin/env python3
"""
query_local_corpus.py — Optional Pluggable Bridge to Local Tumor-Omics HTML/JS Corpus Indexes.

Queries local interactive literature indexes (when present on disk) in pure standard-library Python
with ZERO hardcoded personal paths and ZERO third-party dependencies:
  1. `results-plan` — Peer Results subheading chains, 1:1 Main<->Supp figure pairing & role split rules
                      (5,667 tumor-omics papers, 39,677 Results sections, 17 families, 43 roles)
  2. `argument`     — Peer Intro-Gap -> Study-Design -> Results -> Discussion -> Limitations breakdowns
                      (6,665 tumor-omics papers + expert analyses)
  3. `corpus`       — Millisecond FNV-1a inverted-index retrieval across 2,630,209 real published CNS
                      sentences (Title/Abstract/Intro/Results/Discussion/Methods/Captions) with context
  4. `learn`        — All-in-one "From My Results Notes -> Peer Blueprint + Main/Supp Plan + Live Corpus"

Anti-Conflict Governance:
  - Queries ONLY empirical published-paper records (explicitly ignores any external blog/guide PDFs).
  - Retrieved peer blueprints & sentences supply real structural patterns and authentic domain phrasing;
    ALWAYS normalize final prose to `sci-paper-writing`'s target-journal standards (`references/14` & `15`:
    stat-light Results, target-journal `Fig. 1a` vs `Figure 1A`, certainty verb ladder, UK/US spelling).

Corpus Path Resolution (in order):
  1. `--corpus-dir <dir>`
  2. Environment variable `SCI_WRITING_CORPUS_DIR`
  3. Gitignored pointer file `<skill_root>/.local_corpus_dir`
  4. Workspace pointer file `<skill_root>/../../.sci_writing_corpus_dir`
"""

import argparse
import base64
import gzip
import json
import os
import pathlib
import re
import sys
from collections import Counter
from typing import Dict, List, Optional, Sequence, Tuple

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

# Canonical filenames inside a compatible local tumor-omics index directory
FILE_RESULTS_CATALOG = "肿瘤论文Results编排与组图检索.html"
FILE_ARGUMENT_DB = "肿瘤组学论文的论证拆解.html"
FILE_WRITING_CORPUS = "肿瘤组学英文写作语料库.html"
DIR_WRITING_DATA = "英文写作语料数据"

SEC_LABELS = {
    "T": "Title",
    "A": "Abstract",
    "I": "Introduction",
    "R": "Results",
    "D": "Discussion",
    "M": "Methods",
    "F": "Figure Captions",
}

JOURNAL_ALIASES = {
    "nature": "Nature",
    "cell": "Cell",
    "science": "Science",
    "cancer_cell": "Cancer Cell",
    "nat_med": "Nature Medicine",
    "nat_commun": "Nature Communications",
    "nat_cancer": "Nature Cancer",
    "nat_genet": "Nature Genetics",
    "nat_immunol": "Nature Immunology",
    "nat_methods": "Nature Methods",
    "nat_biotechnol": "Nature Biotechnology",
    "nat_cell_biol": "Nature Cell Biology",
    "immunity": "Immunity",
    "sci_adv": "Science Advances",
    "sci_transl_med": "Science Translational Medicine",
    "sci_immunol": "Science Immunology",
    "cancer_discov": "Cancer Discovery",
    "cancer_res": "Cancer Research",
    "clin_cancer_res": "Clinical Cancer Research",
    "cell_rep_med": "Cell Reports Medicine",
    "j_clin_invest": "Journal of Clinical Investigation",
    "j_exp_med": "Journal of Experimental Medicine",
    "ann_oncol": "Annals of Oncology",
    "mol_cell": "Molecular Cell",
}

STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "were", "was", "are", "our", "have",
    "has", "had", "not", "but", "into", "across", "between", "within", "using", "used", "also",
    "more", "most", "both", "each", "than", "their", "these", "those", "which", "where", "when",
    "show", "showed", "shown", "found", "data", "results", "result", "figure", "fig", "figs",
    "table", "supplementary", "extended", "patients", "patient", "samples", "sample", "cohort",
    "cohorts", "cells", "cell", "tumor", "tumors", "tumour", "tumours", "cancer", "study",
    "analysis", "analyses", "levels", "level", "high", "low", "higher", "lower", "significant",
    "significantly", "associated", "group", "groups", "compared", "versus", "after", "before",
    "during", "through", "under", "based", "including", "however", "whereas", "while", "only",
    "two", "three", "four", "five", "six", "seven", "one", "all", "can", "may", "could", "would",
}

# Lightweight keyword -> Results catalog role hint map for `learn`
ROLE_HINTS = {
    "spatial": ["neighbor", "distance"],
    "niche": ["neighbor", "distance"],
    "boundary": ["distance", "neighbor"],
    "margin": ["distance", "neighbor"],
    "vessel": ["distance", "neighbor"],
    "perivascular": ["distance", "neighbor"],
    "visium": ["neighbor", "distance"],
    "xenium": ["neighbor", "distance"],
    "cosmx": ["neighbor", "distance"],
    "codex": ["neighbor", "distance"],
    "mif": ["distance", "human"],
    "ihc": ["human", "distance"],
    "ligand": ["talk"],
    "receptor": ["talk"],
    "paracrine": ["talk"],
    "crosstalk": ["talk"],
    "cellchat": ["talk"],
    "plasticity": ["lineage", "expression"],
    "trajectory": ["lineage"],
    "pseudotime": ["lineage"],
    "emt": ["lineage", "expression"],
    "metaprogram": ["expression", "identity"],
    "nmf": ["expression", "identity"],
    "resistance": ["resist", "response"],
    "resistant": ["resist", "response"],
    "responder": ["response"],
    "non-responder": ["response"],
    "icb": ["response", "immune"],
    "neoadjuvant": ["longitudinal", "response"],
    "longitudinal": ["longitudinal"],
    "pre-treatment": ["longitudinal"],
    "post-treatment": ["longitudinal"],
    "synergy": ["combo", "inmodel"],
    "combination": ["combo", "inmodel"],
    "knockdown": ["depend", "perturb"],
    "knockout": ["depend", "perturb"],
    "crispr": ["screen", "depend"],
    "rescue": ["restore"],
    "xenograft": ["inmodel", "growth"],
    "orthotopic": ["inmodel", "growth"],
    "mouse": ["inmodel", "growth"],
    "mice": ["inmodel", "growth"],
    "organoid": ["organoid"],
    "survival": ["prognosis"],
    "cox": ["prognosis"],
    "prognostic": ["prognosis"],
    "auc": ["predict"],
    "classifier": ["predict"],
    "foundation": ["predict", "benchmark"],
    "pathology": ["predict", "human"],
    "validation": ["replica"],
    "external": ["replica"],
    "independent": ["replica"],
    "exclude": ["exclude"],
    "confounder": ["exclude", "stability"],
    "metastasis": ["met"],
    "clone": ["clone"],
    "clonal": ["clone"],
    "cnv": ["genome"],
    "atac": ["chromatin"],
    "chromatin": ["chromatin"],
    "metabolism": ["metab"],
    "metabolic": ["metab"],
    "hypoxia": ["metab", "distance"],
}


def resolve_corpus_dir(cli_dir: Optional[str] = None) -> Optional[pathlib.Path]:
    """Locate the local corpus directory without hardcoding any user-specific path in repo files."""
    if cli_dir:
        p = pathlib.Path(cli_dir).expanduser()
        return p if p.is_dir() else None

    candidates: List[str] = []
    env_dir = os.environ.get("SCI_WRITING_CORPUS_DIR", "").strip()
    if env_dir:
        candidates.append(env_dir)

    script_dir = pathlib.Path(__file__).resolve().parent
    skill_root = script_dir.parent
    for ptr in (
        skill_root / ".local_corpus_dir",
        skill_root.parent.parent / ".sci_writing_corpus_dir",
    ):
        if ptr.is_file():
            txt = ptr.read_text(encoding="utf-8", errors="ignore").strip().splitlines()
            if txt and txt[0].strip():
                candidates.append(txt[0].strip())

    for cand in candidates:
        p = pathlib.Path(cand).expanduser()
        if p.is_dir():
            return p
    return None


def _normalize_journal(j: Optional[str]) -> Tuple[Optional[str], bool]:
    """Return (normalized_name, exact_match_flag). Known canonical aliases use exact match so 'nature' != 'Nature Communications'."""
    if not j:
        return None, False
    raw = j.strip()
    key = raw.lower().replace(" ", "_").replace("-", "_")
    if key in JOURNAL_ALIASES:
        return JOURNAL_ALIASES[key], True
    if raw.lower() in {v.lower() for v in JOURNAL_ALIASES.values()}:
        return raw, True
    return raw, False


def _journal_matches(paper_journal: str, j_norm: Optional[str], exact: bool) -> bool:
    if not j_norm:
        return True
    pj = (paper_journal or "").strip().lower()
    jn = j_norm.lower()
    return (pj == jn) if exact else (jn in pj)


def _extract_script_json(html_path: pathlib.Path, script_id: str):
    txt = html_path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(rf'<script[^>]+id=["\']{re.escape(script_id)}["\'][^>]*>(.*?)</script>', txt, re.S)
    if not m:
        raise ValueError(f"Script id={script_id!r} not found in {html_path.name}")
    return json.loads(m.group(1))


def _tokenize_query(text: str) -> List[str]:
    """Extract lowercase alphanumeric/hyphen tokens + CJK terms for scoring."""
    raw = re.findall(r"[A-Za-z0-9][A-Za-z0-9_+.-]{1,30}|[\u4e00-\u9fff]{2,}", text.lower())
    out = []
    seen = set()
    for t in raw:
        t = t.strip(".,;:()[]{}")
        if len(t) < 2 or t in STOPWORDS or t.isdigit():
            continue
        if t not in seen:
            seen.add(t)
            out.append(t)
    return out


def _extract_keywords_from_file(path: pathlib.Path, max_terms: int = 18) -> Tuple[List[str], List[str]]:
    """Extract highest-signal biological/omics terms and inferred Results roles from a user results doc."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    # Strip markdown links & URLs
    text = re.sub(r"https?://\S+", " ", text)
    raw = re.findall(r"[A-Za-z][A-Za-z0-9_-]{2,26}|[\u4e00-\u9fff]{2,6}", text.lower())
    cnt = Counter(t for t in raw if t not in STOPWORDS and not t.isdigit())
    # Boost domain-informative terms appearing in headings or frequent prose
    top_terms = [w for w, _ in cnt.most_common(max_terms)]
    role_votes = Counter()
    for w, freq in cnt.items():
        if w in ROLE_HINTS:
            for r in ROLE_HINTS[w]:
                role_votes[r] += min(freq, 5)
    top_roles = [r for r, _ in role_votes.most_common(6)]
    return top_terms, top_roles


def _print_governance_banner():
    print("[GOVERNANCE] Empirical published-paper records ONLY (legacy blog guides excluded).")
    print("             Adapt peer structure/phrasing to target-journal rules (references/14 & 15: stat-light Results, Fig. 1a vs Figure 1A, verb ladder).\n")


# ---------------------------------------------------------------------------
# 1. `results-plan` — 5,667-Paper Results Progression & Main/Supp Figure Pairing
# ---------------------------------------------------------------------------

def cmd_results_plan(
    corpus_dir: pathlib.Path,
    query: str = "",
    journal: Optional[str] = None,
    family: Optional[str] = None,
    site: Optional[str] = None,
    role: Optional[str] = None,
    top: int = 5,
    extra_roles: Optional[Sequence[str]] = None,
) -> None:
    html_path = corpus_dir / FILE_RESULTS_CATALOG
    if not html_path.is_file():
        print(f"[ERROR] Missing {FILE_RESULTS_CATALOG} in {corpus_dir}")
        sys.exit(2)

    cat = _extract_script_json(html_path, "catalog")
    roles_meta: Dict[str, dict] = cat.get("roles", {})
    fams_meta: Dict[str, dict] = cat.get("families", {})
    papers: List[dict] = cat.get("papers", [])

    j_norm, j_exact = _normalize_journal(journal)
    q_terms = _tokenize_query(query)
    fam_q = family.strip().lower() if family else None
    site_q = site.strip().lower() if site else None
    role_q = role.strip().lower() if role else None

    scored: List[Tuple[float, dict]] = []
    for p in papers:
        if not _journal_matches(p.get("j") or "", j_norm, j_exact):
            continue
        pg = [str(x).lower() for x in (p.get("g") or [])]
        if fam_q and fam_q not in pg:
            continue
        psites = [str(x).lower() for x in (p.get("sites") or [])]
        if site_q and not any(site_q in s for s in psites):
            continue
        secs = p.get("s") or []
        p_roles = set()
        for sec in secs:
            for r in (sec.get("r") or []):
                p_roles.add(str(r).lower())
        if role_q and role_q not in p_roles:
            continue

        # Score relevance
        score = 0.0
        title_l = (p.get("t") or "").lower()
        heads_l = " ".join((s.get("h") or "").lower() for s in secs)
        quotes_l = " ".join((s.get("q") or "").lower() for s in secs)
        sites_l = " ".join(psites)
        if q_terms:
            for t in q_terms:
                if t in title_l:
                    score += 4.0
                if t in heads_l:
                    score += 2.5
                if t in sites_l:
                    score += 3.0
                if t in quotes_l:
                    score += 1.0
            if score == 0.0:
                continue
        else:
            score = 1.0
        # Slight boost for richer recent papers (2023-2026) and clear figure titles
        yr = int(p.get("y") or 2020)
        if yr >= 2024:
            score += 1.2
        elif yr >= 2022:
            score += 0.5
        if len(p.get("figures") or {}) >= 4:
            score += 0.6
        scored.append((score, p))

    scored.sort(key=lambda x: (-x[0], -(int(x[1].get("y") or 0))))
    _print_governance_banner()
    print(f"=== RESULTS PROGRESSION & MAIN/SUPP FIGURE BLUEPRINTS (matched {len(scored)} / {len(papers)} papers; showing top {min(top, len(scored))}) ===")
    if fam_q and fam_q in fams_meta:
        fm = fams_meta[fam_q]
        print(f"[Family Guide: {fm['name']}] Q: {fm['question']}")
        print(f"  Arc: {fm['guide']}\n")

    seen_roles = Counter()
    for rank, (sc, p) in enumerate(scored[:top], 1):
        secs = p.get("s") or []
        figs = p.get("figures") or {}
        main_figs = sorted((int(k) for k in figs if k.isdigit()))
        supp_figs = sorted((k for k in figs if not k.isdigit()))
        fams_str = ", ".join(fams_meta.get(g, {}).get("name", g) for g in (p.get("g") or []))
        sites_str = ", ".join(p.get("sites") or [])
        print(f"[{rank}] ({p.get('j')} {p.get('y')} | PMID:{p.get('k')} | score={sc:.1f})")
        print(f"    Title  : {p.get('t')}")
        print(f"    Meta   : Family=[{fams_str}] | Sites=[{sites_str}] | Sections={len(secs)} | MainFigs={len(main_figs)} | Supp/ED={len(supp_figs)}")
        for idx_s, sec in enumerate(secs, 1):
            fl = sec.get("f") or []
            m_call = [f"Fig.{x}" for x in fl if str(x).isdigit()]
            s_call = [str(x) for x in fl if not str(x).isdigit()]
            r_tags = [roles_meta.get(r, {}).get("name", r) for r in (sec.get("r") or []) if r != "other"]
            for r in (sec.get("r") or []):
                if r != "other":
                    seen_roles[r] += 1
            fig_str = " + ".join(filter(None, [", ".join(m_call), ", ".join(s_call)])) or "(no fig)"
            role_str = f" <{' / '.join(r_tags)}>" if r_tags else ""
            print(f"      H{idx_s}: {sec.get('h', '').strip()}")
            print(f"          -> [{fig_str}]{role_str}")
        # Print concise Main Figure titles if available
        main_titles = [(str(k), figs[str(k)][1]) for k in main_figs if len(figs[str(k)]) > 1 and figs[str(k)][1]]
        if main_titles:
            print("    Main Figure Titles:")
            for fk, ft in main_titles[:7]:
                print(f"      Fig.{fk}: {ft[:130]}")
        print()

    # Show role-specific Main-vs-Supp evidence design rules for relevant roles
    show_roles = list(dict.fromkeys(([role_q] if role_q else []) + list(extra_roles or []) + [r for r, _ in seen_roles.most_common(5)]))[:6]
    if show_roles:
        print("=== ROLE-SPECIFIC MAIN-vs-SUPP EVIDENCE GUIDELINES (from 43-role empirical catalog) ===")
        for rk in show_roles:
            rm = roles_meta.get(rk)
            if not rm:
                continue
            print(f"  - [{rk}] {rm['name']}:")
            print(f"      Main : {rm.get('main', '')}")
            print(f"      Supp : {rm.get('extra', '')}")
        print()


# ---------------------------------------------------------------------------
# 2. `argument` — 6,665-Paper Argumentation Chain Breakdown
# ---------------------------------------------------------------------------

def cmd_argument(
    corpus_dir: pathlib.Path,
    query: str = "",
    journal: Optional[str] = None,
    theme: Optional[str] = None,
    expert_only: bool = False,
    top: int = 5,
) -> None:
    html_path = corpus_dir / FILE_ARGUMENT_DB
    if not html_path.is_file():
        print(f"[ERROR] Missing {FILE_ARGUMENT_DB} in {corpus_dir}")
        sys.exit(2)

    rows = _extract_script_json(html_path, "data")
    themes = _extract_script_json(html_path, "themeNames")
    expert = _extract_script_json(html_path, "expert")

    j_norm, j_exact = _normalize_journal(journal)
    q_terms = _tokenize_query(query)
    th_q = theme.strip().lower() if theme else None

    scored = []
    for r in rows:
        pmid = str(r[0])
        if expert_only and pmid not in expert:
            continue
        if not _journal_matches(str(r[2]), j_norm, j_exact):
            continue
        r_themes = r[14] if len(r) > 14 and isinstance(r[14], dict) else {}
        if th_q and th_q not in r_themes:
            continue

        title_l = str(r[4]).lower()
        snippets_l = " ".join(str(x).lower() for x in (r[9] or [])) if len(r) > 9 else ""
        design_l = " ".join(str(x).lower() for x in (r[11] or [])) if len(r) > 11 else ""
        exp_l = str(expert.get(pmid, "")).lower()

        score = 0.0
        if q_terms:
            for t in q_terms:
                if t in title_l:
                    score += 4.0
                if t in snippets_l or t in design_l:
                    score += 2.0
                if t in exp_l:
                    score += 3.0
            if score == 0.0:
                continue
        else:
            score = 1.0
        if pmid in expert:
            score += 3.0
        if len(r) > 9 and r[9]:
            score += 0.5
        scored.append((score, r))

    scored.sort(key=lambda x: (-x[0], str(x[1][3])), reverse=False)
    # Sort descending by score, then descending by date
    scored.sort(key=lambda x: (x[0], str(x[1][3])), reverse=True)

    print(f"=== PEER ARGUMENTATION BREAKDOWNS (matched {len(scored)} / {len(rows)} papers; showing top {min(top, len(scored))}) ===")
    for rank, (sc, r) in enumerate(scored[:top], 1):
        pmid = str(r[0])
        locs = r[8] if len(r) > 8 and isinstance(r[8], list) else []
        snips = r[9] if len(r) > 9 and isinstance(r[9], list) else []
        lim = r[10] if len(r) > 10 else ""
        design = r[11] if len(r) > 11 and isinstance(r[11], list) else []
        th_map = r[14] if len(r) > 14 and isinstance(r[14], dict) else {}
        th_str = ", ".join(themes.get(k, k) for k in th_map.keys())
        print(f"[{rank}] ({r[2]} {r[3]} | PMID:{pmid} | {r[5]} | Themes:[{th_str}])")
        print(f"    Title : {r[4]}")
        if pmid in expert:
            print(f"    Expert: {expert[pmid]}")
        if design:
            print(f"    Design: {' — '.join(str(x) for x in design if x)}")
        for lc, sn in zip(locs, snips):
            if sn:
                print(f"    [{lc}]: {sn}")
        if lim:
            print(f"    Limits: {lim}")
        print()


# ---------------------------------------------------------------------------
# 3. `corpus` — 2,630,209-Sentence FNV-1a Inverted-Index Writing Corpus Search
# ---------------------------------------------------------------------------

def _fnv1a_bucket(word: str, buckets: int = 128) -> int:
    h = 2166136261
    for ch in word:
        h = ((h ^ ord(ch)) * 16777619) & 0xFFFFFFFF
    return h % buckets


def _decode_shard(path: pathlib.Path):
    s = path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'window\.corpusPart\("[^"]+",\s*\d+,\s*"([^"]+)"\)', s)
    if not m:
        raise ValueError(f"Invalid shard format: {path}")
    return json.loads(gzip.decompress(base64.b64decode(m.group(1))).decode("utf-8"))


def _decode_postings(b64_str: str) -> List[int]:
    if not b64_str:
        return []
    raw = base64.b64decode(b64_str)
    out: List[int] = []
    prev = 0
    shift = 0
    part = 0
    for b in raw:
        part += (b & 127) << shift
        if b & 128:
            shift += 7
        else:
            prev += part
            out.append(prev)
            part = 0
            shift = 0
    return out


def _section_for(counts: Sequence[int], offset: int, sections_str: str) -> str:
    for j, c in enumerate(counts):
        if offset < c:
            return sections_str[j] if j < len(sections_str) else ""
        offset -= c
    return ""


def _locate_sentence(groups: list, index: int) -> Tuple[list, int, str]:
    for g in groups:
        sents = g[6]
        if index < len(sents):
            return g, index, sents[index]
        index -= len(sents)
    raise IndexError("Sentence offset out of range")


def cmd_corpus(
    corpus_dir: pathlib.Path,
    query: str,
    section: Optional[str] = "R",
    journal: Optional[str] = None,
    top: int = 10,
    context: bool = False,
    distinct_paper: bool = True,
    phrase: bool = False,
) -> None:
    html_path = corpus_dir / FILE_WRITING_CORPUS
    data_dir = corpus_dir / DIR_WRITING_DATA
    if not html_path.is_file() or not data_dir.is_dir():
        print(f"[ERROR] Missing {FILE_WRITING_CORPUS} or {DIR_WRITING_DATA}/ in {corpus_dir}")
        sys.exit(2)

    cfg = _extract_script_json(html_path, "config")
    stride = int(cfg["stride"])
    per = int(cfg["per"])
    buckets = int(cfg["buckets"])
    sections_str = str(cfg["sections"])

    meta = _decode_shard(data_dir / "m" / "0.js")
    sec_q = section.strip().upper() if section and section.strip().upper() != "ALL" else None
    j_norm, j_exact = _normalize_journal(journal)

    # Tokenize query words matching index normalization (lowercase ASCII words)
    q_words = [w.lower() for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9_+-]*", query) if len(w) >= 2]
    if not q_words:
        print("[ERROR] Provide at least one English keyword (e.g. --query 'spatial proximity').")
        sys.exit(2)

    # Load inverted index posting lists for each query word & intersect!
    bucket_cache: Dict[int, dict] = {}
    post_sets: List[List[int]] = []
    for w in dict.fromkeys(q_words):
        b = _fnv1a_bucket(w, buckets)
        if b not in bucket_cache:
            bucket_cache[b] = _decode_shard(data_dir / "i" / f"{b}.js")
        ids = _decode_postings(bucket_cache[b].get(w, ""))
        if not ids:
            print(f"[INFO] No sentences contain term {w!r} in the 2.63M-sentence corpus.")
            return
        post_sets.append(ids)

    # Intersect smallest posting list first
    post_sets.sort(key=len)
    cand = set(post_sets[0])
    for ps in post_sets[1:]:
        cand.intersection_update(ps)
        if not cand:
            print(f"[INFO] No sentences match all terms {q_words!r}.")
            return

    # Fast pre-filter by section & journal using in-memory `meta` BEFORE reading any `d/*.js` shard!
    filtered: List[int] = []
    for pid in sorted(cand):
        pi = pid // stride
        off = pid % stride
        if pi >= len(meta):
            continue
        p = meta[pi]
        if not _journal_matches(str(p[3]), j_norm, j_exact):
            continue
        if sec_q:
            s_code = _section_for(p[9], off, sections_str)
            if s_code != sec_q:
                continue
        filtered.append(pid)

    # Prefer recent 2024-2026 flagship papers first
    filtered.sort(key=lambda pid: (-int(meta[pid // stride][4] or 0), pid))

    d_cache: Dict[int, list] = {}
    hits = []
    seen_papers = set()
    phrase_l = query.strip().lower()

    for pid in filtered:
        pi = pid // stride
        if distinct_paper and pi in seen_papers:
            continue
        shard_id = pi // per
        if shard_id not in d_cache:
            d_cache[shard_id] = _decode_shard(data_dir / "d" / f"{shard_id}.js")
        block = d_cache[shard_id][pi % per]
        g, pos, sent = _locate_sentence(block, pid % stride)
        if phrase and phrase_l not in sent.lower():
            continue
        seen_papers.add(pi)
        hits.append((meta[pi], g, pos, sent))
        if len(hits) >= top:
            break

    sec_desc = SEC_LABELS.get(sec_q, "ALL") if sec_q else "ALL"
    print(f"=== LIVE CNS WRITING CORPUS (2,630,209 sentences | query={query!r} | sec={sec_desc} | matched={len(filtered)} -> showing {len(hits)}) ===")
    for idx, (p, g, pos, sent) in enumerate(hits, 1):
        subh = g[1] if len(g) > 1 and g[1] else g[0]
        print(f"[{idx}] {p[3]} ({p[4]}, {p[2]} | PMID:{p[0]}) — [{subh}]")
        if context and pos > 0:
            print(f"    <prev> {g[6][pos - 1]}")
        print(f"    >>>    {sent}")
        if context and pos + 1 < len(g[6]):
            print(f"    <next> {g[6][pos + 1]}")
    print()


# ---------------------------------------------------------------------------
# 4. `learn` — All-in-One "From My Results -> Peer Blueprint + Main/Supp + Live Corpus"
# ---------------------------------------------------------------------------

def cmd_learn(
    corpus_dir: pathlib.Path,
    results_file: Optional[str] = None,
    query: str = "",
    journal: Optional[str] = None,
    family: Optional[str] = None,
    site: Optional[str] = None,
    top: int = 5,
    corpus_top: int = 6,
) -> None:
    inferred_roles: List[str] = []
    if results_file:
        fp = pathlib.Path(results_file)
        if not fp.is_file():
            print(f"[ERROR] Results file not found: {fp}")
            sys.exit(2)
        terms, inferred_roles = _extract_keywords_from_file(fp, max_terms=16)
        merged_q = (query + " " + " ".join(terms)).strip()
        print(f"[AUTO-EXTRACTED from {fp.name}] terms={terms[:10]} | inferred_roles={inferred_roles}\n")
    else:
        merged_q = query.strip()
        for t in _tokenize_query(merged_q):
            if t in ROLE_HINTS:
                inferred_roles.extend(ROLE_HINTS[t])
        inferred_roles = list(dict.fromkeys(inferred_roles))[:5]

    if not merged_q:
        print("[ERROR] Provide either --file <results_notes.md> or --query <keywords>.")
        sys.exit(2)

    # 1. Peer Results progression + Main/Supp figure maps + role guidelines
    cmd_results_plan(
        corpus_dir, query=merged_q, journal=journal, family=family, site=site,
        top=top, extra_roles=inferred_roles,
    )

    # 2. Peer Argumentation breakdowns (Intro Gap -> Design -> Discussion)
    cmd_argument(corpus_dir, query=merged_q, journal=journal, top=min(3, top))

    # 3. Live CNS Results phrasing & transition exemplars using top 2-3 most discriminative terms
    q_toks = [w for w in _tokenize_query(merged_q) if re.match(r"^[a-z0-9][a-z0-9_+-]*$", w)]
    if q_toks:
        # Pair first 2 distinctive terms for sharp live Results context examples
        probe = " ".join(q_toks[:2])
        cmd_corpus(corpus_dir, query=probe, section="R", journal=journal, top=corpus_top, context=True)


def main():
    ap = argparse.ArgumentParser(
        description="Optional live bridge from sci-paper-writing to local tumor-omics HTML/JS indexes."
    )
    ap.add_argument("--corpus-dir", default=None, help="Path to local tumor-omics index folder (or set SCI_WRITING_CORPUS_DIR)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_st = sub.add_parser("status", help="Check whether a local corpus directory and its 3 indexes are configured")

    p_rp = sub.add_parser("results-plan", help="Search 5,667-paper Results subheading chains & Main/Supp figure pairings")
    p_rp.add_argument("--query", default="", help="Keywords (English or Chinese)")
    p_rp.add_argument("--journal", default=None, help="Filter by journal (e.g. nature, nat_commun, cancer_cell)")
    p_rp.add_argument("--family", default=None, help="Filter by study family (e.g. spatial, mechanism, response, atlas, clinical)")
    p_rp.add_argument("--site", default=None, help="Filter by cancer site (e.g. 肺癌, 乳腺癌, 膀胱癌)")
    p_rp.add_argument("--role", default=None, help="Filter by Results functional role (e.g. exclude, combo, neighbor, predict)")
    p_rp.add_argument("--top", type=int, default=5)

    p_arg = sub.add_parser("argument", help="Search 6,665-paper Intro-Gap -> Results -> Discussion breakdowns")
    p_arg.add_argument("--query", default="")
    p_arg.add_argument("--journal", default=None)
    p_arg.add_argument("--theme", default=None, help="space|immune|within|ancestry|proteo|early")
    p_arg.add_argument("--expert-only", action="store_true")
    p_arg.add_argument("--top", type=int, default=5)

    p_cor = sub.add_parser("corpus", help="Search 2,630,209 real published CNS sentences via FNV-1a inverted index")
    p_cor.add_argument("--query", required=True, help="English keywords or phrase")
    p_cor.add_argument("--section", default="R", help="T|A|I|R|D|M|F|ALL (default: R)")
    p_cor.add_argument("--journal", default=None)
    p_cor.add_argument("--top", type=int, default=10)
    p_cor.add_argument("--context", action="store_true", help="Show preceding and following sentence for transition study")
    p_cor.add_argument("--phrase", action="store_true", help="Require exact substring phrase match")
    p_cor.add_argument("--allow-same-paper", action="store_true")

    p_lrn = sub.add_parser("learn", help="All-in-one: Results notes -> Peer Blueprint + Main/Supp Plan + Live Corpus")
    p_lrn.add_argument("--file", default=None, help="Path to user's results notes (.md/.txt)")
    p_lrn.add_argument("--query", default="", help="Keywords describing existing results")
    p_lrn.add_argument("--journal", default=None)
    p_lrn.add_argument("--family", default=None)
    p_lrn.add_argument("--site", default=None)
    p_lrn.add_argument("--top", type=int, default=5)
    p_lrn.add_argument("--corpus-top", type=int, default=6)

    args = ap.parse_args()
    cdir = resolve_corpus_dir(args.corpus_dir)
    if cdir is None:
        print(
            "[INFO] No local corpus directory configured.\n"
            "       Pass `--corpus-dir <path>`, set env `SCI_WRITING_CORPUS_DIR`, or write the path to `.local_corpus_dir`.\n"
            "       Without a local corpus, `sci-paper-writing` works standalone using its built-in distilled references/."
        )
        sys.exit(0)

    if args.cmd == "status":
        avail = {
            "results-plan": (cdir / FILE_RESULTS_CATALOG).is_file(),
            "argument": (cdir / FILE_ARGUMENT_DB).is_file(),
            "corpus": (cdir / FILE_WRITING_CORPUS).is_file() and (cdir / DIR_WRITING_DATA / "m" / "0.js").is_file(),
        }
        print(f"[OK] Local corpus configured: {cdir}")
        for k, ok in avail.items():
            print(f"  - {k:14s}: {'READY' if ok else 'MISSING'}")
        sys.exit(0)

    if args.cmd == "results-plan":
        cmd_results_plan(cdir, query=args.query, journal=args.journal, family=args.family, site=args.site, role=args.role, top=args.top)
    elif args.cmd == "argument":
        cmd_argument(cdir, query=args.query, journal=args.journal, theme=args.theme, expert_only=args.expert_only, top=args.top)
    elif args.cmd == "corpus":
        cmd_corpus(
            cdir, query=args.query, section=args.section, journal=args.journal,
            top=args.top, context=args.context, distinct_paper=not args.allow_same_paper, phrase=args.phrase,
        )
    elif args.cmd == "learn":
        cmd_learn(
            cdir, results_file=args.file, query=args.query, journal=args.journal,
            family=args.family, site=args.site, top=args.top, corpus_top=args.corpus_top,
        )


if __name__ == "__main__":
    main()
