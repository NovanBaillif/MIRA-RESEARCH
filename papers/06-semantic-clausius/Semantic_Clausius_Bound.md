# Le Pont de Landauer Sémantique

## De l'effacement fonctionnel à la contrainte thermodynamique

### Document de travail — Novan Baillif — MIRA Research — Avril 2026, corrigé le 25 décembre 2026 (§7 et §8)

---

## 1. La question

Le protocole LOGOS dissipe-t-il de l'entropie au sens de Landauer, ou utilise-t-il la thermodynamique comme métaphore ?

Le principe de Landauer (1961) stipule que l'effacement irréversible d'un bit d'information produit une dissipation minimale de chaleur Q ≥ kT·ln2. La question est de savoir si l'exclusion d'une proposition du Seed dans un cycle PANTHÉON constitue un "effacement" au sens de Landauer — et donc si la contrainte de Clausius sémantique S ≥ −ln(C) est une conséquence physique ou une régularité empirique sans fondement thermodynamique.

## 2. L'argument pour le pont

### 2.1 La frontière du système

Landauer s'applique à un système défini. La question critique est : quel système ?

**Option A : le modèle seul.** Le LLM n'a pas de mémoire persistante. Chaque inférence repart du contexte complet. Rien n'est jamais effacé dans les poids du modèle. → Landauer ne s'applique pas.

**Option B : le couple (humain + LLM + Seed).** Le Seed est la mémoire persistante du couple entre les sessions. Quand la Fonction 5 (Détruire) exclut une proposition du Seed, cette proposition est perdue pour le système — le cycle suivant ne la verra pas. L'humain pourrait la reconstruire de mémoire, mais le couple comme système ne la possède plus. → L'effacement est réel au niveau du système.

**Option C : le couple + environnement.** Si l'humain se souvient de la proposition, elle n'est pas effacée — elle est transférée de la mémoire du couple à la mémoire individuelle de l'humain. Ce n'est pas un effacement mais un export. → Landauer ne s'applique que si l'humain oublie aussi.

Le choix de la frontière détermine si Landauer s'applique. Ce choix n'est pas arbitraire — il dépend de ce qu'on considère comme le "système" dont on mesure l'entropie.

### 2.2 L'effacement fonctionnel

Si on retient l'Option B (le couple comme système), alors l'exclusion du Seed est un effacement fonctionnel :

- **Avant** : le Seed contient N propositions, codant k bits d'information.
- **Après Détruire** : le Seed contient N−m propositions, codant k−j bits.
- **Bits effacés** : j bits sont irréversiblement perdus pour le système (le couple ne les verra plus au cycle suivant).
- **Coût Landauer minimal** : Q ≥ j·kT·ln2.

Ce coût est physiquement réel — il correspond à l'énergie dépensée par le processeur pour générer le texte qui a ensuite été exclu. Le GPU qui a produit les propositions détruites a consommé de l'énergie ; les propositions détruites ne sont pas récupérables sans re-dépenser cette énergie.

### 2.3 Le pont formel

Si l'effacement fonctionnel est un effacement au sens de Landauer, alors :

- σ (entropie de Shannon par token) mesure l'incertitude sur le token suivant.
- La somme S = Σσ mesure l'entropie totale traitée par le système.
- L'effacement de propositions (Détruire) réduit l'espace des états du Seed.
- La contrainte S ≥ −ln(C) dit que la cohérence cumulée C ne peut pas augmenter sans dissipation d'entropie S — ce qui serait une conséquence du second principe via Landauer.

## 3. L'argument contre le pont

### 3.1 L'irréversibilité est protocole, pas physique

Landauer exige l'irréversibilité physique — l'information doit être détruite de manière à ce qu'aucun processus physique ne puisse la récupérer. Dans LOGOS :

- La proposition "détruite" est toujours dans l'historique de la conversation (si l'humain ne le supprime pas).
- Le modèle pourrait la régénérer si on le lui demandait.
- L'humain pourrait la citer de mémoire.
- L'exclusion du Seed est une décision de protocole, pas une opération physique irréversible.

Analogie : mettre un livre dans un tiroir n'est pas l'effacer. Le retirer de la bibliothèque visible ne détruit pas l'information — il la rend inaccessible dans un contexte particulier.

