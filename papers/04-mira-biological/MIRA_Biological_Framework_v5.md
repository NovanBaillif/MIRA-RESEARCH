# Mycorrhizal Intelligence as a Resilient Adaptive Matrix: A Topological Framework for Distributed Biological Computation and the MIRA-0 Field Protocol

**Novan Baillif**

Founding President, MIRA Research Association (loi 1901, in formation) Saint-Paul, La Réunion Island, France (DOM-EU) ORCID: 0009-0008-4180-8694 | nbaillif974@gmail.com

arXiv q-bio.NC — v5 April 2026, corrected 25 December 2026 — All Rights Reserved

**Correction notice (25 December 2026).** This paper is a proposal: it reports no MIRA-0 data. Corrected passages are marked [corr.]. (1) Eq. 3 defined a UTN event by X_MIRA = 0 with a negative slope. Betti numbers are never negative and β₀ ≥ 1, so with non-negative weights this cannot happen; the persistence-based definition is retained instead. (2) Eq. 2 decays from the start of the recording and is not a memory kernel as written. (3) The topology of the hyphal network and the topology of the electrical signal are two different objects; no link between them is demonstrated. (4) The conclusion stated as a fact what the paper only proposes to test. (5) Several sources were misquoted, and the hardware cost (under EUR 100) is not supported: an earlier project estimate was EUR 1,900 to 3,900. (6) Checks by Proxy 4 are not evidence of validity.

## Abstract

We introduce the MIRA (Matrice d’Intelligence Résiliente Adaptative) framework as a testable topological model of distributed computation in mycorrhizal networks. The mycelial network is represented as a time-evolving simplicial complex K(t), whose topology is captured by the Betti-persistence state vector D(t) = (β₀, β₁, β₂, τ_p). The distributed intelligence index X_MIRA(t) = Σₖ βₖ·wₖ·exp(-t/τₖ) integrates structural complexity across dimensions with an exponential memory kernel and defines U-Transition Nodes (UTN) as elementary computational events identifiable in both bioelectric time series and persistent homology. We propose the MIRA-0 field protocol at Belouve forest (La Réunion Island) to record fungal bioelectric activity, reconstruct persistence diagrams, and test five quantitative predictions (M-P1 through M-P5). The foundational conceptual framework X = f(D,T) (Baillif 2026, bioRxiv) is retained as the intuitive origin; the TDA operationalisation is the core specification. UTN_bio (bioelectric zero-potential) and UTN_topo (persistence diagram event) are formally distinguished, with prediction M-P1 testing their correspondence. The relationship to QDCB (Baillif 2026, arXiv quant-ph) is formalised: C_QDCB is conjectured proportional to X_MIRA for fixed substrate. Broader implications for psychedelics, consciousness, and hybrid AGI architectures are outlined as speculative perspectives contingent on MIRA-0 empirical results. The text was checked with the Proxy 4 coherence metric (Baillif 2026, arXiv cs.CL), which is not evidence of validity [corr.]. Developed using the LOGOS/PANTHÉON corrective protocol (Baillif 2026, arXiv cs.AI).

**Keywords:** mycelium, topological data analysis, persistent homology, Betti numbers, U-Transition Nodes, distributed intelligence, environmental gradient, Belouve forest, La Réunion, endemic fungi, bioelectric signals, MIRA framework, consciousness, C_QDCB, X_MIRA

## 1. Introduction and Motivation

Mycorrhizal networks have been proposed as key infrastructures of resource allocation and signalling in plant communities, mediating carbon transfer, nutrient exchange, and stress responses across multiple individuals and species (Simard et al., 1997). [corr.] The extent of these effects in forests is disputed: a 2023 review found several common claims insufficiently supported (Karst et al., 2023). Electrical activity in fungi has been shown to exhibit spike patterns with statistics reminiscent of natural language, suggesting a non-trivial substrate of information processing (Adamatzky, 2022). In parallel, topological data analysis (TDA) has provided mathematically rigorous tools to characterise complex networks in terms of invariants such as Betti numbers and persistence, which are robust under continuous deformations and independent of coordinate choices (Carlsson, 2009).

