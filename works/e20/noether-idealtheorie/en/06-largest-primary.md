---
work: noether-idealtheorie
section: 6
title: "§ 5. Representation of an ideal as the least common multiple of largest primary ideals. Uniqueness of the associated prime ideals"
lang: en
translator: Claude Opus 5.6
source_hash: f2e2a009da635684
---

[]{#b1} *Definition IV. A shortest representation $\mathfrak{M}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_\alpha]$ shall be called a least common multiple of largest primary ideals if all $\mathfrak{Q}$ are primary, but the least common multiple of two $\mathfrak{Q}$ is no longer primary.*

[]{#b2} That at least one such representation always exists follows from the representation of $\mathfrak{M}$ as the least common multiple of irreducible ideals. For these ideals are primary; now either there is already a representation by largest primary ones, or the least common multiple of some two ideals again becomes primary. Since here the number of the ideals has decreased by one, the repetition of the procedure leads after finitely many steps to the desired representation.

[]{#b3} This representation is reduced by Lemma IV. Conversely, every reduced representation by largest primary ideals arises in this way, as the resolution of the $\mathfrak{Q}$ into irreducible ideals shows.

[]{#b4} In order to deduce here a corresponding uniqueness theorem from Theorem VII, the connection with the associated prime ideals has to be examined, by

[]{#b5} *Theorem VIII. If the primary ideals $\mathfrak{N}_1,\mathfrak{N}_2,\ldots,\mathfrak{N}_\lambda$ all have the same associated prime ideal $\mathfrak{P}$, then their least common multiple $\mathfrak{Q}=[\mathfrak{N}_1,\mathfrak{N}_2,\ldots,\mathfrak{N}_\lambda]$ is also primary and has $\mathfrak{P}$ as its associated prime ideal. If conversely $\mathfrak{Q}=[\mathfrak{N}_1\ldots\mathfrak{N}_\lambda]$ is a reduced representation for the primary ideal $\mathfrak{Q}$, then all $\mathfrak{N}_i$ are primary and have as associated prime ideal the associated prime ideal $\mathfrak{P}$ of $\mathfrak{Q}$.*

[]{#b6} For the proof of the first part of the assertion, let it first be remarked that from $\mathfrak{P}^{\varrho_i}\equiv0(\mathfrak{N}_i)$ for every $i$ it also follows that $\mathfrak{P}^\tau\equiv0(\mathfrak{Q})$, where $\tau$ denotes the largest of the indices $\varrho_i$. Since further $\mathfrak{P}$ is also a divisor of $\mathfrak{Q}$, $\mathfrak{P}$ is necessarily the associated prime ideal if $\mathfrak{Q}$ is primary. From

$$
\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{Q});\qquad
\mathfrak{B}^k\not\equiv0(\mathfrak{Q})\quad\text{(for every }k)
$$ {#f1}

[]{#b7 .cont} there thus follows

$$
\mathfrak{B}\not\equiv0(\mathfrak{P});
\quad\text{hence}\quad
\mathfrak{B}^k\not\equiv(\mathfrak{N}_i)\quad\text{(for every }k);
$$ {#f2}

[]{#b8 .cont} and so $\mathfrak{A}\equiv0(\mathfrak{N}_i)$; hence $\mathfrak{A}\equiv0(\mathfrak{Q})$, by which $\mathfrak{Q}$ is shown to be primary and $\mathfrak{P}$ to be the associated prime ideal.

[]{#b9} []{.pb n=43}Conversely, for the present let

$$
\mathfrak{Q}=[\mathfrak{N}_1\ldots\mathfrak{N}_\lambda]=[\mathfrak{N}_i,\mathfrak{L}_i]
$$ {#f3}

[]{#b10 .cont} be a shortest representation of $\mathfrak{Q}$ by *primary* ideals $\mathfrak{N}_i$, and let $\mathfrak{P}_i$ in each case be the associated prime ideals. From

$$
\mathfrak{L}_i\cdot\mathfrak{N}_i\equiv0(\mathfrak{Q});\qquad
\mathfrak{L}_i\not\equiv0(\mathfrak{Q})
$$ {#f4}

[]{#b11 .cont} (because the representation is a shortest one) we then have:

$$
\mathfrak{N}_i^{\sigma_i}\equiv0(\mathfrak{Q});\qquad
\text{or}\qquad
\mathfrak{P}_i^{\varrho_i\sigma_i}\equiv0(\mathfrak{Q}).
$$ {#f5}

[]{#b12} Since $\mathfrak{P}_i$ is at the same time a divisor of $\mathfrak{Q}$, $\mathfrak{P}_i$ therefore agrees for every $i$ with the associated prime ideal $\mathfrak{P}$ of $\mathfrak{Q}$.

[]{#b13} It remains to show that in *every reduced* representation $\mathfrak{Q}=[\mathfrak{N}_1\ldots\mathfrak{N}_\lambda]$ the $\mathfrak{N}_i$ are primary[^22]. For this, resolve the $\mathfrak{N}_i$ into their irreducible ideals $\mathfrak{B}$; in the *shortest* representation $\mathfrak{Q}=[\mathfrak{B}_1\ldots\mathfrak{B}_\mu]$ that arises in this way every ideal is then primary and, by what has just been proved, has $\mathfrak{P}$ as its associated prime ideal. But then, by the first part of the theorem proved above, the same holds for every $\mathfrak{N}_i$, and with this *Theorem* VIII *is completely proved*.

[]{#b14} *Supplement.* From this it follows further that a *prime ideal is necessarily irreducible*. For from the reduced representation $\mathfrak{P}=[\mathfrak{N},\mathfrak{L}]$ we get by Theorem VIII: $\mathfrak{N}\equiv0(\mathfrak{P})$; hence, because $\mathfrak{P}\equiv0(\mathfrak{N})$, also $\mathfrak{P}=\mathfrak{N}$, and likewise $\mathfrak{P}=\mathfrak{L}$. The irreducibility of $\mathfrak{P}$ also results directly: for from $\mathfrak{P}=[\mathfrak{N},\mathfrak{L}]$ it follows that $\mathfrak{N}\cdot\mathfrak{L}\equiv0(\mathfrak{P})$; $\mathfrak{N}\not\equiv(\mathfrak{P})$; $\mathfrak{L}\not\equiv0(\mathfrak{P})$, in contradiction to the defining property of the prime ideal.

[]{#b15} Now let

$$
\mathfrak{M}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_\alpha]=[\bar{\mathfrak{Q}}_1\ldots\bar{\mathfrak{Q}}_\beta]
$$ {#f6}

[]{#b16 .cont} be two reduced representations of $\mathfrak{M}$ as the least common multiple of largest primary ideals. By resolving the $\mathfrak{Q}$ into their irreducible ideals $\mathfrak{B}$, and correspondingly the $\bar{\mathfrak{Q}}$ into the irreducible ideals $\mathfrak{D}$, we get two reduced representations for $\mathfrak{M}$ as the least common multiple of irreducible ideals, in which by Theorem VII both the number of the components and the associated prime ideals agree. By Theorem VIII all irreducible ideals $\mathfrak{B}$ that occur for a fixed $\mathfrak{Q}_i$ have here *the same associated prime ideal* $\mathfrak{P}_i$, while the $\mathfrak{P}_k$ belonging to $\mathfrak{Q}_k$ is necessarily different from it, since otherwise by Theorem VIII there would be no representation []{.pb n=44}by largest primary ideals. The number $\alpha$ of the $\mathfrak{Q}$ is therefore equal to the number of the different associated prime ideals $\mathfrak{P}$ of the $\mathfrak{B}$; these different $\mathfrak{P}$ form the associated prime ideals of the $\mathfrak{Q}$. The same holds for the $\bar{\mathfrak{Q}}$ with respect to their resolution into the $\mathfrak{D}$. From Theorem VII there follows therefore the *equality of the number of the $\mathfrak{Q}$ and $\bar{\mathfrak{Q}}$*, and the *agreement of their associated prime ideals*. At the same time it is seen that the combination of the irreducible ideals into largest primary ones that was given at the beginning of the section consists in combining all those with the same associated prime ideal, and only these. Theorem VIII shows further the irreducibility property of the largest primary ideals: they admit no reduced representation as the least common multiple of largest primary ones.

[]{#b17} To sum up, it is proved:

[]{#b18} *Theorem IX. In two reduced representations of an ideal as the least common multiple of largest primary ideals, the number of the components and the associated prime ideals, which are all different from one another, agree.* In other words: *To every $\mathfrak{Q}$ there can be assigned one-to-one a $\bar{\mathfrak{Q}}$ such that a power of $\mathfrak{Q}$ is divisible by $\bar{\mathfrak{Q}}$, and conversely*[^23]. — *The $\mathfrak{Q}$ and $\bar{\mathfrak{Q}}$ have the irreducibility property with respect to the decomposition into largest primary ideals.*

[]{#b19} *Supplement.* Let it be remarked that Theorem IX in the main remains valid if instead of reduced representations one assumes only *shortest* ones. If then, say, $\mathfrak{M}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_i^*\ldots\mathfrak{Q}_\alpha]$ is reduced with respect to $\mathfrak{Q}_i^*$, and $\mathfrak{Q}_i^*$ a proper divisor of $\mathfrak{Q}_i$, $\mathfrak{L}_i$ the complement of $\mathfrak{Q}_i$, then by Lemma IV we get: $\mathfrak{Q}_i=[\mathfrak{Q}_i^*,(\mathfrak{L}_i,\mathfrak{Q}_i)]$; and this representation is reduced with respect to $\mathfrak{Q}_i^*$. By Theorem VIII, in whose application $(\mathfrak{L}_i,\mathfrak{Q}_i)$ has where necessary to be replaced by a proper divisor, $\mathfrak{Q}_i^*$ is therefore primary and has the same associated prime ideal $\mathfrak{P}_i$ as $\mathfrak{Q}_i$. The continuation of the procedure shows that to every such representation a reduced one by largest primary ideals can be assigned such that the number of the components and the associated prime ideals agree. *So for shortest representations too it holds that in two different representations the number of the components and the associated prime ideals agree.*

[]{#b20} The associated prime ideals, different from one another, that are *uniquely* defined in this way shall briefly be called “*the associated prime ideals of $\mathfrak{M}$*”.

[^22]: That it is essential here that the representation is reduced is shown by the example of the representation that is not reduced: $\mathfrak{Q}=[x^2,xy,y^\lambda]=[(x^2,xy,y^2,yz),(x,y^\lambda)]$, where $\lambda\geqq2$. Here $(x^2,xy,y^2,yz)=[(x^2,y),(x,y^2,z)]$ is not primary by what has been proved above; for the latter representation is a shortest one by primary ideals, but the associated prime ideals $(x,y)$ and $(x,y,z)$ are different. ($\mathfrak{Q}$ is primary by $^{19)}$.)

[^23]: An example of different representations is the one given in $^{12)}$ on Theorem II: $(x^2,xy)=[(x),(x^2,\mu x+y)]$ for arbitrary $\mu$. Since the associated prime ideals $\mathfrak{P}_1=(x)$; $\mathfrak{P}_2=(x,y)$ are different from each other, these are largest primary ideals. — For the uniqueness of the “isolated” largest primary ideals compare § 7.
