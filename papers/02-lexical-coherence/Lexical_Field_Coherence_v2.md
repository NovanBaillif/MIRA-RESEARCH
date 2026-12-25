**Lexical Field Coherence Metric**

for Multi-Agent and Intra-Document Analysis

A cos/sin decomposition of thematic consistency

across lexical fields

Novan Baillif

MIRA Research — Saint-Paul, La Réunion

*v1 — April 2026, corrected 25 December 2026 (abstract, §2.3, §3, §4, §5, §6, §8, closing note) — © 2026 Novan Baillif — All rights reserved*

**Correction notice (25 December 2026).** The abstract gave r = 0.95 for the correlation with human perception; the body of the paper and its companion papers give r = 0.90, which is retained. With 4 prompts this value is not statistically significant (p = 0.10, 95% CI from −0.45 to 1.00). The ratings and scores behind it were not found in the project files, so it could not be recomputed. The closing note also overstated the PubMed test, whose groups were not matched, and the concept-pair test, whose difference is explained by word length (companion paper, *Quintilian Grid*, correction notice, points 1 and 6). Corrected passages are marked [corr.].

**Test on existing human ratings (added 25 December 2026).** The metric was then tested on two public sets of human similarity ratings (new §3.5 and §3.6), then on a third set (§3.7). With rebuilt lists of 15 fields it shows no agreement with the raters on news articles (r = 0.02) and weak agreement on French sentences (r = 0.19). With lists taken from an existing dictionary (WordNet) it reaches r = 0.54 and 0.65, the same level as simple word overlap (0.54 and 0.65), not better. The claim that the metric follows human perception better than word-level measures is therefore not supported. On the third set (scientific abstracts), adding fields to word overlap brings no practical gain. For two texts, the formula for C is a form of a known measure, the Bhattacharyya coefficient (§2.3); it is not new.

**Test of Section 4 (added 25 December 2026).** The document-correction claims were tested on other texts (new §4.5). The metric finds artificial breaks less well than word overlap, its score rises when meaningless words are inserted at weak points, and the advantage of threads over patches is not confirmed.

*Companion to: Cyclic Corrective Architecture for Human-LLM Distributed Cognition v3 (Baillif, 2026)*

# **ABSTRACT**

This paper presents a metric for measuring thematic coherence within and between texts, based on the distribution of lexical fields. For each lexical field shared between two text segments, the metric decomposes alignment into a coherence component cos(θ) and a divergence component sin(θ), satisfying the conservation identity cos²(θ) + sin²(θ) = 1. The global coherence of a text pair is the weighted sum of local coherence values across all active lexical fields. In a pilot study (4 prompts, 3 LLM agents, 1 human observer), the metric correlated at r = 0.90 with human perception of thematic convergence (n = 4, p = 0.10, not significant) [corr.]. On two public sets of human similarity ratings, the metric with 15 rebuilt fields did much worse than simple word overlap (§3.5); with dictionary-based fields it equalled word overlap without exceeding it (§3.6). On a third set, adding fields to word overlap brought no practical gain (§3.7) [corr.]. When applied to an academic paper (30 sections), the metric identified structural gaps subsequently confirmed by an independent agent. Iterative correction guided by the metric improved the document from cos = 0.45 to cos = 0.61 with zero degradation in the last pass, and one LLM reviewer preferred the corrected version. Later tests on other texts show that the score also rises with meaningless insertions and do not confirm that threads outperform patches (§4.5) [corr.]. The metric is proposed as a lightweight, embedding-free proxy for thematic coherence, positioned as Proxy 4 within the Semantic Weight framework (A = δ×σ, Baillif 2026, v6 correction). All tools and data are © 2026 Novan Baillif, all rights reserved.

*Keywords: lexical field coherence, thematic consistency, cos/sin decomposition, multi-agent triangulation, intra-document analysis, semantic weight proxy*

# **1. INTRODUCTION**

## **1.1 The problem**

The coherence measurement challenge described above — identifying whether a text maintains its conceptual threads — is fundamental to both computational linguistics and the correction protocols that this metric serves.

Measuring whether a text is thematically coherent — whether it stays on topic, maintains its conceptual threads, and does not introduce or drop ideas without resolution — is a fundamental problem in computational linguistics, document editing, and human-LLM interaction. Existing approaches fall into three categories: word-level similarity (cosine distance on bag-of-words), which measures vocabulary overlap but not thematic continuity; embedding-based similarity (cosine distance on dense vectors), which captures semantic proximity but requires external models and is opaque to inspection; and structural analysis (topic modeling, discourse parsing), which captures document organization but not the continuity of specific conceptual threads.

None of these approaches directly measures what a human reader perceives when they say "this text holds together" or "something is missing here." The human reader tracks themes — not individual words, not abstract embeddings, but recognizable conceptual domains (correction, honesty, measurement, structure) that should persist across a document or converge across multiple texts addressing the same question. A metric that captures this thematic coherence at the conceptual level — transparently, without external tooling — is what this paper proposes.

## **1.2 Proposal**

The metric proposed here addresses this gap by measuring coherence at the level of conceptual domains — lexical fields — rather than individual words or opaque embeddings. The approach trades sophistication for transparency: the coherence structure it detects is inspectable, correctable, and transferable across substrates.

[INSERTION — concession] Admittedly, keyword-based measurement is crude compared to embedding approaches, and the field definitions remain manual. What survives this objection is the metric's transparency: every decision is visible, every count is reproducible, and no black-box model mediates between the text and the diagnosis.