The MIRA framework starts from the hypothesis that mycorrhizal networks implement a form of distributed computation naturally described in topological rather than purely graph-theoretical terms. Information is stored and processed not only in local connections but also in the persistence of topological features — connected components, loops, and cavities — across scales and across time. This paper integrates the foundational conceptual framework (§2) with the operational topological specification (§3-4) and the empirical protocol (§8) into a single document.

La Réunion Island provides an exceptional natural laboratory for this hypothesis. Its altitudinal gradient (0–3,070 m a.s.l.), combined with a highly endemic mycobiota and the protected Belouve rainforest (600–1,500 m), creates a tractable yet ecologically rich setting to sample mycorrhizal networks under varying environmental conditions within a single field campaign. The present work focuses on what can be measured with accessible hardware and open-source software, and clearly separates empirical claims from speculative extensions toward psychedelics, consciousness, and artificial general intelligence.

The obvious objection is immediate: no empirical data supports this framework. Every definition in this paper — D(t), X_MIRA, UTN — is a construction, not a measurement. The framework’s value therefore rests entirely on the specificity of its predictions (§8.4) and the feasibility of testing them. If MIRA-0 falsifies M-P1 or M-P5, the framework is discarded. This is not a hedge — it is the design.

**[INSERTION P2-3]** The next section introduces the foundational intuition in its original form, before the topological operationalisation. For instance, the simplest case is a single fungal colony growing radially: D changes as the network forms its first loop, and X registers this as a computational event.

## 2. Foundational Intuition: X = f(D,T)

The present moment X is proposed as an emergent property — the functional product of a deterministic dimensional structure D and a temporal traversal T:

X = f(D, T)

X: emergent present moment D: deterministic dimensional structure of the system T: temporal traversal When D → 0 or T → 0: X → U (fundamental indeterminate state)

Each node i in a network has its own dimensional structure Dᵢ and temporal traversal Tᵢ, producing present moment Xᵢ. The dimensional field D = f(S, C, R, K, W) encodes symmetries (S), constraints (C), inter-dimensional relations (R), coherence (K), and a gravitational weight field (W). Coherence K(i,j) = |Dᵢ∩Dⱼ| / |Dᵢ∪Dⱼ| measures shared dimensional structure between nodes, independent of temporal synchronisation. When ΣK(i,j) > θ(t), collective intelligence emerges in the universal matrix M = {Xᵢ}.

The critical emergence threshold θ(t) = θ_local(D) · [H(K)/H_critical] · mean(∇W), where H(K) is the coherence entropy, ensures emergence occurs at the edge of chaos: too uniform (H << H_critical) yields no emergence; too chaotic (H >> H_critical) yields no coherence.

**Relation to X_MIRA:** X = f(D,T) is the conceptual origin of the MIRA framework. The operational specification in §3 replaces D with the Betti-persistence state vector D(t), K with Wasserstein distances between persistence diagrams, and θ with the empirically testable prediction M-P2. The intuition is retained; the formalism is superseded.

**[INSERTION P1-1]** The framework operates across scales. At the micro scale, a single hypha extending through soil constitutes a one-dimensional topological element. At the meso scale, anastomosing networks form loops and cavities detectable by persistent homology. At the macro scale, a mycorrhizal network spanning a hectare of forest implements distributed computation across a substrate whose spatial extent exceeds any known biological neural system. The same index can be computed whether the simplicial complex spans centimetres or kilometres; this does not make its value scale-invariant, since Betti numbers grow with the size of the network [corr.].

## 3. Topological Foundations of the MIRA Framework

### 3.1 Mycelial Network as Simplicial Complex

At a given time t, the mycelial network is represented as a simplicial complex K(t) constructed from the spatial graph of hyphal connections. The topology of K(t) is characterised by its Betti numbers, computed via persistent homology of the Vietoris-Rips filtration VR(K(t), ε):

- β₀(K): number of connected components — global structural integrity of the colony.

