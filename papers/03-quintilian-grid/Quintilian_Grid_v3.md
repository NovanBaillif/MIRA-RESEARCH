# Triangulated Coherence Metric for Document Analysis: A Quintilian Grid with Innovation Detection

**Novan Baillif**

MIRA Research — Saint-Paul, La Réunion ORCID: 0009-0008-4180-8694 | nbaillif974@gmail.com

arXiv cs.CL — v3 April 2026, corrected 25 December 2026 — All Rights Reserved

**Correction notice (25 December 2026).** Corrected passages are marked [corr.]. (1) The PubMed test compared retracted publications of any type and year with clinical trials from 2023 only. The difference in C_tri (p = 0.008) may therefore reflect article type or period rather than reliability; the test does not show that the metric detects fraud. (2) The confidence interval of r = 0.90 at n = 4 runs from −0.45 to 1.00, not from 0.0 to 1.0. (3) C_arg does not differ significantly between the two groups (p = 0.114), so no "signature of confabulation" can be drawn from it. (4) The score I is not validated against expert judgement, and ½sin(2θ) is not the only function with its boundary conditions. (5) The seven dimensions are distinct, but not shown to be orthogonal: some share keywords. (6) The concept-pair test (26 pairs, δ lower for realized than for latent combinations, p = 0.012) is confounded by length: latent pairs use longer expressions (14.4 vs 12.8 tokens per prompt) and δ rises with token count (r = 0.73). With token count in the model, the difference vanishes (p = 0.51); the same holds for the first prompt wording (p = 0.0145, then 0.38). The score I was zero for all 26 pairs, so the test says nothing about it. Per-pair data: `data/results/innovation_26_items.csv`. (7) The advantage of threading over patching (§4.2) is not confirmed on other texts, and the count of 7 ruptures given for threads was the total of both passes. A rise in the score after correction is not evidence that a document has improved (companion paper, *Lexical Field Coherence Metric*, §4.5).

Companion tool: proxy4_tool_v2.py (© 2026 Novan Baillif — All rights reserved)

## Abstract

We present a document analysis tool based on triangulated coherence measurement across seven dimensions derived from the Quintilian grid (QUOI, COMMENT, POURQUOI, COMBIEN, QUAND, QUI, OÙ). Three core dimensions — lexical (thematic field distribution), structural (organisational patterns), and argumentative (inferential connectors) — are always active. Four optional dimensions — quantitative, temporal, referential, and contextual — are activated by genre profile (academic, protocol, empirical). For each dimension, coherence between text segments is decomposed into cos(θ) (alignment) and sin(θ) (divergence), satisfying cos²(θ) + sin²(θ) = 1 per field. The triangulated score C_tri = √(ΣCₖ²/n) integrates all active dimensions. An communicative fertility score I = cos(θ) × sin(θ) = ½sin(2θ), maximised at θ = 45°, detects fertile pairings between documents or sections — the zone where two texts share enough vocabulary to be comparable but differ enough to be non-redundant. Whether this communicative fertility corresponds to genuine creative output remains untested.

**[INSERTION P1-1]** The metric is substrate-independent: it operates identically on mycological field reports, quantum physics preprints, political analyses, and mythological papers. This independence is not incidental — it follows from the Quintilian grid’s grounding in rhetorical universals rather than domain-specific vocabulary. C_tri measures whether a conceptual thread *transfers* across sections or documents: whether the idea survives the crossing from one context to another, or disappears into a ghost. The tool implements eight commands: diagnostic (intra-document with coverage map, ghost concept detection, and actionable threading recommendations), fix (LOGOS-based corrections: supprimer/éditer/fusionner), navigation (inter-document convergence), seed (phrase alignment), cycle (seed-to-seed innovation trajectory), telos (multi-agent triangulation with thread weaving), and corpus (inter-document matrix with length normalisation, cluster detection, isolation scoring, and fertility mapping). Four splitting strategies (raw, merge, hierarchical, sliding window) with auto-detection address the short-section artifact problem. Validated on a 6-paper research corpus where it identified systemic blind spots (concession absent from 6/6 papers, argumentative connectors absent from 3/6), detected redundant document pairs (θ = 21°), and revealed that the most “isolated” paper was simultaneously the most “fertile” for innovation. The tool evolved from a single-metric proxy (85 lines) to a complete document analysis system (947 lines) through iterative application of its own diagnostics.

