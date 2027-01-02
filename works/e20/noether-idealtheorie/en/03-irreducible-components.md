---
work: noether-idealtheorie
section: 3
title: "§ 2. Representation of an ideal as the least common multiple of finitely many irreducible ideals"
lang: en
translator: Claude Opus 5.6
source_hash: e44d7356d3a3aaf8
---

[]{#b1} The *least common multiple* $[\mathfrak{B}_1,\mathfrak{B}_2,\ldots,\mathfrak{B}_k]$ of the ideals $\mathfrak{B}_1,\mathfrak{B}_2,\ldots,\mathfrak{B}_k$ is defined as usual as the totality of the elements that are divisible by $\mathfrak{B}_1$, by $\mathfrak{B}_2$, $\ldots$ and by $\mathfrak{B}_k$; in signs:

$$
\text{from } f\equiv0(\mathfrak{B}_i),\quad (i=1,2,\ldots,k),
\quad\text{follows: }\quad
f\equiv0([\mathfrak{B}_1,\mathfrak{B}_2,\ldots,\mathfrak{B}_k])
$$ {#f1}

[]{#b2 .cont} and conversely. The least common multiple is again an ideal; we also call the ideals $\mathfrak{B}_i$ *components of the decomposition*.

[]{#b3} *Definition I. A representation $\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]$ is called a reduced representation if no $\mathfrak{B}_i$ divides the least common multiple $\mathfrak{A}_i$ of the remaining ideals, and if no $\mathfrak{B}_i$ can be replaced by a proper divisor[^10]. If the conditions are satisfied only for the ideal $\mathfrak{B}_i$, then []{.pb n=32}the representation is called reduced with respect to $\mathfrak{B}_i$. The least common multiple $\mathfrak{A}_i=[\mathfrak{B}_1,\ldots,\mathfrak{B}_{i-1},\mathfrak{B}_{i+1},\ldots,\mathfrak{B}_k]$ is called the complement of $\mathfrak{B}_i$. Representations for which only the first condition is satisfied are called shortest representations.*

[]{#b4} In representing an ideal as a least common multiple it is now enough to restrict oneself to reduced representations, by

[]{#b5} *Lemma I. Every representation of an ideal as the least common multiple of finitely many ideals can be replaced in at least one way by a reduced representation; in particular, such a representation can be reached by successive decomposition.*

[]{#b6} For let $\mathfrak{M}=[\mathfrak{B}_1^*\ldots\mathfrak{B}_l^*]$ be an arbitrary representation of $\mathfrak{M}$; then we omit, one after the other, those $\mathfrak{B}_i^*$ that divide the least common multiple of the ones left standing. Since the remaining ideals still give $\mathfrak{M}$, in the representation that arises in this way:

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]=[\mathfrak{A}_i,\mathfrak{B}_i]
$$ {#f2}

[]{#b7 .cont} the first condition is then satisfied, and so it is a shortest representation; and this condition remains satisfied if one replaces any $\mathfrak{B}_i$ by a proper divisor. The second condition, however, can always be satisfied by the theorem of the finite chain (Theorem I). For if we put:

$$
\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{B}_i]=[\mathfrak{A}_i,\mathfrak{B}_i^{(1)}]
=\ldots=[\mathfrak{A}_i,\mathfrak{B}_i^{(\nu)}],\ldots,
$$ {#f3}

[]{#b8 .cont} where each $\mathfrak{B}_i^{(\nu)}$ is a proper divisor of the one immediately before it, then by this theorem the chain $\mathfrak{B}_i,\mathfrak{B}_i^{(1)},\ldots,\mathfrak{B}_i^{(\nu)},\ldots$ must break off after finitely many steps; in the representation: $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{B}_i^{(n)}]$, therefore, $\mathfrak{B}_i^{(n)}$ can be replaced by no proper divisor; and this holds a fortiori if one replaces $\mathfrak{A}_i$ by a proper divisor. So if one applies the procedure to each $\mathfrak{B}_i$ in turn, forming each time the complement with the $\mathfrak{B}$ already reduced, there arises a reduced representation[^11].

[]{#b9} In order to obtain such a representation successively, it has to be shown that from the single reduced representations:

$$
\mathfrak{M}=[\mathfrak{B}_1,\mathfrak{C}_1],\quad
\mathfrak{C}_1=[\mathfrak{B}_2,\mathfrak{C}_2],\quad\ldots,\quad
\mathfrak{C}_{l-1}=[\mathfrak{B}_l,\mathfrak{C}_l]
$$ {#f4}

[]{#b10 .cont} it follows that the representation arising from them: $\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_l\mathfrak{C}_l]$ []{.pb n=33}is reduced too. For this it is enough to show that, with the reduced representations:

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_\varrho\mathfrak{C}];\qquad
\mathfrak{C}=[\mathfrak{C}_1,\mathfrak{C}_2]\quad\text{also}\quad
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_\varrho\mathfrak{C}_1\mathfrak{C}_2]
$$ {#f5}

[]{#b11 .cont} is reduced. Indeed, here by assumption no $\mathfrak{B}$ divides its complement; if this were the case for a $\mathfrak{C}_i$, then, contrary to the assumption, $\mathfrak{C}$ could be replaced by a proper divisor in the first representation, since by the second reduced representation $\mathfrak{C}_1$ and $\mathfrak{C}_2$ are proper divisors of $\mathfrak{C}$; so the representation is a shortest one. Furthermore, by assumption no $\mathfrak{B}$ can be replaced by a proper divisor; if this were the case for a $\mathfrak{C}_i$, it would correspond, contrary to the assumption, to replacing $\mathfrak{C}$ by a proper divisor, since the representation for $\mathfrak{C}$ is reduced. Thus the *lemma is proved*.

[]{#b12} *Definition II. An ideal $\mathfrak{M}$ is called reducible if it can be represented as the least common multiple of two proper divisors; in the opposite case $\mathfrak{M}$ is called irreducible.*

[]{#b13} By means of Theorem I of the finite chain, and using the reduced representation, we now prove

[]{#b14} *Theorem II. Every ideal can be represented as the least common multiple of finitely many irreducible ideals*[^12].

[]{#b15} For an arbitrary ideal $\mathfrak{M}$ is either irreducible; then $\mathfrak{M}=[\mathfrak{M}]$ is a representation as Theorem II requires; or else we have $\mathfrak{M}=[\mathfrak{B}_1,\mathfrak{C}_1]$, where $\mathfrak{B}_1,\mathfrak{C}_1$ are proper divisors of $\mathfrak{M}$, and where by Lemma I the representation can be assumed to be reduced. For $\mathfrak{C}_1$ the same alternative holds; either it is irreducible, or there is a reduced representation: $\mathfrak{C}_1=[\mathfrak{B}_2,\mathfrak{C}_2]$.

[]{#b16} Continuing in this way, one obtains the series of reduced representations:

$$
\begin{aligned}
\mathfrak{M}&=[\mathfrak{B}_1,\mathfrak{C}_1];\qquad
\mathfrak{C}_1=[\mathfrak{B}_2,\mathfrak{C}_2];\quad\ldots,\\
\mathfrak{C}_{\nu-1}&=[\mathfrak{B}_\nu,\mathfrak{C}_\nu];\quad\ldots.
\end{aligned} \tag{1}
$$ {#f6}

[]{#b17} In the chain $\mathfrak{C}_1,\mathfrak{C}_2,\ldots,\mathfrak{C}_\nu,\ldots$ each $\mathfrak{C}_i$ is thus a proper divisor of the one immediately before it, and consequently the chain breaks off after finitely many steps; there is an index $n$ such that $\mathfrak{C}_n$ is irreducible. Further, by Lemma I the representation: $\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_n\mathfrak{C}_n]$ is reduced; so $\mathfrak{C}_n$ cannot divide its complement $\mathfrak{A}_n$, and in the representation: $\mathfrak{M}=[\mathfrak{A}_n,\mathfrak{C}_n]$, $\mathfrak{C}_n$ can be replaced by no proper divisor. If one replaces []{.pb n=34}$\mathfrak{A}_n$, where necessary, by a proper divisor[^13], so that the representation becomes reduced, then it is shown that every *reducible ideal admits a reduced representation as the least common multiple of an irreducible ideal and an ideal complementary to it*. In the series (1), therefore, all $\mathfrak{B}_i$ can be assumed to be irreducible without restriction of generality; the repetition of the above argument gives the existence of an irreducible $\mathfrak{C}_n$, and with this *Theorem* II *is proved*.

[^10]: An example of a representation that is not reduced is: $(x^2,xy)=[(x),(x^2,xy,y^\lambda)]$ for every exponent $\lambda\geqq2$; the representation $[(x),(x^2,y)]$ corresponding to $\lambda=1$ is a reduced one belonging to it. (This representation was given to me by K. Hentzelt, who fell in the war, as the simplest example of a non-unique decomposition into primary ideals.)

[^11]: That such a representation is not uniquely defined by the given one is shown by the previous example. For $(x^2,xy)=[(x),(x^2,xy,y^\lambda)]$, where $\lambda\geqq2$, besides $[(x),(x^2,y)]$ also $[(x),(x^2,\mu x+y)]$ for arbitrary $\mu$ is a reduced representation.

[^12]: That such a representation is in general not unique is shown by the previous example: $(x^2,xy)=[(x),(x^2,\mu x+y)]$. The two components are irreducible for arbitrary $\mu$. For all divisors of $(x)$ are of the form $(x,g(y))$, where $g(y)$ means a polynomial in $y$; so the least common multiple of two of them also has this form, and is therefore a proper divisor of $(x)$; $(x^2,\mu x+y)$ has only the *one* divisor $(x,y)$, and so is necessarily irreducible as well.

[^13]: In fact the representation is reduced with respect to $\mathfrak{A}_n$ too, as will be shown in § 3 (Lemma IV) as the converse of Lemma I.