- β₁(K): number of independent loops — redundant communication paths and potential associative structures.

- β₂(K): number of enclosed cavities — three-dimensional integration zones.

Each topological feature f appears at a birth scale ε_birth and disappears at a death scale ε_death; its persistence is τ_f = ε_death − ε_birth. Features with high persistence are interpreted as robust elements of the computational architecture because they survive across filtration scales — a property that transfers across substrates, since Betti numbers are topological invariants independent of the physical medium — this is the reason persistence, rather than instantaneous Betti numbers, serves as the primary signal. Low-persistence features are treated as noise precisely because they appear and vanish within a narrow scale window, suggesting they are artifacts of the filtration rather than genuine structural features. In thermodynamic terms, high-persistence features represent low-entropy configurations — ordered structures that resist dissipation across scales.

### 3.2 The MIRA Dimensional Vector D(t)

The central descriptive variable of the framework is the four-component topological state vector:

D(t) = (β₀(t), β₁(t), β₂(t), τ_p(t)) (MIRA Eq. 1)

where τ_p(t) denotes the mean persistence of topological features at time t. D(t) can be estimated from bioelectric data via time-delay embedding, construction of point clouds in reconstructed phase space, and Vietoris-Rips persistence computation using open-source libraries (Ripser, Giotto-TDA). This renders D(t) an operationally measurable quantity — with the caveat that the measurement depends on the quality of the time-delay embedding, which is itself a modelling choice.

[corr.] This estimate describes the shape of the electrical signal in reconstructed phase space, not the spatial network of §3.1. The two have different Betti numbers, and nothing here shows that one can stand for the other. MIRA-0 as designed measures only the signal; testing the link would also require imaging the network.

### 3.3 The X_MIRA Distributed Intelligence Index

To go beyond a static snapshot, MIRA introduces a scalar index of distributed intelligence:

X_MIRA(t) = Σₖ βₖ(t) · wₖ · exp(-t/τₖ) (MIRA Eq. 2 — Core)

where k ranges over topological dimensions {0, 1, 2}; wₖ are dimension-specific weights to be fitted from empirical data; and τₖ are characteristic temporal decay scales. [corr.] The exponential form is a modelling assumption. The source cited in April (Fusi, Drew & Abbott, Neuron 2005) does not support it: their cascade models can produce power-law memory decay. As written, exp(-t/τₖ) also depends on when the recording starts and drives X_MIRA to zero over time whatever the network does. A true memory kernel would weight past states by their age, for instance Σₖ wₖ ∫ βₖ(s)·exp(-(t-s)/τₖ) ds; this form remains to be adopted and tested. If a power-law kernel fits the MIRA-0 data better, the exponential form is replaced. X_MIRA plays a role analogous to Integrated Information Φ (Tononi, 2004), but is defined on mesoscale topological structures and its free parameters must be constrained by data. A caveat: until wₖ are fitted, X_MIRA provides a framework for organising observations, not a predictive model.

**In summary,** the framework represents the mycelial network as a simplicial complex K(t) whose topology is captured by D(t) = (β₀, β₁, β₂, τ_p). The scalar index X_MIRA integrates structural complexity across dimensions with a memory kernel. This provides the basis for defining computational events (UTN, §4) and testing predictions (§8).

## 4. U-Transition Nodes and Environmental Gradients

[INSERTION — correction threading] U-transition nodes are the mycelial network's correction mechanism: they are the points where the network's topology changes in response to environmental perturbation, implementing the same principle that LOGOS applies at the conversational level — correction through structural reconfiguration rather than parametric adjustment. The network does not repair by patching; it corrects by reorganising its dimensional structure.

**[INSERTION P1-2]** Because the MIRA framework represents the mycelial network as a time-evolving simplicial complex K(t), topological events — birth and death of connected components, loops, and cavities — are the natural computational primitives. It follows that the elementary unit of mycorrhizal computation is not a signal or a message but a topological transition: a change in the persistence diagram. We define these transitions as U-Transition Nodes.