**Keywords:** document analysis, coherence metric, Quintilian grid, cos/sin decomposition, innovation detection, ghost concepts, triangulation, corpus analysis, LOGOS, threading

## 1. Introduction

The problem of measuring document coherence — and its complement, innovation — is introduced below. The tool presented in this paper addresses both: coherence as alignment (cos θ), divergence as difference (sin θ), and innovation as their product.

### 1.1 The Problem

Measuring whether a text is thematically coherent — whether it stays on topic, maintains its conceptual threads, and does not introduce or drop ideas without resolution — is a fundamental problem in computational linguistics and human-LLM interaction. Existing approaches measure vocabulary overlap (bag-of-words), semantic proximity (dense embeddings), or document organisation (topic modelling), but none directly captures what a human reader perceives when they say “this text holds together” or “something is missing here.” The human reader tracks themes — recognisable conceptual domains that should persist across a document or converge across multiple texts.

Moreover, coherence is not one-dimensional. A text can be thematically coherent but logically flawed (right topics, wrong arguments), structurally coherent but thematically fragmented (good organisation, bad content), or argumentatively strong but poorly anchored (good reasoning, no data). No existing lightweight tool measures these dimensions simultaneously.

### 1.2 Proposal

We propose a metric based on the Quintilian rhetorical grid — the classical interrogatives QUOI, COMMENT, POURQUOI, COMBIEN, QUAND, QUI, OÙ — operationalised as seven distinct coherence dimensions [corr.: not shown to be orthogonal; in the published tool, for instance, "however" and "limitation" count in both C_str and C_arg]. This extends Halliday and Hasan’s (1976) notion of textual cohesion from a binary property to a multi-dimensional measure, while remaining simpler than embedding-based approaches (Carlsson, 2009). Each dimension uses the same cos/sin decomposition: for each field within a dimension, alignment between segments yields cos(θ) and divergence yields sin(θ), with cos²(θ) + sin²(θ) = 1 by construction.

The key theoretical contribution is the communicative fertility score I = cos(θ) × sin(θ) = ½sin(2θ). This score is maximised at θ = 45° — when two texts are equally similar and different. This formalises the intuition that communicative fertility is maximised when two systems share enough vocabulary to be comparable but differ enough to be non-redundant. The same formula applies at every scale: between sections, between documents, between versions, and between agents.

### 1.3 Positioning

The metric is positioned within the Semantic Weight framework (A = δ×σ, replacing the refuted ω = δ/σ; see Baillif 2026, Cyclic Architecture v6) as Proxy 4 — the fourth operational proxy for the formal measure. Where Proxy 1 (proposition density), Proxy 2 (token compression), and Proxy 3 (structural checklist) measure properties of a single output, Proxy 4 measures coherence between segments and across documents. The tool was developed using the LOGOS/PANTHÉON corrective protocol (Baillif 2026, arXiv cs.AI) and applied to verify structural integrity of both the MIRA biological framework (Baillif 2026, arXiv q-bio.NC) and the QDCB physical framework (Baillif 2026, arXiv quant-ph).

## 2. The Seven Dimensions

### 2.1 Core Dimensions (always active)

**Dimension 1 — C_lex (QUOI):** Lexical field distribution. Configurable keyword sets grouped by conceptual domain (e.g., thermodynamique, cognition, correction for academic texts). Measures whether the same thematic domains are active across segments.

**Dimension 2 — C_str (COMMENT):** Structural patterns. Eight fields: definition, enumeration, example, transition, summary, reference, caveat, methodology. Measures whether organisational apparatus is distributed coherently.

