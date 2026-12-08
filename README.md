# Convergent Archetype Framework (CAF)

## A Multi-System Symbolic Convergence Theory

Author: Kevin Mahan  
Location: Las Vegas, Nevada  
Contact: repos@khalisti.ai  

---

## Version

CAF v1.0.0  
Initial Theoretical Release

Release Date: 2026  

---

## Overview

Convergent Archetype Framework (CAF) is a theoretical meta-model designed to aggregate multiple symbolic classification systems into a unified structure for compatibility and trait convergence analysis.

The v1.0 framework is theoretical; temporal.py provides an initial executable temporal aggregation prototype.

It defines:

- Structured scoring logic  
- Cross-system weighting theory  
- Trait convergence methodology  
- Normalized vs non-normalized modeling approaches  
- Confidence calibration based on data completeness  

CAF is intended as a guiding architecture for researchers, model builders, and system designers developing compatibility systems or symbolic convergence engines.

---

## What does CAF do?

In plain language, CAF compares the traits and compatibility ratings assigned by different symbolic traditions. It puts their scores on a common scale and measures where they agree or disagree. Its temporal extension also examines how supplied daily scores vary over time, allowing researchers to compare patterns across archetypes and categories.

The goal is to make these comparisons transparent, repeatable and testable, rather than relying on isolated interpretations. Symbolic agreement is not proof of real-world compatibility or future events.

## Repository guide

| File | Purpose |
| --- | --- |
| `README.md` | Project overview, current capabilities and roadmap. |
| `ALGORITHMIC_SPECIFICATION.md` | Mathematical scoring rules, normalization and compatibility tiers. |
| `TRAIT_MAPPING_STANDARD.md` | Common trait categories for comparing different symbolic systems. |
| `WEIGHTING_PHILOSOPHY.md` | Principles for assigning relative influence to each system. |
| `WHITEPAPER.md` | Theoretical rationale and research context. |
| `temporal.py` | Executable prototype that combines supplied daily scores and calculates distributions, quartiles, missing days and favorable streaks. |
| `test_temporal.py` | Automated regression tests for aggregation, validation and numerical stability. |
| `.github/workflows/tests.yml` | Runs the regression suite on Python 3.11, 3.12 and 3.13. |
| `LICENSE` | MIT license. |

## Quick start

Python 3.11 or later; no third-party dependencies for the current prototype.

```sh
python -m unittest discover -v
python temporal.py input.csv
```

Example input CSV (illustrative scores, not actual forecasts):

```csv
date,archetype,category,domain,score,weight
2026-01-01,Virgo,romantic,western,0.6,1
2026-01-01,Virgo,romantic,vedic,0.2,1
```

The program returns JSON summaries of supplied scores. It does not yet generate planetary positions or symbolic scores itself.

## Implementation status

The temporal aggregation prototype and its five regression tests are implemented; the corrected suite passed on Python 3.11, 3.12 and 3.13. Full domain coverage, cross-archetype comparisons, versioned rule execution, ephemeris integration and century-scale pipeline verification remain planned. The original compatibility framework remains a theoretical specification.

---

# Systems Included (v1.0)

- Western Astrology  
- Vedic Astrology (Jyotish)  
- Chinese Zodiac  
- Numerology  
- Mayan Tzolkin  
- Celtic Tree System  
- Native Totem Systems  
- Egyptian Archetypes  

Systems are separate classifiers, not necessarily statistically independent.

---

# Core Theoretical Components

## 1. Domain Independence Principle

Each symbolic system is modeled separately; shared inputs and statistical dependence must be considered.  
No domain is assumed superior.

Each produces:

- Compatibility score  
- Trait mapping  
- Confidence factor  

---

## 2. Normalized Convergence Model

Used when:

- Data completeness varies  
- Domains differ in structural resolution  

Conceptual Formula:

FinalScore =  
Sum(DomainScore × DomainWeight) /  
Sum(ActiveDomainWeights)

---