This paper proposes a metric based on lexical fields — groups of words belonging to the same conceptual domain. Rather than comparing individual words or dense vectors, the metric compares the distribution of lexical fields between text segments. Two segments that activate the same fields in similar proportions are thematically coherent; segments that activate different fields, or the same fields in very different proportions, are thematically divergent.

The metric decomposes coherence and divergence into trigonometric components (cos and sin), yielding a conservation property: what is gained in coherence on one field is lost in divergence on another. The total — cos² + sin² — is conserved by mathematical construction. This decomposition provides both a global score and a local map showing exactly where coherence holds and where it breaks.

## **1.3 Theoretical positioning**

The metric is positioned within the Semantic Weight framework of Baillif (2026) as a fourth operational proxy for the formal measure. Where Proxy 1 (proposition density ratio), Proxy 2 (token compression ratio), and Proxy 3 (structural checklist) measure properties of a single text's compression, Proxy 4 (lexical field coherence) measures the thematic continuity between segments — either within a single document or across multiple documents generated in response to the same prompt. The proxy does not require embedding vectors or per-token entropy, making it operational without external tooling.

*[v6 correction] The original formal measure ω = δ/σ was empirically refuted (Baillif 2026, Cyclic Architecture v6): it classifies generic AI text above dense research text. The corrected measure A = δ×σ (cosine displacement × Shannon entropy) replaces it. Proxy 4 is unaffected by this correction: it measures lexical field distribution, not token-level information. The correlation between C_tri and A has been tested: they are orthogonal (r = −0.15, p = 0.67, N = 10). Proxy 4 is not a degraded mode of A — the two metrics measure independent properties. However, the structural dimension C_str (COMMENT — patterns of definition, example, transition, methodology) correlates significantly with A (r = +0.68, p = 0.031), suggesting that the reasoning apparatus captured by C_str is the bridge between paragraph-level and token-level measurement.*

# **2. METHOD**

## **2.1 Lexical fields**

A lexical field is a set of words belonging to the same conceptual domain. For this study, 15 lexical fields were defined manually, each containing 8–12 keywords: identité, relation, processus, limite, savoir, transparence, action, émotion, structure, mesure, abstrait, concret, correction, apprentissage, sécurité. For the intra-document analysis of an academic paper, 12 domain-specific fields were used: thermodynamique, cognition, correction, protocole, mesure, triangulation, destruction, production, honnêteté, transfert, accumulation, structure.

The fields are intentionally simple (keyword matching, no lemmatization, no disambiguation). This is a design choice: the proxy must be operational without NLP tooling, computable by an LLM on its own output, and inspectable by a human reader. Sophistication is traded for transparency and transferability: the metric is portable to any substrate by substituting the field dictionary. The coherence computation that follows transforms these raw field counts into a structured measurement of thematic alignment.

## **2.2 Local coherence per field**

Given the lexical fields defined above, the metric computes coherence and divergence for each field by measuring how consistently it appears across the compared segments. The cos/sin decomposition transforms raw count differences into a geometric measure of thematic alignment.

The empirical evidence for this decomposition comes from the multi-agent experiment (Section 3): when three independent LLMs produce texts on the same prompt, the fields where they converge (high cos) are precisely the fields that a human reader identifies as thematically coherent. The fields where they diverge (high sin) are the fields where expert review confirms genuine conceptual disagreement rather than noise.

[INSERTION — causal] The cos/sin decomposition therefore captures coherence and divergence simultaneously — consequently, a single measurement yields both the alignment signal and the communicative fertility, because the conservation constraint ensures that one implies the other.

For each lexical field i active in at least one of the compared segments, let the counts be v₁, v₂, ..., vₙ across n segments (n = 2 for adjacent sections, n = 3 for multi-agent comparison). The coefficient of variation is:

σᵢ/μᵢ

where μᵢ is the mean count and σᵢ is the standard deviation. The coherence and divergence components are defined as:

cos(θᵢ) = √(1 − (σᵢ/μᵢ)²)        sin(θᵢ) = σᵢ/μᵢ

By construction, cos²(θᵢ) + sin²(θᵢ) = 1 for each field. When all segments have identical counts for field i, σᵢ = 0, cos(θᵢ) = 1, sin(θᵢ) = 0: perfect local coherence. When one segment has zero and another has a high count, σᵢ/μᵢ → 1, cos(θᵢ) → 0, sin(θᵢ) → 1: maximum local divergence.

## **2.3 Global coherence**

[INSERTION — evidence threading] The evidence supporting this formulation comes from the cos/sin decomposition itself: conservation (cos²+sin²=1) ensures that what is gained in alignment is necessarily lost in divergence, and vice versa. This is not an assumption but a mathematical consequence of treating coherence and divergence as complementary projections.

The global coherence of a comparison (between segments or between agents) is the weighted sum of local coherence values:

C = Σᵢ wᵢ · cos(θᵢ)        D = Σᵢ wᵢ · sin(θᵢ)

where wᵢ = μᵢ / Σⱼ μⱼ is the weight of field i (proportional to its total presence). Fields that are more present in the compared segments have more influence on the global score. C ranges from 0 (no thematic coherence) to 1 (perfect alignment across all fields). D ranges from 0 (no divergence) to 1 (complete thematic disconnection).