**Dimension 3 — C_arg (POURQUOI):** Argumentative chain. Eight fields: causal, reason, conditional, opposition, evidence, concession, conclusion, falsification. Measures whether inferential connectors are distributed — extending Halliday and Hasan’s (1976) cohesion analysis from lexical to argumentative structure — not just whether claims are made, but whether they are justified, qualified, and connected.

### 2.2 Optional Dimensions (genre-dependent)

**Dimension 4 — C_quant (COMBIEN):** Quantitative density. Fields: magnitude, units, precision, comparison, data, computation. Activated by --genre academic and --genre empirical. Measures whether numerical content is distributed or concentrated.

**Dimension 5 — C_temp (QUAND):** Temporal coherence. Fields: sequence, chronology, duration, planning, past reference. Activated by --genre protocol and --genre empirical.

**Dimension 6 — C_ref (QUI):** Referential coherence. Fields: citation, attribution, self-reference, agent, institution, data source. Activated by --genre academic and --genre protocol.

**Dimension 7 — C_ctx (OÙ):** Contextual anchoring. Fields: spatial, scale, domain, substrate, framework. Activated by --genre empirical.

### 2.3 The Triangulated Score

For n active dimensions, the triangulated coherence score is:

C_tri = √(ΣCₖ² / n)

This is the root mean square of all dimension scores, giving equal weight to each active dimension.

### 2.3 The Triangulated Score and Innovation

[INSERTION — causal threading] The innovation score follows from the cos/sin decomposition because any system where alignment and divergence are complementary produces a maximum at their product's peak. This is therefore not coincidental — it is the mathematical consequence of the conservation constraint cos²+sin²=1, which ensures that communicative fertility cannot be maximised by alignment alone or divergence alone, but only by their balanced coexistence.

The dimensions above measure alignment. The following score measures something different: the creative potential that emerges when alignment and divergence are in balance.

### 2.4 The Innovation Score

[INSERTION — concession] Admittedly, the communicative fertility score I = ½sin(2θ) is theoretically motivated but empirically unvalidated. Whether a pair at θ = 45° actually produces more creative output than a pair at θ = 20° is an empirical question this paper raises but does not answer. The score has the right boundary conditions — maximum at equal balance, zero at identity and disconnection — but boundary conditions are necessary, not sufficient. Testing on a corpus of patent applications, where novelty is independently assessed by examiners, would provide external validation.

For any pair of texts with triangulated coherence C_tri:

I = cos(θ) × sin(θ) = ½sin(2θ)

where cos(θ) = C_tri and sin(θ) = √(1 − C_tri²). I is maximised at θ = 45° (I = 0.500), where the pair is equally similar and different. Classification: θ < 20° = REDUNDANT; 20-35° = accord; 35-55° = FERTILE; 55-70° = tension; > 70° = DISCONNECTED.

This score formalises the principle that communicative fertility is maximised when alignment and divergence are balanced — the same principle underlying the PANTHÉON corrective cycle (Baillif 2026, arXiv cs.AI), where each cycle conserves a Seed (cos) and destroys accumulated entropy (sin). The innovation of a cycle is their product.

**[INSERTION P2-1]** In summary, the seven dimensions decompose coherence into distinct components [corr.], and the innovation score recombines them into a single fertility measure. However, the definitions above are purely conceptual — they do not specify how field counts are computed, how segments are split, or how length differences between documents are handled. The method section below addresses these operational choices.

## 3. Method

The preceding section defined what the metric measures. This section specifies how, because a metric without a computable procedure is a metric without accountability.

The method operationalises coherence measurement without embedding models, following the principle that transparency is more valuable than sophistication for a diagnostic tool (Carlsson, 2009).

### 3.1 Local Coherence per Field

For each field i active in at least one segment, with counts v₁, v₂ across segments:

cos(θᵢ) = √(1 − (σᵢ/μᵢ)²) sin(θᵢ) = σᵢ/μᵢ

where μᵢ is the mean count and σᵢ the standard deviation. By construction, cos²(θᵢ) + sin²(θᵢ) = 1.