## 3. Non-Normalized Structural Model

Used when:

- Full data is present  
- Domain confidence is high  

Conceptual Formula:

FinalRawScore =  
Sum(DomainScore × DomainWeight)

---

## 4. Multi-System Alignment Theory (MSA)

If multiple systems attribute the same trait, symbolic agreement increases; correlated systems do not constitute independent evidence.

TraitStrength =  
SupportingSystems / ActiveSystems

Agreement across systems increases structural reinforcement.

---

# Confidence Model

Confidence depends on:

- Number of active systems  
- Completeness of birth data  
- Resolution depth (Moon, Nakshatra, etc.)  

Compatibility Strength and Confidence Strength are calculated separately.

---

# Changelog

## v1.0.0 — Initial Theoretical Specification

- Defined multi-domain symbolic aggregation structure  
- Established normalized and non-normalized models  
- Formalized Multi-System Alignment Theory (MSA)  
- Defined unified meta-trait categories  
- Implemented domain independence principle  
- Established compatibility tier structure  
- Created reproducible framework for expansion  

---

# Roadmap

## v1.1.0 — Literature Refinement Phase

Planned improvements based on structured analysis of authoritative texts, including:

- Western Astrology refinement (Woolfolk, Goodman-style structural comparisons)  
- Vedic compatibility expansion (Ashtakoota depth, Nakshatra resolution)  
- Chinese Zodiac matrix enhancement (traditional elemental cycle reinforcement)  
- Numerology pair reinforcement based on classical interpretations  
- Mayan glyph interaction refinement  
- Celtic and Native system archetype refinement  
- Egyptian decan mythological alignment calibration  

This phase will improve:

- Pairwise compatibility matrices  
- Trait mapping granularity  
- Weight calibration logic  
- Conflict zone resolution  

---

## v1.2.0 — Temporal Convergence Analysis (Proposed)

Extend CAF with a time-indexed symbolic scoring layer without replacing the existing compatibility model.

- Define reproducible daily domain scores by archetype and outcome category (romantic, sexual, financial, professional).
- Record ephemeris source, time standard, calendar conventions, rule version, aspect tolerances and weights.
- Normalize signed scores to a common scale, with missing domains excluded and coverage reported separately.
- Distinguish static archetype traits from dynamic temporal inputs; do not fabricate temporal rules for systems without them.
- Account for shared inputs and correlated domains, particularly Western and Vedic astrology; agreement is not necessarily independent evidence.
- Compute a 100-year baseline of means, quantiles, variance, favorable-day frequency, streak duration and cross-archetype disparities using identical sampling and thresholds.
- Test sensitivity to weighting, thresholds, calendar boundaries and correlated inputs.
- Keep symbolic favorability distinct from observed outcome probability. Empirical validation requires consented outcome data, preregistered hypotheses, controls, held-out evaluation and correction for multiple comparisons.

Conceptual temporal score:

TCA(a, c, t) = Sum(w_d × s_d(a, c, t)) / Sum(w_d)

where a is archetype, c is outcome category, t is time, and d ranges over eligible active domains. Scores s_d are bounded to [-1, 1]; nonnegative weights w_d are versioned and adjusted for shared information. Return unavailable if total active weight is zero. Report coverage and rule sensitivity alongside scores; neither constitutes predictive confidence.

This is a proposed theoretical extension with a partial aggregation prototype, not a complete engine or validated forecast.

---

## v2.0.0 — Convergence Optimization Phase

- Cross-text consensus weighting
- Empirical feedback calibration (if datasets available)
- Structural conflict detection layer
- Confidence decay modeling
- Trait clustering analysis

---

# Attribution

Convergent Archetype Framework (CAF)  
Created by Kevin Mahan  
Las Vegas, Nevada  
repos@khalisti.ai  

---

# Disclaimer

CAF aggregates symbolic classification systems.

It does not claim empirical scientific validation.

It is a structured theoretical convergence model designed for reproducible symbolic analysis and future refinement.

---