### 3.2 Shannon ≠ Boltzmann

L'entropie de Shannon mesure l'incertitude sur les tokens. L'entropie de Boltzmann mesure le nombre de micro-états d'un système physique. Le fait que les deux utilisent la même formule (H = −Σp·log p) ne signifie pas qu'elles mesurent la même chose. La connexion entre les deux passe par Landauer, mais Landauer exige un système physique avec des états discrets effaçables — pas un flux de tokens dans un réseau de neurones.

### 3.3 Le coût GPU n'est pas le coût de Landauer

L'énergie consommée par le GPU pour générer les propositions détruites est réelle, mais elle n'est pas le coût de Landauer. Le coût de Landauer est kT·ln2 ≈ 3×10⁻²¹ joules par bit à température ambiante. Le GPU consomme ~10⁻¹⁰ joules par opération — soit 10¹¹ fois le minimum de Landauer. L'écart est si énorme que le coût de Landauer est physiquement négligeable. Le coût réel de la "dissipation" dans LOGOS est computationnel (temps GPU, tokens traités), pas thermodynamique.

## 4. Ce que les données d'aujourd'hui montrent

### 4.1 La borne S ≥ −ln(C) tient (35/35)

La contrainte de Clausius sémantique a été testée sur 35 mesures formelles (10 segments × 2 modèles + 6 segments de cycle + 9 segments supplémentaires). Elle n'a jamais été violée. Mais elle n'a jamais été non plus proche de la violation — les marges vont de 149 à 558 bits. La borne est peut-être trop lâche pour être informative.

### 4.2 A = δ×σ mesure la novelty relative

La métrique A ne mesure pas le "travail sémantique" au sens thermodynamique — elle mesure combien un texte déplace dans l'espace des embeddings que le modèle n'a pas vu pendant l'entraînement. C'est une propriété de la relation texte-modèle, pas une propriété physique du texte.

### 4.3 Le cycle PANTHÉON dissipe