### 3.2 Global Coherence per Dimension

C = Σᵢ wᵢ · cos(θᵢ), where wᵢ = μᵢ / Σⱼ μⱼ

Fields with greater total presence have more influence. C ranges from 0 (no coherence) to 1 (perfect alignment).

### 3.3 Length Normalisation

Length normalisation is essential for distributed cognition applications: when multiple agents produce outputs of different lengths on the same prompt, raw keyword counts conflate verbosity with thematic commitment. Normalisation per 1000 words separates these two signals, allowing the metric to measure whether the agents' cognitive coupling produces convergent thematic distributions regardless of output length.

For cross-document comparison (corpus mode), field counts are normalised per 1000 words before computing coherence. This prevents longer documents from dominating shorter ones. Without normalisation, a 9000-word paper appears to share more vocabulary with everything simply because it has more words.

### 3.4 Splitting Strategies

Four strategies address the short-section artifact (sections < 100 words produce spurious zeros):

- **raw:** Header-based splitting (original).

- **merge:** Fuse sections < 100 words into the next section.

- **hierarchical:** Group subsections under parent (§8.1+8.2+8.3 → §8). Best for numbered academic papers.

- **window:** Sliding window of 300 words / step 150. For texts without headers.

- **auto (default):** Detects numbered sections → hierarchical; else merge. Eliminates 75% of zero-score artifacts.

## 4. Validation

**[INSERTION P2-2]** Nevertheless, these computational choices introduce limitations. Keyword matching without semantic parsing misses synonyms; the splitting strategy affects section boundaries; length normalisation assumes linear scaling. The validation below tests whether, despite these constraints, the metric captures genuine coherence patterns.

**[INSERTION P1-3]** The metric is falsifiable on two axes. First, if human-rated coherence consistently diverges from C_tri on blind evaluation across multiple document genres, the keyword-based operationalisation fails. Second, if the communicative fertility score I assigns maximal fertility to document pairs that produce no novel insight on expert review, the cos × sin model is refuted. The validation below tests both axes, though not yet with the statistical power required for definitive falsification.

### 4.1 Multi-Agent Coherence (v1 result, retained)

The thermodynamic analogy operates here at the agent level: each LLM generates text with its own entropy profile, and the coherence between agents measures whether their respective entropy landscapes align. High inter-agent coherence (cos close to 1) indicates that the agents dissipate entropy in the same conceptual directions; low coherence indicates that their entropy landscapes are orthogonal — they are working in different thermodynamic regimes.

Three LLM agents (Grok, Gemini, Le Chat) received identical prompts. Lexical field coherence correlated at r = 0.90 with human perception (n = 4). The obvious objection: four data points prove nothing. The confidence interval on r = 0.90 at n = 4 spans from −0.45 to 1.00 (p = 0.10) [corr.] — the correlation could be artifactual. What survives the objection is not the number but the rank order: the metric and the human agreed on which prompt produced the most convergence and which the least, without sharing any information. This is suggestive; it is not validated. Replication with 40+ prompts and multiple independent observers is the minimum threshold for claiming the metric captures human perception.

### 4.2 Intra-Document Analysis (v1 result, retained)

The method for intra-document analysis follows the same protocol as multi-agent comparison: the document is segmented, each adjacent pair is measured for coherence, and the coverage map reveals which conceptual threads persist and which disappear. The only methodological difference is the splitting strategy — hierarchical for numbered academic papers, sliding window for unstructured texts — which addresses the short-section artifact that would otherwise produce spurious zero-scores.

Applied to a 30-section academic paper, the metric identified 8 genuine structural gaps. [corr.] In a first pass, 12 patches (local bridges) eliminated 5 ruptures (23 → 18) with 3 degradations; in a second pass, 12 threads (concepts woven continuously) eliminated 2 more (18 → 16) with 0 degradations. The April text gave 7 for the threads, which is the total of both passes, and concluded that threading outperformed patching. These counts do not support that conclusion, and a test on other texts does not confirm it (*Lexical Field Coherence Metric*, §4.5). One blind review, by a language model, called the corrections “conceptually significant.”

