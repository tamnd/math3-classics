---
work: noether-idealtheorie
section: 7
title: "§ 6. Unique representation of an ideal as the least common multiple of relatively-prime-irreducible ideals"
lang: en
translator: Claude Opus 5.6
source_hash: b9f0d71cd2b9ec2e
---

[]{#b1} []{.pb n=45}*Definition V. An ideal $\mathfrak{R}$ is called relatively prime to $\mathfrak{S}$ if from $\mathfrak{T}\cdot\mathfrak{R}\equiv0(\mathfrak{S})$ it necessarily follows that $\mathfrak{T}\equiv0(\mathfrak{S})$. If both $\mathfrak{R}$ is relatively prime to $\mathfrak{S}$ and $\mathfrak{S}$ to $\mathfrak{R}$, then $\mathfrak{R}$ and $\mathfrak{S}$ are called mutually relatively prime*[^24]. *An ideal is called relatively-prime-irreducible if it cannot be represented as the least common multiple of mutually relatively prime proper divisors.*

[]{#b2} If in particular one takes instead of $\mathfrak{T}$ the greatest common divisor $\mathfrak{T}_0$ of all $\mathfrak{T}$ for which $\mathfrak{T}\cdot\mathfrak{R}\equiv0(\mathfrak{S})$, then also $\mathfrak{T}_0\cdot\mathfrak{R}\equiv0(\mathfrak{S})$ and $\mathfrak{S}\equiv0(\mathfrak{T}_0)$. So we have $\mathfrak{T}_0=\mathfrak{S}$ if $\mathfrak{R}$ is relatively prime to $\mathfrak{S}$; $\mathfrak{T}_0$ is a proper divisor of $\mathfrak{S}$ if $\mathfrak{R}$ is not relatively prime to $\mathfrak{S}$[^25].

[]{#b3} The proof of uniqueness is based on

[]{#b4} *Theorem X.* 1. *If $\mathfrak{R}$ is relatively prime to the ideals $\mathfrak{S}_1\ldots\mathfrak{S}_\lambda$, then $\mathfrak{R}$ is also relatively prime to their least common multiple $\mathfrak{S}$.*

[]{#b5} 2. *If the ideals $\mathfrak{S}_1\ldots\mathfrak{S}_\lambda$ are relatively prime to $\mathfrak{R}$, then their least common multiple $\mathfrak{S}$ is also relatively prime to $\mathfrak{R}$.*

[]{#b6} 3. *If $\mathfrak{R}$ is relatively prime to $\mathfrak{S}$ and $\mathfrak{S}=[\mathfrak{S}_1\ldots\mathfrak{S}_\lambda]$ is a reduced representation for $\mathfrak{S}$, then $\mathfrak{R}$ is also relatively prime to every $\mathfrak{S}_i$.*

[]{#b7} 4. *If $\mathfrak{S}$ is relatively prime to $\mathfrak{R}$, then every divisor $\mathfrak{S}_i$ of $\mathfrak{S}$ is also relatively prime to $\mathfrak{R}$.*

[]{#b8} 1. Since from $\mathfrak{T}\cdot\mathfrak{R}\equiv0(\mathfrak{S})$ it necessarily follows that $\mathfrak{T}\cdot\mathfrak{R}\equiv0(\mathfrak{S}_i)$, we have by assumption: $\mathfrak{T}\equiv0(\mathfrak{S}_i)$ and hence $\mathfrak{T}\equiv0(\mathfrak{S})$.

[]{#b9} 2. Put $\mathfrak{C}_1=[\mathfrak{S}_2\ldots\mathfrak{S}_\lambda]; \mathfrak{C}_{12}=[\mathfrak{S}_3\ldots\mathfrak{S}_\lambda];\ \ldots; \mathfrak{C}_{12\ldots\lambda-1}=\mathfrak{S}_\lambda$. From $\mathfrak{T}\cdot\mathfrak{S}\equiv0(\mathfrak{R})$ there then follows $\mathfrak{T}\cdot\mathfrak{C}_1\cdot\mathfrak{S}_1\equiv0(\mathfrak{R})$; hence by assumption: $\mathfrak{T}\cdot\mathfrak{C}_1\equiv0(\mathfrak{R})$. From this there follows again: $\mathfrak{T}\cdot\mathfrak{C}_{12}\cdot\mathfrak{S}_2\equiv0(\mathfrak{R})$; hence by assumption $\mathfrak{T}\cdot\mathfrak{C}_{12}\equiv0(\mathfrak{R})$, and finally: $\mathfrak{T}\cdot\mathfrak{C}_{12\ldots\lambda-1}=\mathfrak{T}\cdot\mathfrak{S}_\lambda\equiv0(\mathfrak{R})$; hence $\mathfrak{T}\equiv0(\mathfrak{R})$.

[]{#b11} 3. Let $\mathfrak{C}_i$ denote the complement of $\mathfrak{S}_i$; then from $\mathfrak{T}_0\cdot\mathfrak{R}\equiv0(\mathfrak{S}_i)$, because $\mathfrak{C}_i\cdot\mathfrak{R}\equiv0(\mathfrak{C}_i)$, there also follows $[\mathfrak{T}_0,\mathfrak{C}_i]\cdot\mathfrak{R}\equiv0(\mathfrak{S})$.

[]{#b12} If now $\mathfrak{T}_0$ were a proper divisor of $\mathfrak{S}_i$, then, because of the reduced representation $\mathfrak{S}=[\mathfrak{S}_i,\mathfrak{C}_i]$, $[\mathfrak{T}_0, \mathfrak{C}_i]$ would also be a proper divisor of $\mathfrak{S}$, against the assumption.

[]{#b13} []{.pb n=46}4. From $\mathfrak{T}_0\cdot\mathfrak{S}_i\equiv0(\mathfrak{R})$, where $\mathfrak{T}_0$ is a proper divisor of $\mathfrak{R}$, there also follows $\mathfrak{T}_0\cdot\mathfrak{S}\equiv0(\mathfrak{R})$; so $\mathfrak{T}_0$ would be a proper divisor of $\mathfrak{R}$, against the assumption.

[]{#b14} Definition V shows in particular that every ideal is relatively prime to the *unit ideal* $\mathfrak{O}$, which consists of *all* elements of $\Sigma$[^26]; but the following theorems hold only for ideals different from $\mathfrak{O}$.

[]{#b15} Theorem X, just proved, first gives

[]{#b16} *Lemma V. Every representation of an ideal as the least common multiple of mutually relatively prime ideals different from $\mathfrak{O}$ is reduced.*

[]{#b17} Let $\mathfrak{M}=[\mathfrak{R}_1\mathfrak{R}_2\ldots\mathfrak{R}_\sigma]=[\mathfrak{R}_i,\mathfrak{L}_i]$ be such a representation. By Theorem X, 2, $\mathfrak{L}_i$ is then also relatively prime to $\mathfrak{R}_i$; so $\mathfrak{R}_i$ cannot divide $\mathfrak{L}_i$; the representation becomes a shortest one. For from $\mathfrak{L}_i\equiv0(\mathfrak{R}_i)$, where $\mathfrak{L}_i$ is relatively prime to $\mathfrak{R}_i$, it would also follow, because $\mathfrak{O}\cdot\mathfrak{L}_i\equiv0(\mathfrak{R}_i)$, that $\mathfrak{O}\equiv0(\mathfrak{R}_i)$; hence $\mathfrak{R}_i=\mathfrak{O}$, which is excluded by assumption. Now let $\mathfrak{R}_i$ be replaceable by the proper divisor $\mathfrak{R}_i^*$; then by Lemma II $\mathfrak{R}_i$ becomes reducible and we have: $\mathfrak{R}_i=[\mathfrak{R}_i^*,(\mathfrak{R}_i,\mathfrak{L}_i)].$ If here, where necessary, one replaces $(\mathfrak{R}_i,\mathfrak{L}_i)$ by a proper divisor $(\mathfrak{R}_i,\mathfrak{L}_i)^*$, and likewise $\mathfrak{R}_i^*$ by a proper divisor, so that a reduced representation for $\mathfrak{R}_i$ arises, then Theorem X, 3 shows that $\mathfrak{L}_i$ also becomes relatively prime to $(\mathfrak{R}_i,\mathfrak{L}_i)^*$, and this is different from $\mathfrak{O}$ because the representation is a shortest one. But since $(\mathfrak{R}_i,\mathfrak{L}_i)^*$ divides $(\mathfrak{R}_i,\mathfrak{L}_i)$, and $(\mathfrak{R}_i,\mathfrak{L}_i)$ divides $\mathfrak{L}_i$, a contradiction is thereby shown.

[]{#b21} From Theorem X we also get the theorem that gives the connection with the associated prime ideals:

[]{#b22} *Theorem XI. If $\mathfrak{R}$ is relatively prime to $\mathfrak{S}$ and $\mathfrak{S}$ is different from $\mathfrak{O}$, then no associated prime ideal of $\mathfrak{R}$[^27] is divisible by an associated prime ideal of $\mathfrak{S}$. If conversely no such divisibility takes place, then $\mathfrak{R}$ is relatively prime to $\mathfrak{S}$, and of course $\mathfrak{S}$ is different from $\mathfrak{O}$.*

[]{#b23} Let

$$
\mathfrak{R}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_\alpha],\qquad
\mathfrak{S}=[\mathfrak{Q}_1^*\ldots\mathfrak{Q}_\beta^*]
$$ {#f4}

[]{#b24 .cont} be reduced representations of $\mathfrak{R}$ and $\mathfrak{S}$ by largest primary ideals; $\mathfrak{P}_1 \ldots\mathfrak{P}_\alpha$, $\mathfrak{P}_1^* \ldots\mathfrak{P}_\beta^*$ the associated prime ideals. We show the assertion in the form: if a $\mathfrak{P}$ is divisible by a $\mathfrak{P}^*$, then $\mathfrak{R}$ cannot be relatively prime to $\mathfrak{S}$, and conversely.

[]{#b25} So let $\mathfrak{P}_\mu\equiv0(\mathfrak{P}_\nu^*)$ and consequently also: $\mathfrak{Q}_\mu\equiv0(\mathfrak{P}_\nu^*)$, from which by the definition of $\mathfrak{P}_\nu^*$ it follows that $\mathfrak{Q}_\mu^{\sigma_\nu}\equiv0(\mathfrak{Q}_\nu^*)$, hence also $\mathfrak{R}^{\sigma_\nu}\equiv0(\mathfrak{Q}_\nu^*)$. []{.pb n=47}Now let $\mathfrak{R}^\tau$ be the lowest power of $\mathfrak{R}$ that is divisible by $\mathfrak{Q}_\nu^*$. For $\tau=1$, $\mathfrak{R}$ is divisible by $\mathfrak{Q}_\nu^*$; but since by assumption $\mathfrak{S}$ is different from $\mathfrak{O}$, $\mathfrak{R}$ is therefore not relatively prime to $\mathfrak{Q}_\nu^*$. For $\tau\geqq2$ we have $\mathfrak{R}^{\tau-1}\cdot\mathfrak{R}\equiv0(\mathfrak{Q}_\nu^*)$, $\mathfrak{R}^{\tau-1}\not\equiv0(\mathfrak{Q}_\nu^*)$, so $\mathfrak{R}$ is not relatively prime to $\mathfrak{Q}_\nu^*$[^28]; and consequently in both cases by Theorem X, 3 $\mathfrak{R}$ is also not relatively prime to $\mathfrak{S}$.

[]{#b26} If conversely $\mathfrak{R}$ is not relatively prime to $\mathfrak{S}$, then by Theorem X, 1 $\mathfrak{R}$ is also not relatively prime to at least one $\mathfrak{Q}_\nu^*$. So we have: $\mathfrak{T}_0\cdot\mathfrak{R}\equiv0(\mathfrak{Q}_\nu^*); \mathfrak{T}_0\not\equiv0(\mathfrak{Q}_\nu^*),$ and from this, since $\mathfrak{Q}_\nu^*$ is primary: $\mathfrak{R}^\tau\equiv0(\mathfrak{Q}_\nu^*)$, hence also $\mathfrak{Q}_1^\tau\ldots\mathfrak{Q}_\alpha^\tau\equiv0(\mathfrak{Q}_\nu^*).$ But from this there follows for the associated prime ideals: $\mathfrak{P}_1^{\tau\varrho_1}\ldots\mathfrak{P}_\alpha^{\tau\varrho_\alpha}\equiv0(\mathfrak{P}_\nu^*);$ and by the property of the prime ideals $\mathfrak{P}_\nu^*$ consequently divides at least one $\mathfrak{P}$, by which *Theorem XI is proved*.

[]{#b30} From Theorems X and XI there now results the *existence*[^29] *and uniqueness of the decomposition into relatively-prime-irreducible ideals*, as follows:

[]{#b31} Let $\mathfrak{M}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_\alpha]$ be a reduced (or at least shortest) representation of $\mathfrak{M}$ by largest primary ideals; $\mathfrak{P}_1\ldots\mathfrak{P}_\alpha$ the associated prime ideals. We combine the $\mathfrak{P}$ into groups in such a way that *no ideal of a group is divisible by an ideal of a group different from it, while the single group cannot be split into two subgroups that both have this property.* In order to construct such a division into groups, it is to be noted that by definition the single group $G$ must contain, along with every ideal $\mathfrak{P}$, also all its divisors and multiples (i.e. those divisible by $\mathfrak{P}$) that occur in $\mathfrak{P}_1\ldots\mathfrak{P}_\alpha$. Let, say, $\mathfrak{P}^{(i_1)}$ be all multiples of $\mathfrak{P}$, $\mathfrak{P}_{j_1}^{(i_1)}$ all divisors of $\mathfrak{P}^{(i_1)}$, $\mathfrak{P}_{j_1}^{(i_1 i_2)}$ all multiples of $\mathfrak{P}_{j_1}^{(i_1)}$ and so on; in general $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$ all multiples of $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_{\lambda-1})}$, $\mathfrak{P}_{j_1\ldots j_\lambda}^{(i_1\ldots i_\lambda)}$ all divisors of $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$. Since there are only finitely many ideals $\mathfrak{P}$ altogether, the procedure must break off after finitely many steps; i.e. it must give no ideal different from all the preceding ones. The collection of ideals $\mathfrak{P}$ obtained in this way now does in fact form a group $G$ with the desired properties.

[]{#b33} For by definition $G$ contains, along with every $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_{\lambda-1})}$, also all multiples $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$, and along with every $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$ also all divisors $\mathfrak{P}_{j_1\ldots j_\lambda}^{)i_1\ldots i_\lambda)}$. But among these there are also contained all divisors of the $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_{\lambda-1})}$, while []{.pb n=48}the multiples of the $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$ are themselves again $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$. So the ideals not contained in $G$ can be neither divisors nor multiples of those contained in $G$. But $G$ also satisfies the irreducibility condition. For if there is a division into two subgroups $G^{(1)}$ and $G^{(2)}$, and $G^{(1)}$ contains, say, $\mathfrak{P}_{j_1\ldots j_\lambda}^{(i_1\ldots i_\lambda)}$ (or $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$), then it also contains all preceding ones, since these are alternately multiples and divisors (or divisors and multiples), hence also $\mathfrak{P}$ and with it the whole group $G$. If one proceeds correspondingly with the ideals not contained in $G$, then one gets a division into groups $G_1 \ldots G_\sigma$ of all $\mathfrak{P}$ that has the desired properties. Such a *division into groups is unique;* for let $G'_1 \ldots G'_\tau$ be a second division and $\mathfrak{P}_{j_1\ldots j_\lambda}^{(i_1\ldots i_\lambda)}$ (or $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$) an element of $G'_i$; then by the above $G'_i$ contains the whole group $G$ and is therefore identical with $G$ because of the irreducibility property.

[]{#b35} If now $\mathfrak{P}_{i\mu}$ (where $\mu$ runs from $1$ to $\lambda_i$) denote the ideals $\mathfrak{P}$ combined in a group $G_i$, then, since the $\mathfrak{P}$ are all different from one another, the primary ideals $\mathfrak{Q}_{i\mu}$ corresponding to a shortest representation are uniquely determined. If we put

$$
\mathfrak{R}_i=[\mathfrak{Q}_{i1}\ldots\mathfrak{Q}_{i\lambda_i}],\qquad
\text{then}\quad
\mathfrak{M}=[\mathfrak{R}_1\ldots\mathfrak{R}_\sigma];
$$ {#f8}

[]{#b36 .cont} we show that a *decomposition of $\mathfrak{M}$ into relatively-prime-irreducible ideals* is thereby reached. First it is to be noted that Theorem XI remains applicable even if $\mathfrak{R}_i=[\mathfrak{Q}_{i_1}\ldots\mathfrak{Q}_{i\lambda_i}]$ is only a shortest representation, since by the supplement to Theorem IX the associated prime ideals are already uniquely defined by it. Now since no associated prime ideal $\mathfrak{P}_{i\mu}$ of $\mathfrak{R}_i$ is divisible by an associated prime ideal $\mathfrak{P}_{j\nu}$ of $\mathfrak{R}_j$, and conversely, $\mathfrak{R}_i$ and $\mathfrak{R}_j$ are mutually relatively prime by Theorem XI; and every single $\mathfrak{R}_i$ is relatively-prime-irreducible by Theorem XI because of the irreducibility property of the group $G_i$, since in the case of reducibility only ideals different from $\mathfrak{O}$ come into consideration. By Lemma V we have further a reduced representation, even if one had originally started only from a shortest representation by the $\mathfrak{Q}$. Conversely, by Theorem XI every decomposition into relatively-prime-irreducible ideals leads to the given division of the $\mathfrak{P}_{i\mu}$ into groups.

[]{#b37} Now let $\mathfrak{M}=[\bar{\mathfrak{R}}_1\ldots\bar{\mathfrak{R}}_\tau]$ be a *second representation of $\mathfrak{M}$ by relatively-prime-irreducible ideals*, which is reduced by Lemma V. Since then, as the resolution of the $\bar{\mathfrak{R}}$ into largest primary ideals shows, the associated prime ideals agree, the divisions of these prime ideals into groups, whose uniqueness was proved above, also agree. So we have $\tau=\sigma$; and the notation can be chosen so that []{.pb n=49}$\mathfrak{R}_i, \bar{\mathfrak{R}}_i$ belong to the same group. Then let

$$
\mathfrak{M}=[\mathfrak{R}_i,
\mathfrak{L}_i]=[\bar{\mathfrak{R}}_i,
\bar{\mathfrak{L}}_i]
$$ {#f10}

[]{#b39 .cont} be the representation by ideal and complement. Then, since $\bar{\mathfrak{R}}_i$ is assigned to the same group as $\mathfrak{R}_i$, by Theorem XI $\mathfrak{L}_i$ is also *relatively prime to $\bar{\mathfrak{R}}_i$*, and $\bar{\mathfrak{L}}_i$ *relatively prime to $\mathfrak{R}_i$*. Because

$$
\mathfrak{R}_i\cdot\mathfrak{L}_i\equiv0(\bar{\mathfrak{R}}_i),
\qquad
\bar{\mathfrak{R}}_i\cdot\bar{\mathfrak{L}}_i\equiv0(\mathfrak{R}_i)
$$ {#f11}

[]{#b40 .cont} we thus have

$$
\mathfrak{R}_i\equiv0(\bar{\mathfrak{R}}_i);
\qquad
\bar{\mathfrak{R}}_i\equiv0(\mathfrak{R}_i);
\qquad
\mathfrak{R}_i=\bar{\mathfrak{R}}_i.
$$ {#f12}

[]{#b41 .cont} This proves:

[]{#b42} *Theorem XII. Every ideal can be represented uniquely as the least common multiple of finitely many mutually relatively prime and relatively-prime-irreducible ideals.*

[^24]: The condition of being relatively prime is not symmetric. For example, $\mathfrak{R}=(x^2,y)$ is relatively prime to $\mathfrak{S}=(x)$; but $\mathfrak{S}$ is not relatively prime to $\mathfrak{R}$, since $\mathfrak{S}^2\equiv0(\mathfrak{R})$, but $\mathfrak{T}=\mathfrak{S}\not\equiv0(\mathfrak{R})$.

[^25]: This $\mathfrak{T}_0$ so defined agrees with the “residual module” of Lasker; and, in its extension to number modules instead of ideals, with the “quotient” of two modules in Dedekind. Lasker, loc. cit. p. 49, Dedekind (Zahlentheorie), p. 504.

[^26]: $\mathfrak{O}$ plays the part of the unit element only with respect to divisibility and least common multiple, not with respect to the formation of products. For instance, we have $\mathfrak{O}=(x)$ for the domain of all polynomials in $x$ with integer coefficients and without a constant term; $\mathfrak{O}=(2)$ for the domain of all even numbers.

[^27]: Definition of the associated prime ideals of $\mathfrak{R}$ at the end of § 5.

[^28]: $\mathfrak{R}^0$ is not defined, since $\Sigma$ need not contain the unit element; therefore the case $\tau=1$ had to be treated beforehand. $\tau=0$ is excluded, also in the case where $\Sigma$ contains a unit element, by the assumption on $\mathfrak{S}$.

[^29]: The existence of the decomposition can also be proved directly, in exact analogy with the existence, shown in § 2, of the decomposition into finitely many irreducible ideals.