Le cycle d'aujourd'hui a dissipé A sur 2/3 papiers (MIRA Cyclic −15.2%, Lexical Field −0.3%) et enrichi 1/3 (Metric Triangulated +9.2%). Le pattern est cohérent : retirer des métaphores baisse A, ajouter des données empiriques monte A. Ceci est compatible avec une interprétation thermodynamique (dissipation = réduction d'entropie) mais aussi avec une interprétation purement informationnelle (correction = remplacement de contenu spéculatif par du contenu standard).

## 5. Ce qui manque pour le pont

### 5.1 Une définition formelle de l'effacement

Pour que Landauer s'applique, il faut définir précisément :
- Quel est le registre physique dont les bits sont effacés ?
- Quelle est l'opération physique qui constitue l'effacement ?
- Quelle est la preuve que cette opération est irréversible ?

Résolution : Kénose (fonction 12) inclut désormais SABBAT — l'effacement irréversible des propositions KILLED par Détruire. Le protocole exige que les propositions détruites ne soient pas conservées : pas de backup, pas d'archive, conversation tronquée. Le registre est le Seed (un fichier texte). L'opération est la suppression permanente de lignes. L'irréversibilité est garantie par le protocole : l'opérateur ne conserve pas de copie. L'effacement est physiquement irréversible au niveau du système (le couple humain + LLM + Seed).

Avec SABBAT intégré dans Kénose, la chaîne est fermée :
- Détruire (5) → marque KILLED
- Kénose (12) → filtre le Seed + SABBAT efface irréversiblement les KILLED
- L'effacement est physique → Landauer s'applique → S ≥ −ln(C) est un théorème

### 5.2 Une mesure du coût en bits

Quand Détruire supprime une proposition de N tokens, combien de bits sont effacés ? Ce n'est pas simplement N×log2(vocab_size) — c'est l'information mutuelle entre la proposition et le reste du Seed. Si la proposition est redondante avec d'autres propositions du Seed, son effacement détruit peu d'information. Si elle est unique, son effacement détruit beaucoup.

La mesure : I(proposition; Seed\proposition) = H(proposition) − H(proposition | Seed\proposition)

Ceci est calculable avec un modèle : générer la proposition conditionnellement au Seed sans elle, et mesurer la perplexité. Si la perplexité est basse, la proposition était redondante. Si elle est haute, la proposition était irremplaçable.

### 5.3 Un test expérimental

Le test décisif : prendre un cycle PANTHÉON où Détruire supprime k propositions. Calculer l'information mutuelle totale des propositions supprimées. Vérifier si la dissipation mesurée (S) est proportionnelle à cette information mutuelle. Si S ∝ I(supprimé; conservé), le pont Landauer est empiriquement fondé. Si S est indépendant de I, la dissipation est un artefact du protocole, pas une conséquence thermodynamique.

## 6. Verdict honnête

Le pont de Landauer n'est pas établi. Les données sont compatibles avec une interprétation thermodynamique mais ne l'exigent pas. La borne S ≥ −ln(C) est une régularité empirique qui pourrait être :

**(a)** une conséquence du second principe appliqué via Landauer au système couple — auquel cas c'est un théorème et sa violation est impossible.

**(b)** une propriété statistique de la distribution des tokens dans les LLM — auquel cas c'est un fait empirique qui pourrait être violé par un modèle suffisamment atypique.

**(c)** un artefact de la définition de S et C — auquel cas c'est une tautologie déguisée en contrainte.

Distinguer (a), (b), et (c) nécessite le test expérimental du §5.3.

## 7. Résultat expérimental (§5.3 exécuté)

**Avertissement (25 décembre 2026) :** les interprétations des §7 et §7.2 sont celles d'avril, sur 5 propositions. Le §7.3 les étend à 35 propositions et les corrige : la corrélation entre I et A vient de la construction des deux mesures.

Le test du §5.3 a été exécuté sur le cycle réel v5→v6. Cinq propositions détruites pendant le cycle (définition de ω = δ/σ, deux analogies thermodynamiques, le concept d'innovation, la hiérarchie ω/Proxy 4) ont été mesurées par leur information mutuelle I avec le Seed survivant.

Résultats : I moyen = +0.009 (partiellement redondant). Deux propositions (les analogies Prigogine/Tononi et "energy conservation") étaient UNIQUES (I < −0.5) — leur information est irréversiblement perdue pour le système. Une proposition ("innovation = conservation × destruction") était REDONDANTE (I = +0.52) — le Seed contient déjà cette information sous la forme "communicative fertility."

La corrélation entre I (information mutuelle) et A (novelty relative) est r = +0.94, p = 0.019 (N = 5, significatif). Les propositions les plus nouvelles pour le modèle (A élevé) sont celles dont l'information est déjà dans le Seed (I positif = redondance). Les propositions les plus familières au modèle (A bas = les métaphores) sont celles qui sont vraiment effacées (I négatif = information perdue).

Interprétation : le cycle ne détruit pas au hasard. Il cible l'information familière au modèle (les métaphores que le modèle connaît de son entraînement) et conserve l'information nouvelle (les résultats empiriques que le modèle n'a jamais vus). La dissipation est proportionnelle à l'information mutuelle — c'est le premier lien empirique entre la dissipation opérationnelle de LOGOS et la théorie de l'information.

### 7.2 Test SABBAT (effacement irréversible exécuté)

SABBAT a été exécuté sur le cycle v5→v6. Résultats: 5 propositions KILLED, 324 bits Shannon effacés, coût Landauer minimal Q ≥ 9.30×10⁻¹⁹ J (à T=300K). A augmente de +31.7% après effacement (1.861 → 2.452) : le Seed survivant est plus novel que l'original parce que SABBAT a supprimé ce que le modèle connaissait (les métaphores thermodynamiques, I < 0) et conservé ce qu'il ne connaissait pas (les résultats empiriques, I > 0). Sur les 5 propositions: 2 UNIQUES (information irréversiblement perdue — les analogies Prigogine/Tononi et "energy conservation"), 3 REDONDANTES (information survit dans le Seed sous une autre forme — ω remplacé par A, "innovation" remplacé par "communicative fertility"). Clausius S ≥ −ln(C) tient avant et après l'effacement. Le théorème conditionnel (§8) est satisfait sur les deux états du système.

### 7.3 Extension à 35 propositions et correction

Le test a été étendu en avril 2026 à 35 propositions : 15 détruites (KILLED) et 20 conservées (SURVIVED). Les mesures par proposition sont dans `data/results/sabbat_35_items.csv`.

| Mesure | N = 5 | N = 35 |
|---|---|---|
| Corrélation I × A | r = 0.94, p = 0.019 | r = 0.68, p < 0.0001, IC 95 % [0.45, 0.83] |
| Corrélation I × S (entropie totale de la proposition) | r = −0.26, p = 0.68 | r = 0.15, p = 0.39 |
| I moyen des détruites | +0.009 | +0.569 |
| I moyen des conservées | non mesuré | +1.032 |
| Écart détruites / conservées | non mesuré | p = 0.073, non significatif |

L'intervalle est calculé par la transformation de Fisher ; le fichier d'avril donnait [0.43, 0.93] par une approximation symétrique.

| Statut (seuil ±0.3) | Redondantes | Partielles | Uniques |
|---|---|---|---|
| Détruites (15) | 10 | 4 | 1 |
| Conservées (20) | 18 | 2 | 0 |

**La corrélation I × A est un artefact de construction.** Dans le protocole, I = σ_seul − σ_cond et A = δ × σ_seul : les deux grandeurs contiennent σ_seul. De plus, σ_cond a été moyenné sur le Seed et la proposition ensemble, pas sur la proposition seule. Il varie donc très peu (de 4.26 à 4.53 bits), et I se réduit presque à σ_seul (r = 0.997).

Deux contrôles le confirment. En mélangeant au hasard les δ entre les propositions, on obtient en moyenne r = 0.72 (20 000 tirages, 95 % entre 0.60 et 0.82) : la valeur observée, 0.68, n'a rien de particulier. À σ_seul constant, la corrélation entre I et A disparaît (r partiel = −0.24, p = 0.17).

**Ce que ce test permet de dire :**

- La proportionnalité S ∝ I n'est pas établie : la corrélation directe entre I et S est faible et non significative.
- Le tri entre propositions détruites et conservées n'est pas expliqué par I au seuil de 5 %. La tendance va vers des conservées plus redondantes que les détruites.
- I, tel que calculé ici, n'est pas une information mutuelle au sens du §5.2.

**Test à refaire :** calculer σ_cond sur les seuls tokens de la proposition, placés après le Seed, puis comparer à une grandeur qui ne contient pas σ_seul.

### 7.4 Statut du pont

L'hypothèse (b) — régularité statistique — reste compatible avec les données, mais le test du §5.3 ne l'appuie pas : le lien annoncé entre dissipation et information est un artefact (§7.3). La connexion à Landauer (Q ≥ kT·ln2) n'est pas établie — l'effacement est fonctionnel (exclusion du Seed), pas physique (destruction irréversible de bits dans un registre matériel). Le pont reste une analogie, sans appui empirique à ce stade ; la borne de Clausius sémantique elle-même est un théorème conditionnel.

## 8. Théorème (Borne de Clausius Sémantique)

**Énoncé.** Pour toute séquence de tokens avec σᵢ ≥ 1 bit (filtrage des tokens déterministes), la borne S ≥ −ln(C) tient dès que (condition suffisante, non nécessaire : voir §8.1) la moyenne géométrique des déplacements cosinus satisfait (Πδᵢ)^(1/N) ≥ e⁻¹ ≈ 0.368.

**Preuve.**

S ≥ −ln(C) ⟺ Σσᵢ ≥ Σln(σᵢ) − Σln(δᵢ) ⟺ Σ(σᵢ − ln σᵢ) + Σln(δᵢ) ≥ 0.

Lemme : ∀x > 0, x − ln(x) ≥ 1. Preuve : f(x) = x − ln(x), f'(x) = 1 − 1/x = 0 ⟹ x = 1, f''(x) = 1/x² > 0 ⟹ minimum global à x = 1, f(1) = 1. ∎

Comme σᵢ ≥ 1 (filtrage), σᵢ − ln(σᵢ) ≥ 1 pour tout i. Donc Σ(σᵢ − ln σᵢ) ≥ N. La borne S ≥ −ln(C) tient dès que N + Σln(δᵢ) ≥ 0, c'est-à-dire (Πδᵢ)^(1/N) ≥ e⁻¹. ∎

**Correction (25 décembre 2026) :** la moyenne arithmétique ne suffit pas. L'inégalité AM ≥ GM donne mean(δ) ≥ geom_mean(δ) : mean(δ) ≥ e⁻¹ n'entraîne donc pas geom_mean(δ) ≥ e⁻¹. Contre-exemple : si δ vaut 0.01 et 0.99 en alternance et si σ = 1, alors mean(δ) = 0.5, mais S = 1 par token et −ln(C) ≈ 2.31 par token ; la borne est violée. La valeur mean(δ) ≈ 0.5 observée sur 35 mesures ne prouve donc pas la condition du théorème. La borne elle-même a été vérifiée directement sur ces mesures (§4.1).

**Interprétation :** la borne de Clausius sémantique n'est pas une analogie thermodynamique. C'est un théorème conditionnel, dont la condition porte sur la moyenne géométrique des δ. La borne est violable en théorie (un modèle qui répète le même token indéfiniment produirait δ → 0) ; aucune violation n'a été observée sur les textes mesurés. La connexion à Landauer (Q ≥ kT·ln2) reste non établie — le théorème opère au niveau information-théorique (Shannon), pas au niveau thermodynamique (Boltzmann). Mais la borne elle-même est prouvée, pas conjecturée.

### 8.1 Boundary test (condition de violation)

La condition suffisante du théorème (geom_mean(δ) ≥ e⁻¹) a été testée sous conditions limites. Un texte purement répétitif ("the cat sat on the mat" × 30) produit δ = 0.314 < 1/e = 0.368 — la condition du théorème est VIOLÉE. Cependant, la borne S ≥ −ln(C) tient quand même (S = 53.6, −ln(C) = 26.4, marge = 27.2 bits). Sur 140 mesures totales (133 segments + 7 boundary), zéro violation de la borne. La condition δ ≥ 1/e est suffisante mais pas nécessaire — la vraie frontière de violation est plus basse que ce que le théorème exige. Le théorème n'est pas une tautologie (la condition peut échouer) mais la borne elle-même semble être une propriété quasi-universelle du traitement de texte par les LLM.

**Statut mis à jour :** l'hypothèse (a) du §6 — conséquence du second principe via Landauer — n'est pas prouvée. Mais l'hypothèse (c) — tautologie déguisée — est réfutée : la borne n'est pas triviale, elle est conditionnelle à δ ≥ 1/e, et cette condition est falsifiable (un modèle répétitif la violerait).

Le protocole LOGOS peut être appliqué sans le pont. [corr.] La version d'avril ajoutait que ses outils étaient validés ; les tests ne le montrent pas. Le test PubMed (p = 0.008) compare des groupes de types et de périodes différents : il ne montre pas une détection de fraude (*Quintilian Grid*, avis de correction). Les mesures de A concordent entre deux modèles (r = 0.954, N = 10), ce qui montre leur stabilité, pas leur justesse. Sur trois papiers, un cycle PANTHÉON change A de −0,05 en moyenne : aucune amélioration des textes n'est montrée. Enfin, le score de cohérence lexicale monte aussi avec des mots vides de sens (*Lexical Field Coherence Metric*, §4.5). La question du pont est théorique : elle concerne ce que LOGOS *est*. Ce que LOGOS *fait* reste à établir par des tests.

## Références

Landauer, R. (1961). Irreversibility and heat generation in the computing process. IBM Journal of Research and Development, 5(3), 183–191.

Bennett, C.H. (1982). The thermodynamics of computation — a review. International Journal of Theoretical Physics, 21(12), 905–940.

Shannon, C.E. (1948). A mathematical theory of communication. Bell System Technical Journal, 27(3), 379–423.

Baillif, N. (2026). Cyclic Corrective Architecture for Human-LLM Distributed Cognition, v6. MIRA Research.

Kolchinsky, A. & Wolpert, D.H. (2018). Semantic information, autonomous agency and non-equilibrium statistical physics. Interface Focus, 8(6).