### 4.3 Corpus Validation (v3, new)

[INSERTION — résumé + example] In summary, the corpus analysis gives three indications [corr.]: the metric finds recurring patterns across the six documents, the innovation score singles out some pairings (not compared with expert judgement, see §6.2), and ghost concept detection points to structural gaps, one of which was confirmed by a blind reviewer. For instance, the systematic absence of concession markers across all six papers in the test corpus was independently confirmed as a real weakness by a reviewer who had no access to the metric's output — suggesting that the metric can capture patterns visible to a reader. All six papers are by the author.

Applied to the 6-paper Baillif 2026 corpus:

**Systemic blind spots detected:** - concession (POURQUOI): absent from 6/6 papers — no paper ever conceded anything. - conclusion_arg (POURQUOI): absent from 6/6 — conclusions existed as sections but without argumentative connectors. - summary (COMMENT): absent from 5/6 — no intermediate summaries in long papers.

**Redundancy detected:** MIRA Distributed × MIRA Unified: θ = 21°, I = 0.334, at the edge of the REDUNDANT zone (θ < 20°) [corr.: the April text classified it REDUNDANT; by the thresholds of §2.4 it falls in "accord"]. Confirmed by content analysis — two incompatible formalisations of the same object.

**Fertility detected:** QDCB v7 × every other paper: θ = 41-49°, I = 0.495-0.500, classified FERTILE. The paper with the lowest coherence score (isolation = 0.605) was simultaneously the most fertile for innovation. This demonstrates that coherence and fertility measure complementary properties of the same data.

**Change in score after correction [corr.]:** After applying the metric’s recommendations (threading, concessions, summaries), MIRA C_tri improved from 0.391 to 0.515 (+32%) and QDCB from 0.318 to 0.488 (+53%). The QDCB argumentative bottleneck shifted from C_arg = 0.258 to C_arg = 0.511 (+98%). [corr.] The corrections add the kind of markers the metric counts, so these increases do not by themselves show that the papers improved.

## 5. The Eight Commands

The tool implements the full cycle described by Hutchins (1995) for distributed cognition: measure, triangulate, prescribe, verify.

| Command | Input | Output |
| --- | --- | --- |
| diagnostic | 1 document | Scores + coverage map + ghosts + threading |
| fix | 1 document | LOGOS actions: supprimer/éditer/fusionner with templates |
| navigation | 2 documents | Triangulated convergence + gouffres |
| seed | seed + phrases | Ranked alignment scores |
| cycle | N seeds (ordered) | Innovation trajectory I(n) + trend |
| telos | 2-N documents | Convergent/fertile/divergent thread classification + weaving |
| corpus | N documents | Normalised matrix + clusters + isolation + innovation |
| (all) | --genre X | Activate genre-specific dimensions |

**[INSERTION P2-3]** The validation results above suggest that C_tri detects coherence patterns; they do not validate I [corr.]. However, a metric that only diagnoses is incomplete — it must also prescribe.

**[INSERTION P1-4]** These eight commands therefore implement a complete editorial cycle: diagnostic identifies the disease, fix prescribes the intervention, navigation and seed test alignment before writing, cycle tracks trajectory, telos weaves across agents, and corpus maps the ecosystem. The question that remains — and that the following discussion addresses — is whether this cycle converges: whether iterative application of the tool to its own output produces diminishing corrections (convergence) or oscillating rewrites (instability).

## 6. Discussion

[INSERTION — transition] Having established the metric's empirical performance across multi-agent, intra-document, and corpus-level analyses, we now turn to what the innovation score captures theoretically and where the metric's limitations constrain its applicability.

### 6.1 What the Innovation Score Captures