A U-Transition Node (UTN_topo) is defined operationally:

UTN_topo := {t* : X_MIRA(t*) = 0 and dX_MIRA/dt|_{t*} < 0} (MIRA Eq. 3 — withdrawn [corr.])

[corr.] Eq. 3 cannot be satisfied with non-negative weights: X_MIRA is then never below zero, so it cannot cross zero downward; and it stays strictly positive whenever w₀ > 0, since β₀ ≥ 1. The definition retained is the following: a UTN_topo event at t* is a high-persistence (above 95th percentile) birth-death event in the β₁ persistence diagram of a time-delay embedding of the bioelectric signal S(t) around t*. UTN events are discrete, topologically grounded units of mycorrhizal computation — moments of maximum entropy dissipation where the network’s topological configuration changes irreversibly — providing a formal counterpart to the “words” inferred from fungal spike trains (Adamatzky, 2022).

**Terminology note:** UTN_bio denotes the directly observable bioelectric event — the signal reaching zero potential before repolarisation, as originally defined in the foundational framework (§2). UTN_topo denotes the topological construction above. Prediction M-P1 (§8.4) tests whether UTN_bio and UTN_topo correspond in practice. This correspondence is an empirical conjecture, not a mathematical theorem — it must survive blind triangulation (TELOS) against alternative interpretations of UTN events.

The central environmental prediction:

UTN formation rate ∝ β₁(t) / θ(z) (MIRA Eq. 4)

This predicts that higher-altitude specimens exhibit increased UTN formation rates and higher X_MIRA values, after controlling for species and substrate — the primary quantitative prediction of the MIRA-0 altitudinal transect (M-P2). The reasoning is as follows: because environmental stress increases with altitude (lower temperature, higher UV, reduced oxygen partial pressure), mycorrhizal networks must maintain more redundant communication paths to survive, therefore β₁ increases. However, this reasoning assumes that altitude is a reliable proxy for environmental stress — an assumption that §9.2 examines critically. The gravitational filtering operator θ(z) is treated as an effective environmental filtering parameter summarising how conditions at altitude z influence topological feature formation and persistence, not as a probe of general relativity.

## 5. Speculative Perspectives (contingent on MIRA-0)

[INSERTION — concession] Admittedly, this section is speculative — contingent on MIRA-0 validation that has not yet occurred. We include it because the framework's value lies partly in its generative capacity: if X_MIRA measures what it claims to measure, then these applications follow logically. If MIRA-0 fails, this entire section is discarded — which, for a scientific theory, is the honest outcome.

**[INSERTION P1-4]** The following three perspectives — psilocybin as topological operator, hybrid AGI architecture, and consciousness — are explicitly speculative. They are included not as claims but as falsifiable extensions: each generates predictions that would, if confirmed, extend MIRA’s scope beyond mycology; if refuted, they would leave the core framework intact. The honesty constraint of the LOGOS protocol requires naming this boundary before crossing it.

**[INSERTION P2-2]** The UTN framework above provides the core testable component of MIRA. Nevertheless, the framework has broader implications — for psychedelics, AGI, and consciousness — that extend beyond what MIRA-0 can test.

### 5.1 Psilocybin as Topological Operator

Neuroimaging shows that psilocybin strongly disrupts functional connectivity by desynchronising brain activity (Siegel et al., Nature 2024). [corr.] The published summary of that study does not mention an increase in loop density (β₁); this remains an assumption of the analogy below. Within MIRA, this is formalised as Φ_psi : D_brain → D_mycelium + ε(t), where ε(t) → 0 as psilocybin is eliminated. This notation summarises the idea that psilocybin transiently shifts the brain’s topology toward the distributed, loop-rich regime characteristic of mycorrhizal networks. At this stage, Φ_psi is a formal analogy, not an established mechanism. A rigorous test requires direct comparison between persistence diagrams from MIRA-0 recordings and psilocybin fMRI datasets (future work, MIRA-3).

### 5.2 Hybrid AGI Architecture