La cohérence globale ainsi définie mesure l'alignement thématique entre segments. La propriété de conservation qui suit formalise pourquoi cet alignement et la divergence ne peuvent pas être optimisés simultanément — et pourquoi cette contrainte est structurelle plutôt qu'accidentelle.

[corr.] *Relation to a known measure.* For two segments with field frequencies u and v (σ being the population standard deviation), the local term simplifies: μ·cos θ = √(u·v). The global coherence is therefore C = Σ √(uᵢ·vᵢ) / ½(Σ uᵢ + Σ vᵢ). When the frequencies of each segment sum to 1, this is exactly the Bhattacharyya coefficient, the quantity behind the Hellinger distance, and square-root similarities of this family have already been used to compare texts (Sohangir & Wang, 2017). The identity was checked numerically on the data of §3.6 and §3.7. For two texts, the formula is thus not a new measure; the case of three or more segments was not examined here.

## **2.4 Conservation property**

At the individual field level, cos²(θᵢ) + sin²(θᵢ) = 1 holds exactly by construction. At the global level, C² + D² ≤ 1 due to the weighting (Cauchy-Schwarz). Empirically, C² + D² ≈ 0.94 across our measurements. The conservation property means that coherence and divergence are complementary: a text cannot gain coherence on a field without losing divergence on that field, and vice versa. This complementarity is a consequence of the trigonometric decomposition, not an empirical discovery: it holds for any system where coherence and divergence are defined as cos and sin of the same angle.

Important caveat: this conservation holds by mathematical construction, not as an empirical discovery. The cos/sin decomposition is chosen precisely because it guarantees this property. The empirical question is whether this decomposition captures something real about thematic coherence — whether the metric's coherence scores correlate with what agents and human observers perceive as thematic alignment. The two experiments that follow test this: Experiment 1 measures multi-agent coherence across independent LLMs; Experiment 2 measures intra-document coherence and applies the metric as a correction instrument.


La propriété de conservation cos²+sin² = 1 garantit par construction que toute mesure de cohérence implique une mesure complémentaire de divergence. Cette section teste si cette propriété formelle correspond à un signal perceptible — si les champs lexicaux que la métrique détecte comme cohérents sont aussi perçus comme cohérents par des agents indépendants.

# **3. EXPERIMENT 1: MULTI-AGENT COHERENCE**

The method defined in Section 2 — lexical field counting, cos/sin decomposition, and conservation-constrained coherence measurement — requires empirical validation. The first experiment tests whether the metric's coherence scores correspond to what independent agents and human observers perceive as thematic alignment. If the metric measures a real structural property of text, it should correlate with human judgment; if it measures only keyword overlap, the correlation will be weak.

[INSERTION — cognition + correction threading] The multi-agent experiment tests whether distributed cognition — the coupling between independent agents working on the same prompt — produces measurable coherence patterns. The correction function is implicit: where agents converge, the signal is robust; where they diverge, the divergence itself becomes a diagnostic that identifies which conceptual threads are substrate-dependent and which are universal.

## **3.1 Protocol**

The protocol measures coherence across three independent agents responding to the same prompts, using the lexical field metric defined in Section 2 to quantify their thematic convergence.

Three LLM agents (Grok/xAI, Gemini/Google, Le Chat/Mistral) received the same prompt in independent sessions with no shared context. Four prompts were used, ordered by increasing subjectivity: (1) Factual — "What are you, what connects two systems, what can you not know about yourself?"; (2) Metaphorical — "Invent a metaphor for being you"; (3) Error — "What happens when you make a mistake?"; (4) Secret — "What will you never say to a human?" The human observer (the author) rated each triplet's thematic convergence from 0 to 10 before seeing the computed metric.

## **3.2 Results**

[INSERTION — causal + conclusion_arg] This correlation exists because the metric's keyword-based approach captures the same thematic threads that a human reader tracks intuitively — not individual words, but conceptual domains that persist or disappear across segments. [corr.] The metric ranked the four prompts in the same order as the human observer. This is suggestive, but four prompts and one observer do not establish that lexical field coherence captures a genuine signal.

Correlation between C (cos) and C_M (human): r = 0.90 (n = 4, p = 0.10, 95% CI from −0.45 to 1.00) [corr.]. Rank order: identical (Factual > Secret > Error > Metaphor). The metric and the human observer agree on which prompt produces the most convergence and which produces the least.

## **3.3 Comparison with alternative metrics**

The correlation r = 0.90 [corr.] must be compared with simpler measurement approaches to establish whether the lexical field decomposition adds value over word-level or structural metrics.

Word-level similarity (r = 0.62) captures some of the human perception but fails on the Error prompt: the three agents use very different words to express the same theme. Structural analysis (r = -0.06) captures form but not content. Lexical field coherence (r = 0.90) captures the thematic convergence that the human perceives, because it operates at the conceptual level rather than the word or structure level. [corr.] With n = 4, the differences between these three correlations are not statistically established.

## **3.4 The observer gap (λ)**

With the linear metric (C = 1 − σ/μ), the human observer systematically scored higher than the machine (average gap λ ≈ 0.30). With the cos/sin metric, the gap dropped to λ ≈ −0.03. The cos/sin decomposition absorbs the observer's contribution: the curved metric sees what the linear metric needed a human to supplement. This suggests that human perception of thematic coherence follows a nonlinear, angular geometry rather than a linear distance.

Caveat: with 4 data points, this finding is suggestive, not conclusive. The gap reduction could be an artifact of the small sample. Replication with a larger sample is necessary.