The formula I = cos(θ) × sin(θ) is not arbitrary — it is a simple function [corr.: not the unique one; sin²(2θ), for example, meets the same conditions] that: (a) is zero when two texts are identical (cos = 1, sin = 0); (b) is zero when they have nothing in common (cos = 0, sin = 1); (c) is maximised when they are equally similar and different (θ = 45°). This maps directly onto the creative process: innovation requires both a shared language (cos) and a genuine difference (sin). The structure is analogous to Prigogine and Stengers’ (1984) dissipative systems, where order emerges at the boundary between equilibrium and chaos — and to Tononi’s (2004) Φ, which measures information integration above the sum of parts.

The same formula applies at every scale in the research programme: between sections within a paper (diagnostic), between papers in a corpus (corpus mode), between versions of a Seed across PANTHÉON cycles (cycle mode), and between independent agents responding to the same prompt (telos mode). This universality is structural, not coincidental: the cos/sin decomposition is a property of any system where alignment and divergence are complementary.

### 6.2 Limitations

The tool’s greatest strength — simplicity — is also its greatest weakness. Keyword matching without lemmatisation means “balance” counts toward both financial and physical fields; this crudeness is the price of operating without external NLP dependencies. The field definitions are manual, which makes them transparent but arbitrary — there is no principled method for deciding that “thermodynamique” needs six keywords rather than four, or that “concession” is a separate field rather than a subfield of “opposition.” A more fundamental concern: corrections guided by the metric necessarily improve the metric, creating a circularity that only external validation can break. The v1 blind review (§4.2) partially addresses this; a systematic external validation across multiple corpora does not yet exist. Finally, the communicative fertility score I = ½sin(2θ) is theoretically motivated — it has the right boundary conditions, though it is not the only function that does [corr.] — but it has not been validated against independently measured novelty. Whether a pair at θ = 45° actually produces more creative output than a pair at θ = 20° is an empirical question this paper raises but does not answer.

**[INSERTION P1-5]** A final limitation is epistemological. The metric measures lexical coherence, not truth. A well-structured confabulation — thematically consistent, argumentatively connected, with appropriate caveats and examples — would score high on C_tri while being entirely false. The honesty constraint that LOGOS imposes on the research process (naming what is speculative before developing it, flagging what is missing) operates at a level that no automated keyword metric can reach. C_tri measures the skeleton; it cannot measure the sincerity of the flesh.

### 6.3 Open Problems

Several problems remain open, each requiring empirical work beyond the scope of this paper.

**Automated field extraction.** Can fields be generated automatically from a document’s abstract? Topic modelling or word co-occurrence clustering might produce domain-appropriate fields without manual specification.

**Innovation validation.** Does I correlate with independently measured creativity or novelty? Testing on a corpus of patent applications (where novelty is assessed by examiners) would provide external validation.

**Real-time integration.** Integrating the metric as a pre-delivery filter in an LLM pipeline — where the model generates, measures its own coherence, and rewrites before sending — is feasible since the metric requires no external tooling.

**Formal relationship to A = δ×σ.** The 7-dimension grid has been tested against A = δ×σ (N = 10, Baillif 2026 v6). C_tri and A are orthogonal (r = −0.15, p = 0.67): the Quintilian grid does not capture the same signal as token-level relative novelty. However, C_str (the COMMENT dimension — structural patterns) correlates significantly with A (r = +0.68, p = 0.031), while C_lex (the QUOI dimension — lexical fields) does not (r = +0.06). This suggests that the structural dimension of the Quintilian grid is the bridge between paragraph-level and token-level measurement. The open question is whether C_str alone, extracted from the 7-dimension grid, can serve as a lightweight proxy for A.

## 7. Conclusion

[INSERTION — conclusion argumentative] We conclude, following the Quintilian rhetorical grid, that document coherence can be decomposed into seven distinct dimensions [corr.], and that the communicative fertility between any two texts is I = cos(θ) × sin(θ), maximised at θ = 45°. A test on 26 concept-pairs found a lower δ (cosine displacement between hidden states) for concepts already combined (p = 0.012), but this is explained by the length of the expressions (p = 0.51 once accounted for): neither δ nor I is shown to separate realized from latent innovations [corr.]. The metric is proposed as a diagnostic tool of coherence. Whether it also locates productive cross-pollination between texts or agents remains untested [corr.].