MIRA-4 proposes mycorrhizal topological invariants as computational primitives: β₀ as organisational modules; β₁ as associative memory structures; β₂ as volumetric integration regions; τ_p as intrinsic memory horizon. The thermodynamic reward function R_MIRA = −ΔS_substrate + α·ΔX_MIRA balances entropy minimisation against topological complexity maximisation. This remains a conceptual perspective, not implemented.

### 5.3 Consciousness, Memory, and the Observer

MIRA-5 treats consciousness as a relation between the system’s present topological state D(t) and the history of its state transitions encoded in X_MIRA(t). Memory is a topological invariant: the persistence τ_p of past network configurations within current topology. This is formally analogous to, but distinct from, IIT: whereas IIT treats consciousness as instantaneous complexity, MIRA emphasises temporal persistence of structure.

These three extensions share a common limitation: none can be tested until MIRA-0 succeeds. They are not claims but conditional hypotheses — if the core predictions hold, they become worth pursuing; if not, they are withdrawn. A framework that cannot abandon its speculative extensions in the face of negative data is not a framework but an ideology. The contingency is explicit by design.

## 6. Relation to QDCB and the Corrective Architecture

The MIRA framework is the biological layer of a three-layer research programme.

**QDCB bridge (Baillif 2026, arXiv quant-ph):** The consciousness measure C_QDCB = log(1+N) × ρ_entanglement × log(1+τ_c/τ_Planck) assigns higher values to mycelial networks (C_QDCB ~ 1.7) than brains (C_QDCB ~ 0.003) because ρ(mycelium) ~ 10⁻³ >> ρ(brain) ~ 10⁻⁶ [corr.: both densities are treated as assumptions. Buffi et al. measured electrical signals, not quantum entanglement]. We conjecture that ρ_entanglement corresponds to the mean topological persistence τ_p of D(t), making C_QDCB proportional to X_MIRA for fixed substrate. This is testable: if MIRA-0 measures τ_p for multiple species, the rank ordering by τ_p should match the rank ordering by C_QDCB computed from chromophore coherence data. [corr.] The MIRA-0 protocol (§8) records electrical signals and cannot measure ρ(mycelium), an entanglement density.

**Epistemic layer (Baillif 2026, arXiv cs.AI):** The LOGOS/PANTHÉON corrective protocol was used as the methodological framework for developing MIRA across versions. Proxy 4 — the Triangulated Coherence Metric (Baillif 2026, arXiv cs.CL) — was applied to look for ghost concepts and gaps in the text. It measures vocabulary, not validity [corr.]. The corrective architecture is a method, not part of the biological or physical claims.

**[INSERTION P1-3]** The conjecture C_QDCB ∝ X_MIRA for fixed substrate therefore positions MIRA within a broader theoretical landscape: not as a standalone model of fungal computation, but as the biological instantiation of a substrate-independent coherence principle. The frameworks reviewed below each capture part of this landscape. MIRA’s contribution is the topological operationalisation — the claim that persistent homology, not electrical activity alone, is the correct mathematical language for distributed biological intelligence.

## 7. Positioning Relative to Existing Frameworks

[INSERTION — falsification threading] Unlike IIT and Orch-OR, MIRA specifies five falsifiable predictions (§8.4). This is not a rhetorical move — it is the framework's primary epistemic commitment. If M-P1 (correspondence between UTN_bio and β₁ events) is refuted by MIRA-0 field data, the topological claim is dead regardless of the framework's theoretical elegance. The framework's value therefore rests entirely on the specificity of its predictions and the feasibility of testing them.

MIRA differs from existing frameworks in two specific ways: it uses topological invariants rather than information-theoretic measures, and it generates predictions testable with low-cost hardware [corr.: the figure of EUR 100 is withdrawn; an earlier project estimate was EUR 1,900 to 3,900]. However, it shares structural features with several traditions, and the distinctions matter because they determine which empirical results would support MIRA and which would support alternatives.