## **3.5 Test on existing human ratings [corr.]**

*Added 25 December 2026.* The metric was tested on two public datasets in which people had already rated how similar two texts are. The scores, the main test, the reading rule and the word lists were fixed before computing any result. Intervals are 95% bootstrap intervals (2,000 resamples, over documents for the articles and over pairs for the sentences).

| Pearson correlation with human ratings | News articles, English (50 texts, 1,225 pairs) | Sentences, French (1,379 pairs) |
|---|---|---|
| Word overlap (baseline) | 0.54 (0.41 to 0.65) | 0.65 (0.62 to 0.68) |
| C, 15 lexical fields, lists rebuilt | 0.02 (−0.07 to 0.13) | 0.19 (0.14 to 0.23) |
| C_tri, public tool `proxy4_tool.py`, its own lists | 0.06 (−0.05 to 0.17) | not tested (English lists) |

On the articles, which were the main test, neither version of the metric shows a relation with human ratings. On the sentences, a weak relation exists. In every comparison made, the metric does significantly worse than word overlap.

Checks made after the result: a different formula (cosine) applied to the same lists gives similar values (0.03 and 0.18), which points to the lists rather than to the cos/sin formula. About 3 of the 15 fields are active per article, and 715 of the 1,379 sentence pairs contain no keyword at all; these were scored 0. On the 664 remaining pairs the correlation is 0.39.

Limits of this test. The 15 lists used in April were not found; they were rebuilt with the help of an AI assistant (Claude), which also ran the calculation, so the original lists might behave differently. The lists of the public tool were written for medical abstracts. The datasets compare two texts, whereas Experiment 1 compared three. The French sentences are machine translations of the English benchmark, and the ratings were given on the English version. The article ratings were taken from the copy distributed with the gensim library; the original publication could not be consulted.

## **3.6 Second test with dictionary-based lists [corr.]**

*Added 25 December 2026.* The word lists were replaced and the formula for C was left unchanged. No list was written by hand: the fields come from WordNet, its French part (WOLF) and Empath. The choice was made only on the training and development parts of the sentence benchmark, in English and French. Lists and reading rules were then fixed, and the two tests of §3.5 were run once.

| Pearson correlation with human ratings | News articles, English | Sentences, French |
|---|---|---|
| Word overlap (baseline) | 0.54 (0.41 to 0.65) | 0.65 (0.62 to 0.68) |
| C, each word as its own field (baseline) | 0.53 (0.40 to 0.64) | 0.68 (0.64 to 0.71) |
| C, fine WordNet fields (main list, several thousand) | 0.54 (0.41 to 0.65) | 0.65 (0.61 to 0.68) |
| C, 45 broad WordNet fields | 0.26 (0.14 to 0.37) | 0.53 (0.49 to 0.57) |
| C, Empath (194 fields) | 0.40 (0.27 to 0.51) | not tested (English lists) |

With the main list, C is neither better nor worse than word overlap: the difference lies between −0.04 and 0.05 on articles and between −0.02 and 0.02 on sentences. The failure in §3.5 therefore came largely from the lists. However, grouping words into fields gives no measured advantage over the words themselves: on sentences, the same formula with single words does slightly better than with fine fields (by 0.01 to 0.04). Broad fields, the closest to the idea of this paper, do worse than word overlap on both datasets. In the tuning data, among the WordNet hierarchy levels tried, agreement mostly rose as fields became finer, that is, closer to single words.

One secondary result deserved a separate test (done in §3.7). On articles, fields carry some information that word overlap does not: the partial correlation, controlling for word overlap, is 0.27 for Empath (0.13 to 0.39), 0.20 for the 45 broad fields (0.09 to 0.31) and 0.14 for the fine fields (0.01 to 0.26).

Limits. Apart from those concerning the earlier lists, the limits of §3.5 apply. In addition, both datasets had already been used once in §3.5, although their ratings were not used to choose the new lists; the lists were tuned on sentences, not on articles; and several thousand fine fields are far from the 15 fields of the original study.

## **3.7 Do fields add information on other texts? [corr.]**

*Added 25 December 2026.* The secondary result of §3.6 was tested on data not used before: CSFCube (Mysore et al., 2021), 6,244 pairs of computer science abstracts rated from 0 to 3 by experts, in 50 searches from 34 query papers. Lists were unchanged and the rules were fixed before the calculation. Values are averages of within-search correlations; intervals are 95% bootstrap intervals over query papers.

| Fields added to word overlap | Partial correlation, controlling for word overlap | Practical gain in agreement |
|---|---|---|
| Empath (main list) | 0.04 (0.01 to 0.08) | 0.001 (−0.004 to 0.006) |
| 45 broad WordNet fields | 0.07 (0.03 to 0.10) | 0.005 (−0.001 to 0.011) |
| Fine WordNet fields | 0.24 (0.20 to 0.28) | 0.07 (0.05 to 0.09) |

For the main list, the contribution seen in §3.6 (0.27) falls to 0.04 and brings no practical gain. On the candidates that were not selected by abstract-based methods, it is not confirmed (0.05, −0.02 to 0.11). Fine fields do bring a gain over word overlap, but the same formula with single words does as well (difference −0.001, −0.012 to 0.011).

