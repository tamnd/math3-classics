---
work: noether-idealtheorie
section: 9
title: "§ 8. Unique representation of an ideal as a product of coprime-irreducible ideals"
lang: en
translator: Claude Opus 5.6
source_hash: 2aae1bdd4a26e039
---

[]{#b1} If the ring $\Sigma$ on which we base ourselves has a unit element, i.e. an element $\varepsilon$ such that $\varepsilon\cdot a=a$ for every element of $\Sigma$[^32], then the coprime ideals can be defined by

[]{#b2} *Definition VIII. Two ideals $\mathfrak{R}$ and $\mathfrak{S}$ are called coprime if their greatest common divisor is equal to the unit ideal $\mathfrak{O}=(\varepsilon)$, which consists of all elements of $\Sigma$. An ideal is called coprime-irreducible if it cannot be represented as the least common multiple of pairwise coprime ideals.*

[]{#b3} Let it be remarked that two coprime ideals are always mutually relatively prime. For by definition there are two elements: $r\equiv0(\mathfrak{R})$, $s\equiv0(\mathfrak{S})$ such that $\varepsilon=r+s$. But from $\mathfrak{T}\cdot\mathfrak{R}\equiv0(\mathfrak{S})$ it follows that $\mathfrak{T}\cdot r\equiv0(\mathfrak{S})$, hence $\mathfrak{T}\cdot\varepsilon=\mathfrak{T}\equiv0(\mathfrak{S})$; and correspondingly from $\bar{\mathfrak{T}}\cdot\mathfrak{S}\equiv0(\mathfrak{R})$ we also get $\bar{\mathfrak{T}}\equiv0(\mathfrak{R})$[^33]. So from Lemma V it follows that every representation by pairwise coprime ideals is at the same time *reduced*.

[]{#b4} The proof of uniqueness is based on the theorem that corresponds to Theorem X:

[]{#b5} *Theorem XIV. If $\mathfrak{R}$ is coprime to each of the ideals $\mathfrak{S}_1 \ldots\mathfrak{S}_\lambda$, then $\mathfrak{R}$ is also coprime to $\mathfrak{S}=[\mathfrak{S}_1\ldots\mathfrak{S}_\lambda]$. Conversely, from $\mathfrak{R}$ and $\mathfrak{S}$ being coprime it also follows that $\mathfrak{R}$ is coprime to every $\mathfrak{S}_j$. If $\mathfrak{R}=[\mathfrak{R}_1\ldots\mathfrak{R}_\mu]$ and every $\mathfrak{R}_i$ is coprime to every $\mathfrak{S}_j$, then $\mathfrak{R}$ and $\mathfrak{S}$ are coprime; here too the converse holds.*

[]{#b6} For if $\mathfrak{R}$ is coprime to every $\mathfrak{S}_j$, then there exist elements $s_j$ such that

$$
s_j\equiv0(\mathfrak{S}_j);
\qquad
s_j\equiv\varepsilon(\mathfrak{R})
$$ {#f1}

[]{#b7 .cont} []{.pb n=52}Consequently we have

$$
s_1\cdot s_2\ldots s_\lambda\equiv0(\mathfrak{S});
\qquad
s_1\cdot s_2\ldots s_\lambda\equiv\varepsilon(\mathfrak{R}),
\qquad
(\mathfrak{R},\mathfrak{S})=(\varepsilon).
$$ {#f2}

[]{#b8 .cont} But since $(\mathfrak{R},\mathfrak{S})$ is divisible by every $(\mathfrak{R},\mathfrak{S}_j)$, the converse also holds. The repeated application of this argument gives the second part of the assertion. For if $\mathfrak{R}_i$, for fixed $i$, is coprime to $\mathfrak{S}_1\ldots\mathfrak{S}_\lambda$, then $\mathfrak{R}_i$ is coprime to $\mathfrak{S}$. If this holds for every $i$, then, since the concept of being coprime is a mutual one, $\mathfrak{S}$ is coprime to $\mathfrak{R}$. Conversely, from $\mathfrak{R}$ and $\mathfrak{S}$ being coprime it follows that $\mathfrak{S}$ is coprime to $\mathfrak{R}_i$, and consequently $\mathfrak{R}_i$ to $\mathfrak{S}_j$.

[]{#b9} The proof for the existence and uniqueness[^34] of the decomposition into coprime-irreducible ideals amounts, like the corresponding proof for the relatively prime ideals, to a *unique* division into groups. But since the relatively-prime-irreducible ideals $\mathfrak{R}_1\ldots\mathfrak{R}_\sigma$ of $\mathfrak{M}$ are *uniquely* defined by Theorem XII, it is not necessary here to go back to the associated prime ideals.

[]{#b10} We combine the uniquely defined relatively-prime-irreducible ideals $\mathfrak{R}_1\ldots\mathfrak{R}_\sigma$ of $\mathfrak{M}$ into groups in such a way that *every ideal of a group is coprime to every ideal of a group different from it, while the single group cannot be split into two subgroups such that every ideal of the one subgroup is coprime to every ideal of the other subgroup.* Such a division into groups results as follows: by definition the single group $G$ must contain, along with every ideal $\mathfrak{R}$, also all ideals not coprime to $\mathfrak{R}$. Let these be given, say, by $\mathfrak{R}_{i_1}$; let $\mathfrak{R}_{i_1i_2}$ be not coprime to these; let in general $\mathfrak{R}_{i_1\ldots i_\lambda}$ be not coprime to $\mathfrak{R}_{i_1\ldots i_{\lambda-1}}$. Since there are only finitely many ideals altogether, the procedure must break off after finitely many steps, i.e. it must give no ideals different from all the preceding ones; the collection of ideals obtained in this way forms a group $G$ with the desired properties. For by the construction of $G$ all ideals not contained in $G$ are coprime to all those contained in $G$. Suppose further that there is a division into two subgroups $G^{(1)}$ and $G^{(2)}$; and let, say, $\mathfrak{R}_{i_1\ldots i_\lambda}$ be an element of $G^{(1)}$. Since the property of being coprime is a mutual one, $G^{(1)}$ must then also contain $\mathfrak{R}_{i_1\ldots i_{\lambda-1}}, \ldots\mathfrak{R}_{i_1}$, hence also $\mathfrak{R}$ and consequently the whole group $G$, by which the irreducibility is proved. If one proceeds correspondingly with the groups not contained in $G$, []{.pb n=53}then one thus gets a division into groups $G_1\ldots G_\tau$ of all $\mathfrak{R}$. This division into groups is *unique*; for let $G'_1\ldots G'_{\tau'}$ be a second division and $\mathfrak{R}_{i_1\ldots i_\lambda}$ an element of $G'_i$. Then $G'_i$ also contains $\mathfrak{R}$ and consequently $G_1$, and because of the irreducibility condition it can contain no elements different from $G_1$; $G'_i$ becomes equal to $G_1$.

[]{#b12} Now let $\mathfrak{T}_i$ be the least common multiple of the ideals $\mathfrak{R}$ united in a group $G_i$. We show that $\mathfrak{M}=[\mathfrak{T}_1\ldots\mathfrak{T}_\tau]$ *is a representation of $\mathfrak{M}$ by coprime-irreducible ideals.* First, the resolution of the $\mathfrak{T}$ into the $\mathfrak{R}$ shows that $[\mathfrak{T}_1\ldots\mathfrak{T}_\tau]$ really represents $\mathfrak{M}$. By Theorem XIV, further, the $\mathfrak{T}$ are pairwise coprime, and every $\mathfrak{T}$ is coprime-irreducible. With this the *existence* of such a representation is proved.

[]{#b14} For the proof of uniqueness let $\mathfrak{M}=[\bar{\mathfrak{T}}_1\ldots\bar{\mathfrak{T}}_{\bar\tau}]$ be a second representation of this kind. If one resolves the $\bar{\mathfrak{T}}$ into their relatively-prime-irreducible ideals $\mathfrak{R}$, then the $\mathfrak{R}$ that occur for different $\bar{\mathfrak{T}}$ are by Theorem XIV coprime to one another, hence also mutually relatively prime; so they agree with the uniquely defined relatively-prime-irreducible ideals $\mathfrak{R}$ of $\mathfrak{M}$. Further, by Theorem XIV the $\bar{\mathfrak{T}}_i$ generate a division $G'_i$ of the $\mathfrak{R}$ into groups with the given properties. But since this division into groups is *unique* and every $\bar{\mathfrak{T}}_i$ is *uniquely* determined by the group $G'_i=G_i$, we have $\bar{\mathfrak{T}}_i=\mathfrak{T}_i$, by which the *uniqueness is proved*.

[]{#b15} For pairwise coprime ideals, further, the *least common multiple is equal to the product.*

[]{#b15a} For by Theorem XIV, for $\mathfrak{M}=[\mathfrak{T}_1\ldots\mathfrak{T}_\tau]$ the complement $\mathfrak{L}_i$ is also coprime to $\mathfrak{T}_i$; so there are elements

$$
t_i\equiv0(\mathfrak{T}_i);
\qquad
l_i\equiv0(\mathfrak{L}_i);
\qquad
\varepsilon=t_i+l_i.
$$ {#f4}

[]{#b16 .cont} Hence from $f\equiv0(\mathfrak{T}_i)$; $f\equiv0(\mathfrak{L}_i)$ there follows, because

$$
f=f\varepsilon=ft_i+fl_i
\quad\text{also}\quad
f\equiv0(\mathfrak{L}_i\cdot\mathfrak{T}_i).
$$ {#f5}

[]{#b17 .cont} Since conversely $\mathfrak{L}_i\cdot\mathfrak{T}_i$ is divisible by $[\mathfrak{L}_i,\mathfrak{T}_i]$, we have $[\mathfrak{L}_i,\mathfrak{T}_i]=\mathfrak{L}_i\cdot\mathfrak{T}_i$; and by continuing the procedure with $\mathfrak{L}_i$ finally:

$$
\mathfrak{M}=[\mathfrak{T}_1\ldots\mathfrak{T}_\tau]
=\mathfrak{T}_1\cdot\mathfrak{T}_2\cdot\ldots\cdot\mathfrak{T}_\tau.
$$ {#f6}

[]{#b18 .cont} This proves:

[]{#b19} *Theorem XV. Every ideal can be represented uniquely as a product of finitely many pairwise coprime and coprime-irreducible ideals.*

[^32]: As is well known, $\Sigma$ can have no more than *one* unit element, because multiplication is commutative; for any two unit elements, $\varepsilon_1$ and $\varepsilon_2$, we have: $\varepsilon_1\varepsilon_2=\varepsilon_2=\varepsilon_1$.

[^33]: The converse, on the other hand, does not hold; e.g. the ideals $\mathfrak{R}=(x)$, $\mathfrak{S}=(y)$ are mutually relatively prime, but not coprime.

[^34]: The existence of the decomposition can again be proved directly in analogy with § 2; the proof of uniqueness can also be carried out directly (compare what was said in the Introduction about Schmeidler and Noether-Schmeidler). The proof given here at the same time gives insight into the structure of the coprime-irreducible ideals.