| Framework | Core claim | Relation to MIRA |
| --- | --- | --- |
| IIT (Tononi 2004) | Consciousness = Φ | X_MIRA is temporal-topological analogue. Processual vs. structural. |
| Orch-OR (Penrose-Hameroff) | Gravitational quantum collapse | MIRA borrows discrete-threshold structure. Entirely classical; no quantum claims. |
| Fungal language (Adamatzky 2022) | Spike patterns encode language | UTN = topological formalisation of fungal “words”. Direct extension. |
| Precision Principle (Roy 2025) | P(z) = C(z) − α·R(z) | X_MIRA analogous. MIRA adds topological dimensionality. |
| CFT (Spivack 2025) | Ψ = κ·Ω^(3/2) above threshold | X_MIRA replaces power law with persistence kernel. Substrate-specific. |

**[INSERTION P2-1]** In summary, MIRA is positioned as a topological alternative to the graph-theoretic and information-theoretic frameworks reviewed above. However, all positioning is provisional until empirical data discriminates between approaches. The MIRA-0 protocol below tests whether persistent homology captures patterns in fungal bioelectric data that simpler methods miss.

## 8. MIRA-0: The Empirical Test

The empirical test is designed to falsify the framework's core claim: that mycelial networks implement distributed intelligence measurable through topological invariants. Because the claim is topological rather than neural, the test requires persistent homology rather than spike-train analysis. The protocol therefore combines field collection, bioelectric recording, and TDA analysis — each step producing data that either supports or refutes a specific prediction.

The preceding sections define what MIRA predicts. This section specifies how to test those predictions, because a framework without a concrete protocol is a framework without accountability. The core measurement — whether topological persistence correlates with environmental energy gradients — is fundamentally a question about entropy dissipation in biological networks.

### 8.1 Field Collection

MIRA-0 will sample at least five endemic fungal species along an altitudinal transect in Belouve rainforest (600–1,500 m a.s.l., La Réunion Island, planned for March 2026; no data are reported here [corr.]). The plateau itself lies around 1,300 m, so the lower part of the transect requires sites outside Belouve [corr.]. GPS coordinates, altitude, substrate type, and photographic documentation will be recorded per specimen. Species identification will use iNaturalist community validators (minimum 3 expert confirmations), supplemented by morphological characterisation.

### 8.2 Bioelectric Recording

The honesty constraint applies with particular force at this stage: bioelectric recordings of mycelial networks are noisy, low-amplitude signals that could be interpreted as evidence for almost any hypothesis if the analysis pipeline is sufficiently flexible. The protocol's integrity depends on specifying the analysis pipeline before collecting the data — naming what we expect to find, and what finding would kill the hypothesis, before the measurement begins.

Setup is adapted from the PCB-based protocol of Buffi et al. (iScience, 2025) [corr.]: differential electrode arrays, Faraday shielding (grounded metal enclosure), 16-bit ADC, Raspberry Pi 4B, 1 kHz sampling rate. Each specimen: 72-hour continuous recording at 22 ± 1°C and 85 ± 5% RH. UTN_bio candidates detected online by the condition S(t) ≈ 0 and dS/dt < −threshold.

### 8.3 TDA Analysis Pipeline

Post-recording analysis in five steps: (1) time-delay embedding of S(t) to reconstruct state space; (2) Vietoris-Rips persistence computation (Ripser); (3) extraction of Betti curves β₀(t), β₁(t), β₂(t) and mean persistence τ_p(t); (4) computation of X_MIRA(t) and detection of UTN_topo events; (5) statistical analysis: X_MIRA vs. altitude (M-P2), UTN vs. β₁ (M-P1), Wasserstein distances between species (M-P3), weight fitting (M-P4).


The bioelectric recording protocol thus provides the raw signal; the TDA pipeline transforms it into topological invariants. The falsifiable predictions that follow specify exactly which patterns in these invariants would confirm or refute the framework — because a measurement protocol without falsification criteria is data collection, not science. What does not survive these predictions is destroyed.

### 8.4 Falsifiable Predictions