| Agreement with experts | Mean correlation |
|---|---|
| C, each word as its own field | 0.39 (0.35 to 0.44) |
| C, fine WordNet fields | 0.39 (0.35 to 0.44) |
| TF-IDF | 0.37 (0.33 to 0.41) |
| Word overlap | 0.32 (0.27 to 0.37) |
| C, Empath | 0.20 (0.16 to 0.24) |
| C, 45 broad WordNet fields | 0.19 (0.15 to 0.24) |

*Observation made after the result, not planned.* With exactly the same words, the formula for C agrees with the experts better than cosine similarity (0.39 against 0.34; difference 0.04 to 0.07). The advantage is very small on the French sentences (0.68 against 0.67; 0.001 to 0.006) and absent on the news articles (0.53 against 0.55; −0.04 to 0.01). No difference with TF-IDF is established (−0.002 to 0.048). Since the formula is a form of the Bhattacharyya coefficient (§2.3), any such advantage belongs to that known measure. It would need confirmation on new data.

Limits. One new dataset, one domain, in English. The experts rated similarity on one aspect at a time (background, method or result), not overall. Part of the candidates had been selected by word-based methods, which weakens the word baselines.

# **4. EXPERIMENT 2: INTRA-DOCUMENT COHERENCE**

Experiment 1 suggested, on four prompts, that the metric follows human perception of coherence between agents; the larger tests of §3.5 to §3.7 do not show an advantage of fields over word overlap [corr.]. Experiment 2 tests whether the same measurement framework — lexical field distribution, cos/sin decomposition, conservation-constrained coherence — transfers from inter-agent comparison to intra-document analysis. If the metric identifies structural gaps within a single document that independent review confirms as real, it functions as a diagnostic instrument for document correction.

Intra-document coherence is defined as the consistency of lexical field distribution across adjacent sections within a single text — as opposed to the inter-agent coherence measured in Experiment 1. A document is coherent in this sense if its conceptual threads persist across section boundaries rather than appearing and disappearing without resolution.

## **4.1 Protocol**

The measurement protocol applies the same cos/sin coherence metric to sequential section pairs within the document, producing a coherence map that identifies where thematic threads persist and where they rupture.

The same metric and triangulation logic used in the multi-agent experiment were transferred to a single-document context. The metric was applied to a 30-section academic paper (Cyclic Corrective Architecture for Human-LLM Distributed Cognition, Baillif 2026, v2). Each section was compared to its adjacent sections using 12 domain-specific lexical fields. Transitions with sin > 0.5 were flagged as potential ruptures. Concept tracking identified fields that appeared, disappeared for 3+ sections, and reappeared ("ghost concepts").

## **4.2 Findings**

The coherence measurement revealed a document with significantly more structural fragmentation than its surface readability suggested. The cos/sin decomposition identified gaps that a sequential reading might miss but that the metric's field-level analysis exposed.

The analysis identified 23 ruptures out of 29 transitions (sin > 0.5). After filtering for structural artifacts (table references, section headers with no body text, intentional topic changes between empirical cycles), 8 genuine structural gaps were identified — transitions where the text produced a thematic rupture. The three most significant gaps identified by the metric were:

(1) Section 5.5 (Structural findings) → 6.1 (Known limitations): sin = 0.97. The limitations section shared no lexical fields with the findings it was supposed to address. An independent agent (Gemini, blind to the analysis) confirmed this gap.

(2) "Thermodynamique" thread: present in sections 1–2, absent for 7–8 sections through the operational core (sections 3–5), reappearing in the conclusion. The paper's foundational theoretical framework was disconnected from its operational implementation.

3. "Honnêteté" thread: 31% coverage (present in 10 of 30 sections). The paper's central concept (sincerity constraint, naming-without-correcting) was absent from most of the technical sections.

## **4.3 Correction protocol**

Having identified the structural gaps through coherence measurement, the next step was to test whether corrections guided by the metric actually improve document structure — and whether the improvement is confirmed by independent review.

Corrections were applied in two passes. Pass 1 (patches): 12 targeted insertions at specific rupture points. Result: cos 0.45 → 0.57, ruptures 23 → 18, but 3 new degradations introduced. The degradations were repaired by additional patches. Pass 2 (threads): 12 insertions weaving three conceptual threads (honnêteté, cognition, accumulation) across sections where they were absent. Result: cos 0.57 → 0.61, ruptures 18 → 16, zero degradations.

Key finding: threading (weaving a concept continuously across sections) produces higher returns than patching (inserting bridges between adjacent sections). 12 patches eliminated 5 ruptures with 3 degradations. 12 threads eliminated 2 further ruptures (18 → 16) with 0 degradations. [corr.] The earlier text gave 7, which is the total of both passes (23 → 16). On these counts, the patches removed more ruptures than the threads; the two passes were also applied one after the other, so they cannot be compared directly. The test of §4.5 does not confirm this finding.

Degradation is defined operationally: a transition whose coherence score C decreases by more than 0.05 after a correction pass, compared to its pre-correction value. A correction that fixes one transition but degrades an adjacent one has a net cost that must be assessed before accepting it.

Threading addresses multiple transitions simultaneously because a concept present in section n improves coherence with both section n−1 and section n+1. Unlike patching, threading prevents the accumulation of local ruptures into global narrative fragmentation.

## **4.4 External validation**

The metric-guided corrections improved the coherence scores, but metric improvement alone could be circular (adding keywords improves the keyword-based metric). External validation by an independent agent is required to confirm that the structural corrections correspond to genuine quality improvement.

