---
work: noether-idealtheorie
section: 4
title: "§ 3. Equality of the number of components in two different decompositions into irreducible ideals"
lang: en
translator: Claude Opus 5.6
source_hash: 75996feb38fb70e9
---

[]{#b1} For the proof of the equality of the number, the reducibility or irreducibility of an ideal has first to be expressed by properties of its complement, by

[]{#b2} *Theorem III*[^14]. *Let the shortest representation $\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]$ be reduced with respect to $\mathfrak{C}$. Then the necessary and sufficient condition for $\mathfrak{C}$ to be reducible is the existence of two ideals $\mathfrak{N}_1$ and $\mathfrak{N}_2$ that are proper divisors of $\mathfrak{M}$, such that*

$$
\mathfrak{N}_1\equiv0(\mathfrak{A});\qquad
\mathfrak{N}_2\equiv0(\mathfrak{A});\qquad
[\mathfrak{N}_1,\mathfrak{N}_2]=\mathfrak{M}. \tag{2}
$$ {#f1}

[]{#b3 .cont} It also follows that: *If the conditions (2) are satisfied, and $\mathfrak{C}$ is irreducible, then at least one $\mathfrak{N}_i$ is not a proper divisor of $\mathfrak{M}$; $\mathfrak{N}_i=\mathfrak{M}$.*

[]{#b4} Let $\mathfrak{C}=[\mathfrak{C}_1,\mathfrak{C}_2]$, where $\mathfrak{C}_1,\mathfrak{C}_2$ are proper divisors of $\mathfrak{C}$. Then we have:

$$
\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]=[\mathfrak{A},\mathfrak{C}_1,\mathfrak{C}_2]
=[[\mathfrak{A},\mathfrak{C}_1],[\mathfrak{A},\mathfrak{C}_2]].
$$ {#f2}

[]{#b5 .cont} Here the ideals $[\mathfrak{A},\mathfrak{C}_i]$ are proper divisors of $\mathfrak{M}$, since otherwise $[\mathfrak{A},\mathfrak{C}]$ would not be reduced with respect to $\mathfrak{C}$. Since the divisibility by $\mathfrak{A}$ is satisfied too, the *condition* (2) *is shown to be necessary*. (The representation (2) is not reduced, since one $[\mathfrak{A},\mathfrak{C}_i]$ can be replaced by $\mathfrak{C}_i$.)

[]{#b6} Conversely, let (2) now be satisfied. We form the ideals:

$$
\mathfrak{C}_1=(\mathfrak{C},\mathfrak{N}_1);\qquad
\mathfrak{C}_2=(\mathfrak{C},\mathfrak{N}_2);\qquad
\mathfrak{C}^*=[\mathfrak{C}_1,\mathfrak{C}_2].
$$ {#f3}

[]{#b7 .cont} Then $\mathfrak{C}$ is divisible both by $\mathfrak{C}_1$ and by $\mathfrak{C}_2$, and so also by the least common multiple $\mathfrak{C}^*$. In order to show the divisibility of $\mathfrak{C}^*$ by $\mathfrak{C}$, let[]{.pb n=35}

$$
f\equiv0(\mathfrak{C}^*);\ \text{hence}\ f\equiv0(\mathfrak{C}_1);\quad f\equiv0(\mathfrak{C}_2)
\quad\text{or also}\quad f=c+n_1;\quad f=\bar c+n_2,
$$ {#f4}

[]{#b8 .cont} where $c,\bar c,n_1,n_2$ are quantities of $\mathfrak{C},\mathfrak{N}_1,\mathfrak{N}_2$, so that in particular $n_i$ is divisible by $\mathfrak{A}$. Hence the difference

$$
g=c-\bar c=n_2-n_1
$$ {#f5}

[]{#b9 .cont} is divisible both by $\mathfrak{C}$ and by $\mathfrak{A}$, and so by $\mathfrak{M}$. Because $n_1=n_2+m$, moreover, $n_1$ (likewise $n_2$) is divisible both by $\mathfrak{N}_1$ and by $\mathfrak{N}_2$, and so by $\mathfrak{M}$. Hence we get

$$
f=c+m;\qquad f\equiv0(\mathfrak{C});\qquad \mathfrak{C}^*=\mathfrak{C}.
$$ {#f6}

[]{#b10 .cont} Here $\mathfrak{C}_1$ and $\mathfrak{C}_2$ are proper divisors of $\mathfrak{C}$; for if $\mathfrak{C}_i=(\mathfrak{C},\mathfrak{N}_i)=\mathfrak{C}$, then $\mathfrak{N}_i$ would be divisible by $\mathfrak{C}$, and so, because of the divisibility by $\mathfrak{A}$, $\mathfrak{N}_i$ would be equal to $\mathfrak{M}$, contrary to the assumption. Thus $\mathfrak{C}=[\mathfrak{C}_1,\mathfrak{C}_2]$ is recognized as reducible; *Theorem* III *is proved*.

[]{#b11} Let it be noted that almost the same consideration shows also the following:

[]{#b12} *Lemma II. If in a shortest representation $\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]$ the ideal $\mathfrak{C}$ can be replaced by a proper divisor, then $\mathfrak{C}$ is reducible.*

[]{#b13} So let:

$$
\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]=[\mathfrak{A},\mathfrak{C}_1],
$$ {#f7}

[]{#b14 .cont} and let us put:

$$
\mathfrak{C}^*=[\mathfrak{C}_1,(\mathfrak{A},\mathfrak{C})],
$$ {#f8}

[]{#b15 .cont} then again $\mathfrak{C}$ is divisible by $\mathfrak{C}^*$. From $f\equiv0(\mathfrak{C}^*)$ it follows further:

$$
f=c_1=a+c.
$$ {#f9}

[]{#b16 .cont} The difference $a=c_1-c$ is thus divisible both by $\mathfrak{A}$ and by $\mathfrak{C}_1$, and consequently by $\mathfrak{M}$; so we get $c_1=c+m$; $f\equiv0(\mathfrak{C})$; $\mathfrak{C}^*=\mathfrak{C}$.

[]{#b17} Since both $\mathfrak{C}_1$ and $(\mathfrak{A},\mathfrak{C})$ are by assumption proper divisors of $\mathfrak{C}$, $\mathfrak{C}=\mathfrak{C}^*$ is thus recognized as reducible.

[]{#b18} An *irreducible* $\mathfrak{C}$, therefore, cannot be replaced by a proper divisor.

[]{#b19} Now let there be given *two different shortest representations of $\mathfrak{M}$ as the least common multiple of* (*finitely*) *many irreducible ideals*:

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]=[\mathfrak{D}_1\ldots\mathfrak{D}_l].
$$ {#f10}

[]{#b20 .cont} By the remark to Lemma II these representations are at the same time *reduced*. Then we first prove

[]{#b21} *Lemma III. For every complement $\mathfrak{A}_i=[\mathfrak{B}_1\ldots\mathfrak{B}_{i-1}\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]$ there is an ideal $\mathfrak{D}_j$ such that $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{D}_j]$.*

[]{#b22} For if one puts: $\mathfrak{M}=[\mathfrak{D}_1,\mathfrak{C}_1]$, $\mathfrak{C}_1=[\mathfrak{D}_2,\mathfrak{C}_{12}]$ and so on, then we have:

$$
\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{M}]=[\mathfrak{A}_i,\mathfrak{D}_1,\mathfrak{C}_1]
=[[\mathfrak{A}_i\mathfrak{D}_1],[\mathfrak{A}_i\mathfrak{C}_1]].
$$ {#f11}

[]{#b23 .cont} []{.pb n=36}Here the conditions (2) of Theorem II are satisfied for $\mathfrak{N}_1=[\mathfrak{A}_i,\mathfrak{D}_1]$, $\mathfrak{N}_2=[\mathfrak{A}_i,\mathfrak{C}_1]$, since $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{B}_i]$ is reduced with respect to $\mathfrak{B}_i$ and the representation is a shortest one. Since $\mathfrak{B}_i$ was assumed to be *irreducible*, one $\mathfrak{N}_i$ must necessarily be equal to $\mathfrak{M}$.

[]{#b24} For $\mathfrak{N}_1=\mathfrak{M}$ the lemma would be proved; for $\mathfrak{N}_2=\mathfrak{M}$ we have correspondingly: $\mathfrak{M}=[[\mathfrak{A}_i\mathfrak{D}_2],[\mathfrak{A}_i\mathfrak{C}_{12}]]$, where by the same argument again one component must be equal to $\mathfrak{M}$. Continuing in this way, we have either: $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{D}_j]$, where $j<l$; or we get $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{C}_{1\ldots l-1}]$; because $\mathfrak{C}_{1\ldots l-1}=\mathfrak{D}_l$, the *lemma is proved* with this.

[]{#b25} This now gives

[]{#b26} *Theorem IV. In two different shortest representations of an ideal as the least common multiple of irreducible ideals, the number of the components is the same.*

[]{#b27} For from the lemma we get for $i=1$:

$$
\mathfrak{M}=[\mathfrak{A}_1,\mathfrak{B}_1]=[\mathfrak{A}_1,\mathfrak{D}_{j_1}]
=[\mathfrak{D}_{j_1},\mathfrak{B}_2,\ldots,\mathfrak{B}_k].
$$ {#f12}

[]{#b28 .cont} If one now considers the two decompositions:

$$
\mathfrak{M}=[\mathfrak{D}_{j_1},\mathfrak{B}_2,\ldots,\mathfrak{B}_k]
=[\mathfrak{D}_1,\mathfrak{D}_2,\ldots,\mathfrak{D}_l],
$$ {#f13}

[]{#b29 .cont} and repeats the above argument with respect to the complement $\bar{\mathfrak{A}}_2=[\mathfrak{D}_{j_1},\mathfrak{B}_3,\ldots,\mathfrak{B}_k]$ of $\mathfrak{B}_2$, then we have:

$$
\mathfrak{M}=[\bar{\mathfrak{A}}_2,\mathfrak{B}_2]=[\bar{\mathfrak{A}}_2,\mathfrak{D}_{j_2}]
=[\mathfrak{D}_{j_1},\mathfrak{D}_{j_2}\mathfrak{B}_3,\ldots,\mathfrak{B}_k];
$$ {#f14}

[]{#b30 .cont} and by continuation of the procedure:

$$
\mathfrak{M}=[\mathfrak{D}_{j_1},\mathfrak{D}_{j_2},\ldots,\mathfrak{D}_{j_k}].
$$ {#f15}

[]{#b31 .cont} Now since by assumption the representation $\mathfrak{M}=[\mathfrak{D}_1\ldots\mathfrak{D}_l]$ is a shortest one, so that no $\mathfrak{D}$ can be omitted, the *different* ones among the $\mathfrak{D}_{j_i}$ must exhaust all $\mathfrak{D}$; hence we have: $k\geqq l$. If in the lemma and the arguments that follow it one exchanges throughout the $\mathfrak{B}$ with the $\mathfrak{D}$, then we have correspondingly: $l\geqq k$, and hence $k=l$, which proves the *equality of the number*. — From this it results further that the ideals $\mathfrak{D}_{j_i}$ are all different from one another, since otherwise fewer than $k$ components would occur in a shortest representation by the $\mathfrak{D}_{j_i}$; one can therefore choose the notation so that $\mathfrak{D}_{j_i}=\mathfrak{D}_i$. For the same reason all intermediate representations $\mathfrak{M}=[\mathfrak{D}_{j_1}\ldots\mathfrak{D}_{j_i},\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]$ are shortest ones too, and hence, by the remark to Lemma II, reduced ones.

[]{#b32} The equality of the number leads to a converse of Lemma I by

[]{#b33} *Lemma IV. If in a reduced representation one combines the components into groups and forms their least common multiple, then the representation that arises is reduced.* In other words: *From a reduced representation*[]{.pb n=37}

$$
\mathfrak{M}=[\mathfrak{C}_{11}\ldots\mathfrak{C}_{1\mu_1};\;\ldots;\;
\mathfrak{C}_{\sigma1}\ldots\mathfrak{C}_{\sigma\mu_\sigma}]
$$ {#f16}

[]{#b34 .cont} *it follows that $\mathfrak{M}=[\mathfrak{N}_1\ldots\mathfrak{N}_\sigma]=[\mathfrak{N}_i,\mathfrak{L}_i]$ is also reduced, if one puts $\mathfrak{N}_i=[\mathfrak{C}_{i1}\ldots\mathfrak{C}_{i\mu_i}]$.*

[]{#b35} First it has to be noted that $\mathfrak{N}_i$ cannot divide its complement $\mathfrak{L}_i$, since this is the case for none of its divisors $\mathfrak{C}_{ij}$; so the representation is a shortest one. In order to show that $\mathfrak{N}_i$ can be replaced by no proper divisor, we resolve the $\mathfrak{C}$ into their irreducible ideals $\mathfrak{B}$[^15], so that there arise the representations (reduced by Lemma I):

$$
\mathfrak{M}=[\mathfrak{B}_{11}\ldots\mathfrak{B}_{1\lambda_1};\;\ldots;\;
\mathfrak{B}_{\sigma1}\ldots\mathfrak{B}_{\sigma\lambda_\sigma}];
\qquad
\mathfrak{N}_i=[\mathfrak{B}_{i1}\ldots\mathfrak{B}_{i\lambda_i}].
$$ {#f17}

[]{#b36} Now let $\mathfrak{M}=[\mathfrak{N}_i^*,\mathfrak{L}_i]$ be reduced with respect to $\mathfrak{N}_i^*$, and $\mathfrak{N}_i^*$ a *proper* divisor of $\mathfrak{N}_i$. By Lemma II we get:

$$
\mathfrak{N}_i=[\mathfrak{N}_i^*,(\mathfrak{N}_i,\mathfrak{L}_i)];
$$ {#f18}

[]{#b37 .cont} and this representation is necessarily reduced with respect to $\mathfrak{N}_i^*$, since otherwise $\mathfrak{N}_i^*$ could be replaced by a proper divisor in $\mathfrak{M}$ as well. Now, where necessary, replace also $(\mathfrak{N}_i,\mathfrak{L}_i)$ by a proper divisor, so that a reduced representation for $\mathfrak{N}_i$ arises. If one now resolves the two components of $\mathfrak{N}_i$ into irreducible ideals, then the number $\lambda_i$ of the irreducible ideals of $\mathfrak{N}_i$ is composed additively of the numbers of the components; so the number of the irreducible ideals corresponding to the proper divisor $\mathfrak{N}_i^*$ is necessarily smaller than $\lambda_i$. But then the resolution of $\mathfrak{M}=[\mathfrak{N}_i^*,\mathfrak{L}]$ into irreducible ideals also leads to fewer than $\sum_i\lambda_i$ ideals, in *contradiction to the equality of the number*. As the special case $\sigma=2$ it follows further that the representation $\mathfrak{M}=[\mathfrak{N}_i,\mathfrak{L}_i]$ is reduced also with respect to the complement $\mathfrak{L}_i$.

[^14]: Theorem III corresponds to the passage from the modules to the residue groups in the papers of Schmeidler and Noether-Schmeidler (compare the Introduction). $\mathfrak{A}$ corresponds to the residue group, $\mathfrak{N}_1$ and $\mathfrak{N}_2$ to the subgroups into which the residue group is decomposed.

[^15]: By this we always mean a shortest, and so reduced, representation by the $\mathfrak{B}$.