Each prediction is designed for blind triangulation: an independent researcher with access to the raw data but no knowledge of MIRA's framework should be able to compute the Betti numbers, persistence diagrams, and Wasserstein distances, and determine whether the predictions hold. If the predictions require knowledge of the framework to be confirmed, they are not falsifiable — they are circular.

- **M-P5** (Self-organised criticality): Inter-UTN intervals follow a power law P(τ) ~ τ^(−α) with α ∈ [1.5, 2.5]. Test: power-law fitting by maximum likelihood (Clauset et al., 2009); rejection of Poisson alternative by likelihood ratio test (p < 0.01). This prediction is independent of parameters wₖ and τₖ and would indicate non-random timing. [corr.] Rejecting a Poisson process is not enough to establish a power law, which must also be compared with alternatives such as a log-normal; and a power law alone does not demonstrate information processing.

- **M-P1** (UTN-TDA identity): UTN_bio events correspond to high-persistence β₁ birth-death events (r > 0.7, p < 0.05).

- **M-P2** (Environmental gradient): X_MIRA shows positive association with collection altitude in a mixed-effects regression controlling for species identity, temperature, humidity, soil pH, and substrate moisture (β > 0, p < 0.05).

- **M-P3** (Species topological identity): Persistence-diagram distances cluster by species identity (PERMANOVA p < 0.05).

- **M-P4** (β₁ primacy): A constrained model fixing w₁ = 1, w₀ = w₂ = 0 fits the UTN event time series no worse than the full model (ΔAIC < 2).

**Falsification:** Failure of M-P1 or M-P5 would falsify the core framework. Failure of M-P2 alone would require revision of the environmental filtering hypothesis but would not falsify the topological computation claim.

**[INSERTION P1-5]** If predictions M-P1 through M-P5 are confirmed, they would support the hypothesis that mycorrhizal networks perform topological computation measurable by persistent homology; they would not prove it [corr.]. If they fail, the failure pattern identifies which component of the framework is wrong: M-P1 failure invalidates the UTN correspondence, M-P2 failure invalidates the altitudinal gradient hypothesis, and M-P3 failure invalidates species-specific topology [corr.]. The discussion below evaluates the framework’s strengths and limitations in light of these falsification boundaries.

## 9. Discussion

The predictions above define what MIRA claims. This section examines whether those claims are defensible, where they are weakest, and what comes next. The framework’s strengths and limitations are assessed against the same standard it applies to others: specificity, falsifiability, and operational feasibility.

### 9.1 Strengths

The primary strength is the specificity of its empirical predictions. Unlike IIT, which has been criticised for non-falsifiability, MIRA generates quantitative predictions testable with low-cost hardware [corr.] and open-source software. The choice of La Réunion provides a natural experimental gradient not replicable in any controlled laboratory. Endemic species never previously characterised electrophysiologically constitute a unique biological resource.

### 9.2 Limitations

[INSERTION — honnêteté + destruction] A deeper limitation is epistemological. The framework may be an elegant confabulation — topologically coherent but biologically false. The honesty constraint requires naming this possibility before developing the theory further. What does not survive MIRA-0 is eliminated, not archived — because archiving failed frameworks is the accumulation pattern that LOGOS is designed to prevent.

The most significant constraint is the absence of data. Every claim in this paper is a bet that MIRA-0 will validate — and the bet could lose. The weights wₖ in X_MIRA are free parameters; until fitted to real recordings, the equation provides a scaffold, not a prediction. The X = f(D,T) intuition (§2) and the X_MIRA operationalisation (§3) are related by analogy, not derivation — a mathematician would object that no formal map connects them. The conjecture that τ_p corresponds to ρ_entanglement (§6) may not survive its first measurement; chromophore coherence and topological persistence are measured by different instruments and may capture different phenomena. Finally, altitude (§4) is a proxy for the environmental variables that actually matter — temperature, humidity, soil chemistry — and θ(z) bundles them without disentangling their individual contributions.

### 9.3 Roadmap