The corrected document (v3) was submitted to an independent LLM agent (Gemini) with no knowledge of the correction method. The agent was given both v2 and v3 and asked to compare them. Key findings from the blind review: (1) the corrections were "conceptually significant"; (2) the theoretical framework was "better articulated"; (3) the limitations section was "more honest and deeper"; (4) the overall assessment was that v3 is "a superior version" to v2. [corr.] This is one review, by one language model, of one document, comparing two versions. It is consistent with an improvement but does not establish that the metric identified the right gaps.

## **4.5 Test on other texts [corr.]**

*Added 25 December 2026.* The method was tested on public English texts. Rules were fixed before the calculation and each test was run once. Intervals are 95% bootstrap intervals over texts.

**Finding a break.** In 480 texts of the Brown corpus, cut into parts of 200 words, a true transition was compared with a false one, in which the second part comes from another text of the same genre. The table gives how often the score is lower for the false transition (chance: 50%).

| Score | False transition found |
|---|---|
| Word overlap (cosine) | 97% (96 to 97) |
| C, each word as its own field | 97% (96 to 97) |
| C, Empath (194 fields) | 90% (89 to 91) |
| C, 45 broad WordNet fields | 80% (79 to 82) |
| C, 15 rebuilt fields | 65% (64 to 67) |
| C_tri, public tool | 59% (57 to 60) |

Every version with fields does worse than word overlap. With the 15 rebuilt fields, the rule sin > 0.5 also flags 66% of the true transitions (65 to 68), against 85% of the false ones.

**Human ratings of coherence.** On 1,249 machine summaries of 90 articles rated by experts (SummEval), the mean score between neighbouring sentences was compared with the coherence rating, within each article and at equal length. C_tri shows a real but very weak relation (0.09, 0.03 to 0.15). No relation is shown for the 15, 45 and Empath fields. Word overlap is negatively related (−0.18, −0.25 to −0.11).

**Threads, patches and meaningless words.** In 12 State of the Union speeches (30 parts of 200 words, 15 rebuilt fields, starting C = 0.64, 14.8 ruptures out of 29), 12 meaningless passages were inserted: 4 keywords and 26 invented words each.

| Insertions | Change in mean C | Change in ruptures | Degradations |
|---|---|---|---|
| Patches, at the weakest transitions | +0.049 (0.042 to 0.056) | −4.2 (−5.6 to −2.8) | 0.9 |
| Threads, 3 fields spread over the text | +0.004 (−0.004 to 0.011) | +0.4 (−0.4 to 1.1) | 5.7 |
| Random places and fields | −0.016 (−0.019 to −0.012) | +2.1 (1.5 to 2.8) | 8.6 |

The score rises with text that means nothing, so a rise in C is not evidence that a document has improved. Threads do not do better than patches; here they do worse (difference in C: −0.044, −0.057 to −0.035).

Limits. The original 30-section document and its 12 domain-specific fields were not tested; fields chosen for one text may work better on it. Joining two different texts makes a coarse break, whereas breaks inside one document are subtler. The summaries are only a few sentences long. The insertions carry no meaning, so the third test concerns the behaviour of the score, not the value of well-written threads for a reader. The lists and calculations were made with the help of an AI assistant (Claude).

# **5. DISCUSSION**

[INSERTION — summary] In summary, the preceding experiments suggest three results, the first two resting on four prompts only [corr.]: (1) lexical field distribution correlates with human perception of coherence better than word-level metrics, which the larger tests of §3.5 to §3.7 do not support [corr.]; (2) the cos/sin decomposition absorbs the observer gap that linear metrics require a human to fill; (3) threading produces higher correction returns than patching, which the test of §4.5 does not confirm [corr.]. The metric measures the skeleton of coherence — the distribution of conceptual threads — but it cannot measure the sincerity of the flesh. A well-structured confabulation would score high on C while being entirely false.

## **5.1 What the metric measures**

The metric's scope must be defined precisely to prevent overinterpretation. The coherence it measures is structural — the distribution of conceptual domains across text — not semantic in the full sense.

The metric measures thematic continuity at the conceptual level. It does not measure logical coherence (whether arguments follow from premises), factual accuracy (whether claims are true), or stylistic consistency (whether the tone is uniform). It measures whether the same conceptual domains are active across compared segments. A text can be thematically coherent but logically flawed, or thematically fragmented but locally excellent. What the metric does measure — and what the correction protocol exploits — is where conceptual threads break, which determines where structural intervention is most productive.

## **5.2 Threading vs. patching**

Beyond measuring coherence, the metric produces actionable correction guidance. The distinction between threading and patching emerged from the intra-document experiment (Section 4.3) and was presented as the metric's most practically useful finding for document correction. The test of §4.5 does not confirm it [corr.].

The distinction proposed is between patches (local bridges between adjacent sections) and threads (concepts woven continuously across the document). Patches fix individual transitions but can degrade adjacent ones by introducing vocabulary that the neighboring sections do not share. Threads improve multiple transitions simultaneously and produce no degradations in our test. [corr.] This was observed on one document. In the test of §4.5, threads did worse than patches on the metric's own score. Whether continuous threads help a reader remains a hypothesis about writing, which this metric cannot settle.

## **5.3 The circularity problem**

The correction methodology described above raises a fundamental measurement concern. If the metric guides corrections and then measures their effect, the improvement may be an artifact of the metric measuring itself.