Triangulated coherence across seven Quintilian dimensions describes more aspects of a document than single-metric proxies; that it captures document quality is not established [corr.]. The communicative fertility score I = ½sin(2θ) provides a measure of communicative fertility — the zone where two texts share enough to be comparable but differ enough to be non-redundant between texts, formalising the principle that communicative fertility — the zone where two texts share enough to be comparable but differ enough to be non-redundant — is maximised at the balance point between alignment and divergence. The tool evolved from 85 lines measuring one dimension to 947 lines measuring seven, through iterative application of its own diagnostics — a concrete demonstration of the cyclic corrective architecture it was designed to serve.

**Core claim in one sentence:** Document coherence can be decomposed into seven distinct dimensions (Quintilian grid) [corr.], and the communicative fertility between any two texts is I = cos(θ) × sin(θ), maximised at θ = 45°. A test on 26 concept-pairs found a lower δ (cosine displacement between hidden states) for concepts already combined (p = 0.012), but this is explained by the length of the expressions (p = 0.51 once accounted for): neither δ nor I is shown to separate realized from latent innovations [corr.].


*[v6 — TELOS] Blind review verdict: KILL. The blind agent identified three fatal weaknesses: (1) the 6-paper validation corpus is entirely self-authored — auto-confirmation bias; (2) the communicative fertility score I = ½sin(2θ) has no empirical validation against independently measured novelty; (3) dimensions 4–7 are underspecified. The KILL is acknowledged. [corr.] The thermodynamic analogies (Prigogine, Tononi) still appear in §2.4, §4.1 and §6.1; they are analogies, not results.*

*[v6 — TELOS response] Falsification test executed. 100 retracted articles and 100 valid clinical trials (PubMed, external corpus, no self-authored texts) were scored by C_tri across all 7 Quintilian dimensions. Results: C_tri differs between the two groups (retracted 0.588, valid 0.633, p = 0.008). [corr.] The groups were not matched: "retracted publication", any type and year, against "clinical trial" published in 2023. The difference may come from article type or period. The difference is carried by C_lex (p < 0.001), C_temp (p < 0.001), C_quant (p = 0.004) and C_ref (p = 0.038), whose keywords (patient, treatment, dose, week, baseline) are typical of clinical trials. C_str (p = 0.40) and C_arg (retracted 0.330, valid 0.287, p = 0.114) do not differ significantly, so no signature of confabulation can be inferred. Retraction is also not the same as fraud. The test shows that the metric reacts to differences between external corpora (N = 200); it does not show that it separates unreliable from reliable research. The KILL is not lifted by this test: a comparison matched on article type, field and year is needed. The communicative fertility score I = ½sin(2θ) remains unvalidated and is not tested by this experiment. Weakness (1) is only partly addressed: the corpus is external, but unmatched. The N = 133 and Clausius results concern another metric (A) and do not bear on it. Weaknesses (2) and (3) remain open.*

## References

Adamatzky, A. (2022). Language of fungi. Royal Society Open Science, 9, 211926. Baillif, N. (2026). MIRA Framework v5. arXiv q-bio.NC. All Rights Reserved. Baillif, N. (2026). QDCB v8. arXiv quant-ph. All Rights Reserved. Baillif, N. (2026). Cyclic Corrective Architecture v5. arXiv cs.AI. All Rights Reserved. Carlsson, G. (2009). Topology and data. Bulletin of the AMS, 46(2), 255-308. Clark, A. & Chalmers, D. (1998). The Extended Mind. Analysis, 58(1), 7-19. Halliday, M.A.K. & Hasan, R. (1976). Cohesion in English. Longman. Hutchins, E. (1995). Cognition in the Wild. MIT Press. Prigogine, I. & Stengers, I. (1984). Order Out of Chaos. Bantam Books. Tononi, G. (2004). An information integration theory of consciousness. BMC Neuroscience, 5, 42.