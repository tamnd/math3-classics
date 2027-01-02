---
work: noether-idealtheorie
section: 8
title: "§ 7. Uniqueness of the isolated ideals"
lang: en
translator: Claude Opus 5.6
source_hash: 7034fc4818682fb5
---

[]{#b1} *Definition VI. If the shortest representation $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]$ is reduced with respect to $\mathfrak{L}$, then $\mathfrak{R}$ is called an isolated ideal if no associated prime ideal of $\mathfrak{R}$ divides an associated prime ideal of $\mathfrak{L}$*, in other words, *if $\mathfrak{L}$ is relatively prime to $\mathfrak{R}$.*

[]{#b2} Accordingly the representation $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]$ satisfies the conditions of the representation $\mathfrak{M}=[\mathfrak{R}_i,\mathfrak{L}_i]$ in Lemma V, and with Lemma V it is proved:

[]{#b3} *Lemma VI. If $\mathfrak{R}$ is an isolated ideal of the shortest representation $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]$, reduced with respect to $\mathfrak{L}$, then the representation is also reduced with respect to $\mathfrak{R}$.*

[]{#b4} Since for isolated ideals we thus have a reduced representation, the associated prime ideals that occur in the decomposition of $\mathfrak{R}$ and $\mathfrak{L}$ into *irreducible* ideals together make up the uniquely determined associated prime ideals that occur in the corresponding decomposition of $\mathfrak{M}$.

[]{#b4a} So no prime ideal of $\mathfrak{R}$ that belongs to the decomposition into irreducible ideals divides the remaining prime ideals that belong to the corresponding decomposition of $\mathfrak{M}$. If conversely this condition is satisfied, and if $\mathfrak{R}$ occurs in at least one representation $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]$ reduced with respect to $\mathfrak{R}$, and hence also in a reduced representation $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}^*]$, then $\mathfrak{R}$ is isolated by Definition VI. From this there results the following definition, which does not depend on the special complement $\mathfrak{L}$:

[]{#b5} *Definition VIa. $\mathfrak{R}$ is called an isolated ideal if the prime ideals of $\mathfrak{R}$ that belong to the decomposition into irreducible ideals do not divide the []{.pb n=50}remaining prime ideals that belong to the corresponding decomposition of $\mathfrak{M}$, and if $\mathfrak{R}$ occurs in at least one representation $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]$ reduced with respect to $\mathfrak{R}$*[^30].

[]{#b6} Now let

$$
\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]=[\bar{\mathfrak{R}},\bar{\mathfrak{L}}]
$$ {#f1}

[]{#b7 .cont} be two representations of $\mathfrak{M}$ by isolated ideals $\mathfrak{R}$ and $\bar{\mathfrak{R}}$ and complements $\mathfrak{L}$ and $\bar{\mathfrak{L}}$, such that the associated prime ideals of $\mathfrak{R}$ and $\bar{\mathfrak{R}}$ agree. If one replaces $\mathfrak{L}$ and $\bar{\mathfrak{L}}$ by divisors $\mathfrak{L}^*$ and $\bar{\mathfrak{L}}^{*}$ such that the representations become reduced, then the associated prime ideals of $\mathfrak{L}^*$ and $\bar{\mathfrak{L}}^{*}$ thus also agree; so by Theorem XI $\mathfrak{L}^*$ is relatively prime to $\bar{\mathfrak{R}}$, and $\bar{\mathfrak{L}}^{*}$ relatively prime to $\mathfrak{R}$. Because

$$
\mathfrak{R}\cdot\mathfrak{L}^*\equiv0(\bar{\mathfrak{R}});
\qquad
\bar{\mathfrak{R}}\bar{\mathfrak{L}}^{*}\equiv0(\mathfrak{R})
$$ {#f2}

[]{#b8 .cont} we thus have

$$
\mathfrak{R}\equiv0(\bar{\mathfrak{R}});
\qquad
\bar{\mathfrak{R}}\equiv0(\mathfrak{R});
\qquad
\mathfrak{R}=\bar{\mathfrak{R}};
$$ {#f3}

[]{#b9 .cont} so isolated ideals are determined *uniquely* by the associated prime ideals. This gives in particular a sharpening of Theorems VII and IX on the decomposition into irreducible and into largest primary ideals, where by the supplement to Theorem IX only a shortest representation need be assumed. To sum up, we have:

[]{#b10} *Theorem XIII. In every shortest representation of an ideal as the least common multiple of irreducible (or largest primary) ideals, the isolated irreducible (or largest primary) ideals are uniquely determined; the ambiguity concerns only the non-isolated irreducible (or largest primary) ideals*[^31]. *In general, the isolated ideals are uniquely determined by the associated prime ideals.*

[]{#b11} If in such a shortest representation by irreducible (or largest primary) ideals the ideals $\mathfrak{B}_i$ (or $\mathfrak{Q}_j$) are non-isolated, then by definition the complements $\mathfrak{A}_i$ (or $\mathfrak{L}_j$) are divisible by $\mathfrak{P}_i$ (or $\mathfrak{P}_j$). So we have

$$
\mathfrak{A}_i^{\varrho_i}\equiv0(\mathfrak{B}_i)
\qquad \text{or} \qquad
\mathfrak{L}_j^{\sigma_j}\equiv0(\mathfrak{Q}_j).
$$ {#f4}

[]{#b12} From the fact that these relations are satisfied it follows conversely that $\mathfrak{P}_i$ (or $\mathfrak{P}_j$) divides at least one associated prime ideal of the complement, and hence, by the []{.pb n=51}supplement to Theorem IX, also an associated prime ideal of the divisor $\mathfrak{L}_j^*$ of $\mathfrak{L}_j$ that gives a representation reduced with respect to $\mathfrak{L}_j^*$; so $\mathfrak{B}_i$ (or $\mathfrak{Q}_j$) are non-isolated. In particular, irreducible ideals $\mathfrak{B}_i$ whose associated prime ideal occurs more than once in the decomposition of $\mathfrak{M}$ are always non-isolated. *Non-isolated primary ideals are therefore also characterized by the property that a power of every complement is divisible by them; isolated primary ones by the property that this cannot be satisfied.*

[^30]: If one introduced the ordinary associated prime ideals (end of § 5), then it would have to be added as a special condition that those of $\mathfrak{L}$ are all different from those of $\mathfrak{R}$. So by Definition VIa the representation need no longer be assumed to be reduced with respect to the complement.

[^31]: This theorem has already been stated without proof by Macaulay, for ideals of polynomials in the case of the decomposition into largest primary ones; his definition of the isolated and non-isolated (imbedded) primary ideals can be regarded as an irrational form of the one stated below.