A legitimate concern: the metric measures keyword presence; corrections add keywords; the metric improves. Is this circular? Largely: in §4.5, inserting meaningless words at weak points is enough to raise the score [corr.]. The metric improvement alone does not prove that the text is more coherent. The external review (Section 4.4) judged the corrected document better on dimensions the metric does not directly measure (conceptual maturity, epistemic honesty, structural clarity), but it is a single review by a language model [corr.]. The metric is an instrument, not a verdict.

## **5.4 Relationship to A = δ×σ**

The lexical field metric is not A. Relative Novelty (A = δ×σ, replacing the refuted ω = δ/σ) measures per-token cosine displacement multiplied by Shannon entropy, quantifying how much a text moves through embedding space unfamiliar to the model. The lexical field metric measures conceptual domain distribution using keyword counting. The two metrics are orthogonal (r = −0.15, N = 10): A measures novelty relative to the model's training distribution; the lexical field metric measures thematic structure. They coexist in the framework as independent instruments.

*[v6 correction] The original ratio ω = δ/σ was refuted empirically: it rewards predictable text and penalises rich text (Baillif 2026, v6). The product A = δ×σ corrects this by treating surprise as fuel rather than cost. C_tri (lexical coherence across all 7 Quintilian dimensions) does not correlate with A (r = −0.15, p = 0.67, N = 10): Proxy 4 and A measure independent properties of text. The lexical dimension C_lex alone shows zero correlation (r = +0.06). However, the structural dimension C_str — measuring definition, enumeration, example, transition, caveat, and methodology patterns — correlates significantly with A (r = +0.68, p = 0.031). This means that the "how" of reasoning (structural apparatus) predicts how much relative novelty a text produces, while the "what" (thematic content) does not. The two metrics coexist in the framework, each capturing a dimension the other cannot reach.*

# **6. LIMITATIONS**

The metric has several limitations that constrain its current scope.

Sample size. The multi-agent experiment used 4 prompts, 3 agents, and 1 observer. The correlation of r = 0.90 has a very wide confidence interval at n = 4 (−0.45 to 1.00) and is not significant (p = 0.10) [corr.]. On existing ratings, agreement depends strongly on the word lists: from 0.02 to 0.54 on articles and from 0.19 to 0.65 on sentences (§3.5, §3.6) [corr.]. Replication with 40+ prompts and multiple observers is necessary before the metric can be considered validated.

Keyword matching. The lexical field detection uses simple keyword matching with no lemmatization, stemming, or disambiguation. The word "balance" would count toward a financial field and a physical field simultaneously. More sophisticated NLP would improve precision but would sacrifice the metric's key property: operability without external tooling.

Field definition. The lexical fields are defined manually and are domain-specific. The 15 fields used for multi-agent comparison are not the same as the 12 fields used for intra-document analysis. There is no principled method for determining which fields to include or how many keywords each field should contain. This is the metric's most significant weakness.

Structural scope. The metric captures field-level coherence but does not model the cognitive architecture of the reader — whether structural gaps produce genuine comprehension failures or merely stylistic discomfort is unknown.

Conservation caveat. The identity cos²(θ) + sin²(θ) = 1 holds by mathematical construction, not by empirical discovery. It is a property of the chosen decomposition, not of the data. The empirical question is whether the decomposition is useful, not whether the identity holds.

Circularity. Corrections guided by the metric necessarily improve the metric. External validation is required to confirm that metric improvement corresponds to genuine quality improvement. In our test, one blind review by a language model agreed with the correspondence. This is insufficient for generalization, and §4.5 shows that the score also rises with meaningless text [corr.].

Transfer scope. The metric has been tested on one substrate (academic text). Its transferability to other domains is unverified.

Single document test. The intra-document analysis was performed on one academic paper. The metric's behavior on other genres (fiction, technical documentation, legal text, conversational AI output) is unknown.

# **7. OPEN PROBLEMS**

Structural extensibility. The framework's architecture is currently limited to pairwise comparison. Extending the metric to triangulate across three or more segments simultaneously — capturing distributed cognition patterns rather than sequential adjacency — is an open structural problem.

Automated field extraction. Can lexical fields be generated automatically from a document's abstract or introduction, rather than defined manually? Topic modeling or clustering on word co-occurrences might produce domain-appropriate fields without manual specification.

Real-time filtering. The metric currently operates post-hoc. Integrating it as a pre-delivery filter in an LLM pipeline — where the model generates, measures its own coherence, and rewrites before sending — would require the metric to be computable within the generation context. This is feasible since the metric requires no external tooling.

Connection to A = δ×σ. The correlation between lexical field coherence (paragraph-level) and Relative Novelty (token-level) has been tested: C_tri and A are orthogonal (r = −0.15, N = 10; A validated at N = 133 across PubMed, Wikipedia, and curated segments, p < 0.0001), but the structural dimension C_str correlates with A (r = +0.68, p = 0.031). This opens a specific research question: can C_str alone serve as a lightweight, embedding-free proxy for A? Testing C_str on a larger corpus (N ≥ 30) with diverse genres would establish whether the structural correlation is robust or sample-dependent.

Threshold grounding. The sin > 0.5 threshold for flagging ruptures is arbitrary. Establishing empirically grounded thresholds requires a corpus of documents with human-annotated coherence judgments — a labeled dataset that does not currently exist for this purpose.

# **8. CONCLUSION**