March–April 2026: MIRA-0 field collection (Belouve). Hardware assembly. May–June 2026: 72-hour bioelectric recordings. TDA pipeline deployment. July 2026: Full dataset analysis. M-P1 to M-P5 hypothesis testing. Paper submitted to bioRxiv. Late 2026: MIRA-3 released if M-P5 test supported. Collaboration sought with Buffi/Junier (Neuchâtel) and Adamatzky (UWE Bristol). 2027: MIRA-4 (AGI architecture) released following empirical grounding.

## 10. Conclusion

[INSERTION — résumé + conclusion argumentative] In summary, MIRA proposes that mycelial networks implement distributed intelligence measurable through topological invariants — Betti numbers, persistence diagrams, and Wasserstein distances — rather than through neural analogies. This topological approach is worth testing because it is falsifiable [corr.]: five predictions specify what would kill the framework, and MIRA-0 provides the empirical test.

[corr.] The hypothesis is that mycorrhizal networks implement a form of distributed topological computation that could be indexed by X_MIRA(t) = Σₖ βₖ·wₖ·exp(-t/τₖ) and tested by 72-hour bioelectric recording of endemic species. If confirmed, persistent homology would offer a bridge between fungal electrophysiology and distributed intelligence theory. The framework is falsifiable (M-P1, M-P5) and positioned within a broader research programme linking biological computation (MIRA), quantum coherence (QDCB), and epistemic methodology (LOGOS/PANTHÉON). [corr.] The innovation score I = ½sin(2θ) between MIRA and QDCB (θ ≈ 45°) is not validated and is not evidence for either framework.

**Core hypothesis in one sentence [corr.]:** Mycorrhizal networks may perform distributed topological computation indexed by X_MIRA, whose elementary primitives (UTN events) are high-persistence β₁ birth-death events in persistent homology — testable by 72-hour bioelectric recording of five endemic species at Belouve forest, La Réunion Island.

## References

Adamatzky, A. (2022). Language of fungi derived from their electrical spiking activity. Royal Society Open Science, 9, 211926. Baillif, N. (2026). QDCB v8 — Quantum Decoherence as Dimensional Coherence Bridge. arXiv quant-ph. All Rights Reserved. Baillif, N. (2026). Cyclic Corrective Architecture for Human-LLM Distributed Cognition, v6. arXiv cs.AI. All Rights Reserved. Baillif, N. (2026). Triangulated Coherence Metric v3. arXiv cs.CL. All Rights Reserved. Buffi, M. et al. (2025). Detection of electrical signals in fungal mycelia in response to external stimuli. iScience, 28(10), 113484 [corr.]. Buffi, M., Bindschedler, S., & Junier, P. (2025). Electrical signalling in fungi. FEMS Microbiology Reviews, 49(1), fuae031. Carlsson, G. (2009). Topology and data. Bulletin of the AMS, 46(2), 255–308. Clauset, A., Shalizi, C.R., & Newman, M.E.J. (2009). Power-law distributions in empirical data. SIAM Review, 51(4), 661–703. Fusi, S., Drew, P.J., & Abbott, L.F. (2005). Cascade models of synaptically stored memories. Neuron, 45(4), 599–611. Karst, J., Jones, M.D., & Hoeksema, J.D. (2023). Positive citation bias and overinterpreted results lead to misinformation on common mycorrhizal networks in forests. Nature Ecology & Evolution, 7(4), 501–511. Roy, R. et al. (2025). The precision principle: driving biological self-organization. Frontiers in Network Physiology, doi:10.3389/fnetp.2025.1678473 [corr.]. Siegel, J.S. et al. (2024). Psilocybin desynchronizes the human brain. Nature, 632, 131–138. Simard, S.W. et al. (1997). Net transfer of carbon between ectomycorrhizal tree species. Nature, 388, 579–582. Spivack, N. (2025). Consciousness Field Theory. Online draft, novaspivack.com [corr.: the arXiv number given in April could not be confirmed]. Tegmark, M. (2015). Consciousness as a state of matter. Chaos, Solitons & Fractals, 76, 238–270. Tononi, G. (2004). An information integration theory of consciousness. BMC Neuroscience, 5, 42.