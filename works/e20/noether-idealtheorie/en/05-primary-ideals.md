---
work: noether-idealtheorie
section: 5
title: "§ 4. Primary ideals. Uniqueness of the associated prime ideals in two different decompositions into irreducible ideals"
lang: en
translator: Claude Opus 5.6
source_hash: acd98f8858c17458
---

[]{#b1} In what follows we deal with the connection between primary and irreducible ideals.

[]{#b2} *Definition III. An ideal $\mathfrak{Q}$ is called primary if from $a\cdot b\equiv0(\mathfrak{Q})$; $a\not\equiv0(\mathfrak{Q})$ it necessarily follows that $b^\varkappa\equiv0(\mathfrak{Q})$, where the exponent $\varkappa$ is a finite number.*

[]{#b3} The definition can also be stated thus: if a product $a\cdot b$ is divisible by $\mathfrak{Q}$, then either one factor is divisible or a power of each factor. *If in particular $\varkappa$ is always equal to 1, then the ideal is called a prime ideal.*

[]{#b4} []{.pb n=38}From the definition of the primary (or prime) ideal there follows, by virtue of the existence of a basis, the following definition, which deals only with products of ideals[^16]:

[]{#b5} *Definition IIIa. An ideal $\mathfrak{Q}$ is called primary if from $\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{Q})$; $\mathfrak{A}\not\equiv0(\mathfrak{Q})$ it necessarily follows that $\mathfrak{B}^\lambda\equiv0(\mathfrak{Q})$. If $\lambda$ is always equal to 1, then the ideal is called a prime ideal. For a prime ideal $\mathfrak{P}$ it therefore always follows from $\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{P})$, $\mathfrak{A}\not\equiv0(\mathfrak{P})$ that $\mathfrak{B}\equiv0(\mathfrak{P})$.*

[]{#b6} For since Definition III is contained in IIIa as the special case $\mathfrak{A}=(a)$, $\mathfrak{B}=(b)$, every ideal that is primary by IIIa is also primary by III. Conversely, let $\mathfrak{Q}$ be primary by III, and let the assumption of IIIa be satisfied: $\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{Q})$, so that either $\mathfrak{A}\equiv0(\mathfrak{Q})$ follows, or there is at least one quantity $a\equiv0(\mathfrak{A})$ such that $a\cdot\mathfrak{B}\equiv0(\mathfrak{Q})$, $a\not\equiv0(\mathfrak{Q})$. If now $b_1\ldots b_r$ is an ideal basis of $\mathfrak{B}$, then, since $a\cdot b_i\equiv0(\mathfrak{Q})$, we have by Definition III:

$$
b_1^{\varkappa_1}\equiv0(\mathfrak{Q});\quad\ldots;\quad
b_r^{\varkappa_r}\equiv0(\mathfrak{Q}).
$$ {#f1}

[]{#b7} Because $b=f_1b_1+\ldots+f_r b_r+n_1b_1+\ldots+n_r b_r$, for $\lambda=\varkappa_1+\ldots+\varkappa_r$ the product of any $\lambda$ quantities $b$ is therefore divisible by $\mathfrak{Q}$, and this proves that Definition IIIa is satisfied for ideals that are primary by III. For prime ideals $\mathfrak{P}$ in particular, it follows from $a\cdot\mathfrak{B}\equiv0(\mathfrak{P})$, hence also $a\cdot b\equiv0(\mathfrak{P})$ for every $b\equiv0(\mathfrak{B})$, and from $a\not\equiv0(\mathfrak{P})$, that $b\equiv0(\mathfrak{P})$ and hence $\mathfrak{B}\equiv0(\mathfrak{P})$. This shows that the two definitions are equivalent.

[]{#b8} The connection between primary and prime ideals is established by the remark that the totality $\mathfrak{P}$ of all elements $p$ with the property that a power of $p$ is divisible by $\mathfrak{Q}$ forms a *prime ideal*. First, it is clear that $\mathfrak{P}$ is an ideal, since along with $p_1$ and $p_2$ also $a p_1$ and $(p_1-p_2)$ have the property mentioned. By the basis argument used for the definition of IIIa we further get the existence of a number $\lambda$ such that $\mathfrak{P}^\lambda\equiv0(\mathfrak{Q})$.

[]{#b9} Now let

$$
a\cdot b\equiv0(\mathfrak{P});\qquad a\not\equiv0(\mathfrak{P}),
$$ {#f2}

[]{#b10 .cont} then by the definition of $\mathfrak{P}$ we have:

$$
a^\lambda\cdot b^\lambda\equiv0(\mathfrak{Q});\qquad a^\lambda\not\equiv0(\mathfrak{Q});
$$ {#f3}

[]{#b11 .cont} hence by the definition of $\mathfrak{Q}$:

$$
b^{\lambda\varkappa}\equiv0(\mathfrak{Q})\qquad\text{and consequently}\qquad b\equiv0(\mathfrak{P}),
$$ {#f4}

[]{#b12 .cont} by which $\mathfrak{P}$ *is shown to be a prime ideal*. $\mathfrak{P}$ is also defined as the greatest common divisor of all ideals $\mathfrak{B}$ with the property that a power of $\mathfrak{B}$ is divisible by $\mathfrak{Q}$. For by definition every such $\mathfrak{B}$ is []{.pb n=39}divisible by $\mathfrak{P}$; hence so is the greatest common divisor $\mathfrak{D}$ of these $\mathfrak{B}$. Conversely, $\mathfrak{P}$ is itself an ideal $\mathfrak{B}$, hence divisible by $\mathfrak{D}$, which shows that $\mathfrak{P}=\mathfrak{D}$. Thus $\mathfrak{P}$ is a prime ideal that is a divisor of $\mathfrak{Q}$ and of which a power is divisible by $\mathfrak{Q}$; by this property it is uniquely defined. For from

$$
\mathfrak{Q}\equiv0(\mathfrak{P});\qquad \mathfrak{P}^\lambda\equiv0(\mathfrak{Q});
\qquad
\mathfrak{Q}\equiv0(\bar{\mathfrak{P}});\qquad \bar{\mathfrak{P}}^{\mu}\equiv0(\mathfrak{Q})
$$ {#f5}

[]{#b13 .cont} it follows that

$$
\mathfrak{P}^\lambda\equiv0(\bar{\mathfrak{P}});\qquad
\bar{\mathfrak{P}}^{\mu}\equiv0(\mathfrak{P});
$$ {#f6}

[]{#b14 .cont} hence by the property of the prime ideals:

$$
\mathfrak{P}\equiv0(\bar{\mathfrak{P}});\qquad
\bar{\mathfrak{P}}\equiv0(\mathfrak{P});\qquad
\mathfrak{P}=\bar{\mathfrak{P}}.
$$ {#f7}

[]{#b15 .cont} To sum up, we have

[]{#b16} *Theorem V. For every primary ideal $\mathfrak{Q}$ there exists one and only one prime ideal $\mathfrak{P}$ that is a divisor of $\mathfrak{Q}$ and of which a power is divisible by $\mathfrak{Q}$; $\mathfrak{P}$ shall be called the “associated prime ideal”*[^17]. *$\mathfrak{P}$ is defined as the greatest common divisor of all ideals $\mathfrak{B}$ with the property that a power of $\mathfrak{B}$ is divisible by $\mathfrak{Q}$. If $\varrho$ is the smallest number such that $\mathfrak{P}^\varrho\equiv0(\mathfrak{Q})$, then $\varrho$ shall be called the exponent of $\mathfrak{Q}$*[^18].

[]{#b17} We now prove, as the connection between primary and irreducible:

[]{#b18} *Theorem VI. Every ideal that is not primary is reducible; in other words: every irreducible ideal is primary*[^19].

[]{#b19} Let $\mathfrak{K}$ be an ideal that is *not primary*, so that by Definition III there exists at least one pair of quantities $a,b$ such that

$$
a\cdot b\equiv0(\mathfrak{K});\qquad
a\not\equiv0(\mathfrak{K});\qquad
b^\varkappa\not\equiv0(\mathfrak{K})\quad\text{for every }\varkappa. \tag{3}
$$ {#f8}

[]{#b20 .cont} []{.pb n=40}We now form the two ideals:

$$
\mathfrak{L}_0=(\mathfrak{K},a);\qquad \mathfrak{N}_0=(\mathfrak{K},b),
$$ {#f9}

[]{#b21 .cont} which by (3) are proper divisors of $\mathfrak{K}$ and for which by (3) we have:

$$
\mathfrak{L}_0\cdot\mathfrak{N}_0\equiv0(\mathfrak{K}). \tag{4}
$$ {#f10}

[]{#b22 .cont} For the elements $f$ of the least common multiple $\mathfrak{K}_0=[\mathfrak{L}_0,\mathfrak{N}_0]$ there is now this alternative:

[]{#b23} *Either* from

$$
f\equiv0(\mathfrak{L}_0);\qquad f\equiv0(\mathfrak{N}_0),
\qquad\text{i.e.}\qquad f\equiv a_1\cdot b\;(\mathfrak{K})
$$ {#f11}

[]{#b24 .cont} there always follows a representation:

$$
f\equiv l_0\cdot b\;(\mathfrak{K});\qquad l_0\equiv0(\mathfrak{L}_0);
$$ {#f12}

[]{#b25 .cont} hence by (4): $f\equiv0(\mathfrak{K})$, so that $\mathfrak{K}_0\equiv0(\mathfrak{K})$, and because $\mathfrak{K}\equiv0(\mathfrak{K}_0)$ also $\mathfrak{K}=\mathfrak{K}_0$, by which $\mathfrak{K}$ is shown to be *reducible*.

[]{#b26} *Or* there is at least one $f\equiv0(\mathfrak{K}_0)$ for which no such $l_0$ exists. We then form, with the $a_1$ that belongs to this $f$:

$$
\mathfrak{L}_1=(\mathfrak{L}_0,a_1)=(\mathfrak{K},a,a_1);\qquad
\mathfrak{N}_1=(\mathfrak{K},b^2).
$$ {#f13}

[]{#b27 .cont} Then, because $a_1\cdot b\equiv0(\mathfrak{L}_0)$, we also have by (4):

$$
\mathfrak{L}_1\cdot\mathfrak{N}_1\equiv0(\mathfrak{K}); \tag{4'}
$$ {#f14}

[]{#b28 .cont} and $\mathfrak{L}_1$ becomes a *proper* divisor of $\mathfrak{L}_0$.

[]{#b29} For the elements $f$ of $\mathfrak{K}_1=[\mathfrak{L}_1,\mathfrak{N}_1]$ there is the same alternative:

[]{#b30} *Either* from

$$
f\equiv0(\mathfrak{L}_1);\qquad f\equiv0(\mathfrak{N}_1);
$$ {#f15}

[]{#b30a .cont} i.e. $f\equiv a_2\cdot b^2\;(\mathfrak{K})$, it always follows that

$$
f\equiv l_1\cdot b^2;\qquad l_1\equiv0(\mathfrak{L}_1);
$$ {#f16}

[]{#b31 .cont} and hence by (4'):

$$
\mathfrak{K}=\mathfrak{K}_1.
$$ {#f16a}

[]{#b32} *Or* for at least one $f$ there is no such $l_1$, which leads to the formation of $\mathfrak{L}_2=(\mathfrak{L}_1,a_2)$, $\mathfrak{N}_2=(\mathfrak{K},b^{2^2})$, with $\mathfrak{L}_2\cdot\mathfrak{N}_2\equiv0(\mathfrak{K})$, where $\mathfrak{L}_2$ is a *proper* divisor of $\mathfrak{L}_1$. — Continuing in this way, we define in general:

$$
\mathfrak{L}_0=(\mathfrak{K},a);\quad
\mathfrak{L}_1=(\mathfrak{L}_0,a_1);\quad\ldots;\quad
\mathfrak{L}_\nu=(\mathfrak{L}_{\nu-1},a_\nu);\quad\ldots;
$$ {#f17}

$$
\mathfrak{N}_0=(\mathfrak{K},b);\quad
\mathfrak{N}_1=(\mathfrak{K},b^2);\quad\ldots;\quad
\mathfrak{N}_\nu=(\mathfrak{K},b^{2^\nu});\quad\ldots,
$$ {#f18}

[]{#b33 .cont} where the $a_i$ are defined by the condition that there is an $f$ such that

$$
f\equiv0(\mathfrak{L}_{i-1});\qquad f\equiv0(\mathfrak{N}_{i-1}),
$$ {#f19}

[]{#b33a .cont} i.e.

$$
f\equiv a_i\cdot b^{2^{i-1}}\;(\mathfrak{K});
\qquad\text{but}\qquad a_i\not\equiv0(\mathfrak{L}_{i-1})
$$ {#f20}

[]{#b34 .cont} Accordingly we have in general $\mathfrak{L}_i\cdot\mathfrak{N}_i\equiv0(\mathfrak{K})$, $\mathfrak{N}_i$ is by (3) a *proper* divisor []{.pb n=41}of $\mathfrak{K}$, and $\mathfrak{L}_i$ is a *proper* divisor of $\mathfrak{L}_{i-1}$. By Theorem I of the finite chain the *chain of the $\mathfrak{L}$ must therefore break off after finitely many terms, say with $\mathfrak{L}_n$*. For every $f\equiv0(\mathfrak{L}_n)$; $f\equiv0(\mathfrak{N}_n)$ we therefore have $f\equiv l_n\cdot b^{2^n}\;(\mathfrak{K})$ with $l_n\equiv0(\mathfrak{L}_n)$, and consequently, by the above argument, $\mathfrak{K}=[\mathfrak{L}_n,\mathfrak{N}_n]$, *by which $\mathfrak{K}$ is shown to be reducible*.

[]{#b35} From what has just been proved, the *uniqueness of the associated prime ideals* results as follows:

[]{#b36} Let

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]=[\mathfrak{D}_1\ldots\mathfrak{D}_k]
$$ {#f21}

[]{#b37 .cont} be two shortest, hence reduced, representations of $\mathfrak{M}$ as the least common multiple of irreducible ideals, whose number is the same by Theorem IV. Then by this theorem the intermediate representations that occur there (where, as noted there, the index $j_i=i$ can be put) are also shortest representations:

$$
\mathfrak{M}=[\mathfrak{D}_1\ldots\mathfrak{D}_{i-1}\mathfrak{B}_i\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]
=[\mathfrak{D}_1\ldots\mathfrak{D}_{i-1}\mathfrak{D}_i\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]
=[\bar{\mathfrak{A}}_i,\mathfrak{B}_i]=[\bar{\mathfrak{A}}_i,\mathfrak{D}_i]
$$ {#f22}

[]{#b38 .cont} Hence we have:

$$
\bar{\mathfrak{A}}_i\cdot\mathfrak{B}_i\equiv0(\mathfrak{D}_i),\qquad \bar{\mathfrak{A}}_i\not\equiv0(\mathfrak{D}_i);
\qquad
\bar{\mathfrak{A}}_i\cdot\mathfrak{D}_i\equiv0(\mathfrak{B}_i),\qquad \bar{\mathfrak{A}}_i\not\equiv0(\mathfrak{B}_i).
$$ {#f23}

[]{#b39 .cont} Now since by Theorem VI the irreducible ideals $\mathfrak{B}_i$ and $\mathfrak{D}_i$ are primary, there follows from this the existence of two numbers $\lambda_i$ and $\mu_i$ such that

$$
\mathfrak{B}_i^{\lambda_i}\equiv0(\mathfrak{D}_i);\qquad
\mathfrak{D}_i^{\mu_i}\equiv0(\mathfrak{B}_i). \tag{5}
$$ {#f24}

[]{#b40 .cont} If now $\mathfrak{P}_i$ and $\bar{\mathfrak{P}}_i$ denote the associated prime ideals of $\mathfrak{B}_i$ and $\mathfrak{D}_i$ respectively, so that $\mathfrak{P}_i^{\varrho_i}\equiv0(\mathfrak{B}_i)$; $\bar{\mathfrak{P}}_i^{\sigma_i}\equiv0(\mathfrak{D}_i)$, then we have by (5):

$$
\mathfrak{P}_i^{\lambda_i\varrho_i}\equiv0(\bar{\mathfrak{P}}_i);
\qquad
\bar{\mathfrak{P}}_i^{\mu_i\sigma_i}\equiv0(\mathfrak{P}_i),
$$ {#f25}

[]{#b41 .cont} and from this by the property of the prime ideals:

$$
\mathfrak{P}_i\equiv0(\bar{\mathfrak{P}}_i);
\qquad
\bar{\mathfrak{P}}_i\equiv0(\mathfrak{P}_i);
\qquad
\mathfrak{P}_i=\bar{\mathfrak{P}}_i.
$$ {#f26}

[]{#b42 .cont} This proves:

[]{#b43} *Theorem VII. In two different shortest representations of an ideal as the least common multiple of irreducible ideals the associated prime ideals agree; among them equal ones*[^20] *may also occur, and then equally often in each decomposition. Consequently the ideals themselves can be paired in at least one way such that in each case a power of the one ideal $\mathfrak{B}_i$ is divisible by the []{.pb n=42}corresponding $\mathfrak{D}_i$, and conversely. Their number is the same by Theorem IV*[^21].

[^16]: By the product $\mathfrak{A}\cdot\mathfrak{B}$ of two ideals is understood, as usual, the ideal that consists of the totality of the quantities $a\cdot b$ and their finite sums.

[^17]: That the converse does not hold is shown by the example $\mathfrak{M}=(x^2,xy)$. The prime ideal $(x)$ satisfies all conditions, but $\mathfrak{M}$ is not primary.

[^18]: That in general we do not have $\mathfrak{P}^\varrho=\mathfrak{Q}$, as we have in the domain of the rational integers or of the algebraic integers, is shown by the example: $\mathfrak{Q}=(x^2,y)$; $\mathfrak{P}=(x,y)$; $\mathfrak{P}^2=(x^2,xy,y^2)\equiv0(\mathfrak{Q})$; but $\mathfrak{Q}\not\equiv0(\mathfrak{P}^2)$; so $\mathfrak{Q}$ is different from $\mathfrak{P}^2$.

[^19]: That the converse does not hold here is shown for instance by the example: $\mathfrak{Q}=(x^2,xy,y^\lambda)=[(x^2,y),(x,y^\lambda)]$, where $\lambda\geqq2$. Here $\mathfrak{Q}$ is primary, but reducible. (That $\mathfrak{Q}$ is primary follows from the fact that it contains all power products of dimension $\lambda$ in $x,y$; so for every polynomial without a constant term a power is divisible by $\mathfrak{Q}$. But if in $a\cdot b\equiv0(\mathfrak{Q})$ the polynomial $b$ contains a constant term — so that $b^\varkappa\not\equiv0(\mathfrak{Q})$ for every $\varkappa$ —, then $a$ must be divisible by $\mathfrak{Q}$, since, because the basis polynomials of $\mathfrak{Q}$ are homogeneous, every homogeneous part of $a\cdot b$ is divisible by $\mathfrak{Q}$.)

[^20]: This is shown for instance by the example of $^{19)}$: $(x^2,xy,y^\lambda)=[(x^2,y),(x,y^\lambda)]$, where $\lambda\geqq2$. The two associated prime ideals here are: $(x,y)$.

[^21]: For the uniqueness of the “isolated” ideals contained among the irreducible ideals compare § 7.