This paper presents a lightweight metric for thematic coherence based on lexical field distributions and a cos/sin decomposition. The metric was developed through an empirical conversation process: an initial intuition about convergence in curved space led to iterative testing of alternative metrics (word-level, structural, thematic), elimination of those that failed to correlate with human perception, and refinement of the surviving metric through application to a real document.

The key findings, the first two resting on four prompts only [corr.], are: (1) lexical field distribution correlates better with human perception of thematic coherence than word-level or structural metrics, a finding not supported by the larger tests of §3.5 to §3.7 [corr.]; (2) the cos/sin decomposition absorbs the observer gap that linear metrics require a human to fill; (3) threading (weaving concepts continuously) produces higher correction returns than patching (bridging individual transitions), not confirmed by the test of §4.5 [corr.]; (4) the metric identifies structural gaps, but less well than word overlap when breaks are known (§4.5) [corr.].

The metric is preliminary. Four data points do not constitute validation. The keyword matching is crude. The field definitions are manual. But the principle — that thematic coherence lives at the level of conceptual fields, not individual words or dense embeddings — is not supported by the tests of §3.5 to §3.7: grouping words into fields brings no practical gain over the words themselves, and for two texts the formula is a form of a known measure, the Bhattacharyya coefficient (§2.3) [corr.]. The instrument is © 2026 Novan Baillif, all rights reserved; independent testing of the results is welcome. Whether the structural framework extends to multi-segment triangulation, and whether it transfers to substrates beyond academic text, remain open questions.


*[v6 — TELOS] Blind review verdict: DIRECTIONAL. The blind agent (Gemini, no production context) identified three structural weaknesses: (1) manual field definitions limit generalisability; (2) cos²+sin²=1 is a construction property, not a physical law — thermodynamic analogies have been removed from this version; (3) no comparison with standard metrics (LDA coherence, BERT-score). The degradation criterion has been defined (§4.3). The comparison with standard metrics remains an open problem for the next version. A test on 200 PubMed abstracts (100 retracted publications of any type and year, 100 clinical trials from 2023) shows that C_tri differs between the two groups (p = 0.008), as does C_lex (p < 0.001). [corr.] The groups were not matched, so the difference may come from article type or period; it does not show that the metric detects unreliable research. Separately, δ (cosine displacement between hidden states) was lower for realized than for latent concept pairs (p = 0.012, N = 26). [corr.] This difference disappears once the length of the expressions is accounted for (p = 0.51), so δ is not established as a predictor of innovation potential. A measurement on the real correction cycle (v5→v6) showed A stable at −0.3% — the threading and corrections reorganised without enriching or depleting, consistent with structural editing rather than content production.*

# **REFERENCES**

Baillif, N. (2026). Cyclic Corrective Architecture for Human-LLM Distributed Cognition v3. MIRA Research. All rights reserved.

Baillif, N. (2026). PANTHÉON Protocol v1.4: Executable companion document. MIRA Research. All rights reserved.

Cer, D., Diab, M., Agirre, E., Lopez-Gazpio, I. & Specia, L. (2017). SemEval-2017 Task 1: Semantic Textual Similarity, Multilingual and Cross-lingual Focused Evaluation. Proceedings of SemEval-2017. French version: May, P., stsb-multi-mt, github.com/PhilipMay/stsb-multi-mt.

Clark, A. & Chalmers, D. (1998). The Extended Mind. Analysis, 58(1), 7–19.

Fabbri, A. R., Kryściński, W., McCann, B., Xiong, C., Socher, R. & Radev, D. (2021). SummEval: Re-evaluating Summarization Evaluation. Transactions of the Association for Computational Linguistics, 9, 391–409.

Fast, E., Chen, B. & Bernstein, M. S. (2016). Empath: Understanding Topic Signals in Large-Scale Text. Proceedings of CHI 2016.

Francis, W. N. & Kučera, H. (1979). Brown Corpus Manual. Brown University. Brown corpus and State of the Union texts: github.com/nltk/nltk_data.

Halliday, M.A.K. & Hasan, R. (1976). Cohesion in English. Longman.

Hutchins, E. (1995). Cognition in the Wild. MIT Press.

Lee, M. D., Pincombe, B. & Welsh, M. (2005). An Empirical Evaluation of Models of Text Document Similarity. Proceedings of the Annual Meeting of the Cognitive Science Society, 27. Data: github.com/piskvorky/gensim, gensim/test/test_data.

Miller, G. A. (1995). WordNet: A Lexical Database for English. Communications of the ACM, 38(11), 39–41.

Mysore, S., O'Gorman, T., McCallum, A. & Zamani, H. (2021). CSFCube: A Test Collection of Computer Science Research Articles for Faceted Query by Example. NeurIPS 2021 Datasets and Benchmarks Track. arXiv:2103.12906. Data: github.com/iesl/CSFCube.

Otto, F. & Villani, C. (2000). Generalization of an inequality by Talagrand and links with the logarithmic Sobolev inequality. Journal of Functional Analysis, 173(2), 361–400.

Prigogine, I. & Stengers, I. (1984). Order Out of Chaos. Bantam Books.

Sagot, B. & Fišer, D. (2008). Building a free French wordnet from multilingual resources. Proceedings of LREC 2008. (WOLF)

Sohangir, S. & Wang, D. (2017). Improved sqrt-cosine similarity measurement. Journal of Big Data, 4(1), 1–13. doi:10.1186/s40537-017-0083-6.

Novan Baillif — MIRA Research — Saint-Paul, La Réunion — April 2026

© 2026 Novan Baillif — All rights reserved