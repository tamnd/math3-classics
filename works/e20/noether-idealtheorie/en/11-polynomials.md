---
work: noether-idealtheorie
section: 11
title: "§ 10. Special case of the polynomial domain"
lang: en
translator: Claude Opus 5.6
source_hash: 86a0789f0470cd3c
---

[]{#b1} 1. Let the ring $\Sigma$ on which we base ourselves consist of all polynomials in $x_1 \ldots x_n$ with arbitrary complex coefficients, for which the finiteness condition is satisfied by Hilbert's theorem on the module basis (Ann. 36). We deal with the *connection of our theorems with the known theorems of elimination theory and module theory*.

[]{#b2} This connection is established by the following special case of a known theorem of Hilbert[^40]:

[]{#b3} If $f$ vanishes for every (finite) system of values of $x_1 \ldots x_n$ that is a zero of all polynomials of a prime ideal $\mathfrak{P}$ (a zero of $\mathfrak{P}$), then $f$ is divisible by $\mathfrak{P}$. In other words: a prime ideal $\mathfrak{P}$ consists of the *totality* of the polynomials that vanish at its zeros[^41].

[]{#b4} []{.pb n=58}So if a product $f\cdot g$ vanishes for all zeros of $\mathfrak{P}$, then at least one factor vanishes; the zeros form an *irreducible algebraic configuration*. If conversely one starts from this definition of the irreducible configuration, then it is seen that the totality of the polynomials that vanish on an irreducible configuration forms a prime ideal; prime ideal and irreducible configuration thus correspond to each other one-to-one. Because $\mathfrak{Q}\equiv 0\,(\mathfrak{P})$, $\mathfrak{P}^\varrho\equiv 0\,(\mathfrak{Q})$, further, the zeros of a primary ideal agree with those of its associated prime ideal[^42]. The representation of an ideal as the least common multiple of largest primary ideals therefore gives a resolution of all zeros of the ideal into irreducible configurations; and as Lasker has shown, the converse also holds. *The proof of uniqueness of the associated prime ideals therefore corresponds here to the fundamental theorem of elimination theory on the unique decomposability of an algebraic configuration into irreducible configurations*; for special polynomial domains, where there is no unique product representation of the polynomials by irreducible polynomials of the domain and consequently no elimination theory either, it can be regarded as the equivalent of this theorem of elimination theory.

[]{#b5} The irreducible configurations that correspond to the isolated primary ideals are exactly those that occur in the “minimal resolvent”[^43]; for the zeros of every non-isolated largest primary ideal are at the same time zeros of at least one isolated one, namely of one whose associated prime ideal is divisible by that of the non-isolated ideal. The uniqueness of the isolated primary ideals therefore gives, in the exponents, new invariant multiplicity numbers. The uniqueness theorems for the resolution of the primary ideals into irreducible ones can also be regarded as a completion of elimination theory in the sense of multiplicity.

[]{#b6} []{.pb n=59}After these remarks the different decompositions can be interpreted in their relation to the algebraic configurations. To the pairwise coprime ideals there correspond configurations that have no common zero; for the mutually relatively prime ideals no irreducible configuration of the one ideal is at the same time a common zero; the largest primary ideals vanish only on irreducible configurations that are all different from one another; in the decomposition into irreducible ideals the same irreducible configurations can also occur several times.

[]{#b7} Let it further be remarked that instead of the general polynomial domain one can also start from the domain of all homogeneous forms; for one easily convinces oneself that the general theorems are preserved also for the operations that hold there — addition is defined only for forms of equal degree[^44].

[]{#b8} By the above, a simplest example of the four different decompositions — for which the formulas follow below — is given, say, by a straight line and two intersecting straight lines skew to it, of which one contains a point different from the point of intersection with higher multiplicity. To the decomposition into coprime-irreducible ideals there corresponds the decomposition into the straight line and the configuration skew to it; in the decomposition into relatively-prime-irreducible ideals this configuration splits into the two straight lines; to the decomposition into largest primary ideals there corresponds a detachment of the point of higher multiplicity, while the decomposition into irreducible ideals requires a resolution of this point.

[]{#b9} If one takes this point as the origin, the straight line that passes through it as the $y$-axis, the straight line that intersects this one parallel to the $x$-axis, and the straight line skew to it parallel to the $z$-axis, then such a configuration is represented, say, by the following *irreducible ideals*[^45]:

$$
\begin{gathered}
\mathfrak{B}_1=(x-1,y);\qquad \mathfrak{B}_2=(y-1,z);\qquad \mathfrak{B}_3=(x,z);\qquad \mathfrak{B}_4=(x^3,y,z); \\
\mathfrak{B}_5=(x^2,y^2,z).
\end{gathered}
$$ {#f1}

[]{#b10 .cont} The *associated prime ideals* are:

$$
\mathfrak{P}_1=\mathfrak{B}_1;\qquad \mathfrak{P}_2=\mathfrak{B}_2;\qquad \mathfrak{P}_3=\mathfrak{B}_3;\qquad \mathfrak{P}_4=\mathfrak{P}_5=(x,y,z).
$$ {#f2}

[]{#b11 .cont} The *largest primary ideals* are:

$$
\mathfrak{Q}_1=\mathfrak{B}_1;\qquad \mathfrak{Q}_2=\mathfrak{B}_2;\qquad \mathfrak{Q}_3=\mathfrak{B}_3;\qquad \mathfrak{Q}_4=[\mathfrak{B}_4,\mathfrak{B}_5]=(x^3,y^2,x^2y,z).
$$ {#f3}

[]{#b12 .cont} The *relatively-prime-irreducible ideals* are:

$$
\mathfrak{R}_1=\mathfrak{Q}_1;\qquad \mathfrak{R}_2=\mathfrak{Q}_2;\qquad \mathfrak{R}_3=[\mathfrak{Q}_3,\mathfrak{Q}_4]=(x^3,x^2y,xy^2,z).
$$ {#f4}

[]{#b13 .cont} []{.pb n=60}The *coprime-irreducible ideals* are:

$$
\mathfrak{S}_1=\mathfrak{R}_1;\qquad \mathfrak{S}_2=[\mathfrak{R}_2,\mathfrak{R}_3]=((y-1)x^3,(y-1)x^2y,(y-1)xy^2,z).
$$ {#f5}

[]{#b14 .cont} From this we get the *total ideal*:

$$
\begin{gathered}
\mathfrak{M}=[\mathfrak{S}_1,\mathfrak{S}_2]=\mathfrak{S}_1\cdot\mathfrak{S}_2 \\
=((x-1)(y-1)x^3,(y-1)x^2y,(y-1)xy^2,(x-1)z,y(y-1)x^3,yz),
\end{gathered}
$$ {#f6}

[]{#b15 .cont} where

$$
1=-(y-1)x^3+(y-1)(x^3-1)+y,
$$ {#f7}

$$
(y-1)(x^3-1)+y\equiv 0\,(\mathfrak{S}_1);\qquad -(y-1)x^3\equiv 0\,(\mathfrak{S}_2).
$$ {#f8}

[]{#b16} Here the ideals $\mathfrak{B}_1$, $\mathfrak{B}_2$, $\mathfrak{B}_3$ are isolated, and so are uniquely determined also in the decompositions into irreducible and into largest primary ideals. The ideals $\mathfrak{B}_4$ and $\mathfrak{B}_5$, and $\mathfrak{Q}_4$, are non-isolated; they are not uniquely determined, but can be replaced, say, by $\mathfrak{D}_4=(x^3,y+\lambda x^2,z)$, $\mathfrak{D}_5=(x^2+\mu xy,y^2,z)$; likewise $\mathfrak{Q}_4$ can be replaced by

$$
\overline{\mathfrak{Q}}_4=(x^3,x^2y,y^2+\lambda xy,z).
$$ {#f10}

[]{#b18} 2. Just like the general polynomial domain (and the one with integer coefficients), every *finite integral domain of polynomials* also satisfies the finiteness condition[^46], as Hilbert's theorem on the module basis shows; here the coefficients can be assigned to an arbitrary field. We give one more example, for the *domain of all even polynomials*, as the simplest domain in which, because $x^2\cdot y^2=(xy)^2$, no unique product representation of the polynomials by irreducible polynomials of the domain exists. We have the same configuration as in the example above, which is now given by the *irreducible ideals*:

$$
\begin{gathered}
\mathfrak{B}_1=(x^2-1,xy,y^2,yz);\qquad \mathfrak{B}_2=(y^2-1,xz,yz,z^2); \\
\mathfrak{B}_3=(x^2,xy,xz,yz,z^2);\qquad \mathfrak{B}_4=(x^4,xy,y^2,xz,yz,z^2); \\
\mathfrak{B}_5=(x^2,y^2,xz,yz,z^2).
\end{gathered}
$$ {#f11}

[]{#b19} The *associated prime ideals* are:

$$
\mathfrak{P}_1=\mathfrak{B}_1;\qquad \mathfrak{P}_2=\mathfrak{B}_2;\qquad \mathfrak{P}_3=\mathfrak{B}_3;\qquad \mathfrak{P}_4=\mathfrak{P}_5=(x^2,xy,y^2,xz,yz,z^2).
$$ {#f12}

[]{#b20} That $\mathfrak{P}_1$ is a prime ideal follows from the fact that every polynomial of the domain is of the form:

$$
f\equiv\varphi(z^2)+xz\,\psi(z^2)\; (\mathfrak{P}_1).
$$ {#f13}

[]{#b21 .cont} So let

$$
f_1\equiv\varphi_1(z^2)+xz\,\psi_1(z^2);\qquad f_2\equiv\varphi_2(z^2)+xz\,\psi_2(z^2),
$$ {#f14}

[]{#b22 .cont} []{.pb n=61}then from $f_1\cdot f_2\equiv 0\,(\mathfrak{P}_1)$ there follow the equations:

$$
\varphi_1\varphi_2+z^2\psi_1\psi_2=0;\qquad \varphi_2\psi_1+\varphi_1\psi_2=0
$$ {#f15}

[]{#b23 .cont} and from this $f_1\equiv 0\,(\mathfrak{P}_1)$ or $f_2\equiv 0\,(\mathfrak{P}_1)$.

[]{#b23a} In just the same way it is seen that $\mathfrak{P}_2$ is a prime ideal; $\mathfrak{P}_3$ is a prime ideal, since every polynomial of the domain is congruent mod $\mathfrak{P}_3$ to a polynomial in $y^2$; $\mathfrak{P}_4$ consists of all polynomials of the domain. So $\mathfrak{B}_1$; $\mathfrak{B}_2$ and $\mathfrak{B}_3$ are also irreducible, being prime ideals; but $\mathfrak{B}_4$ and $\mathfrak{B}_5$ have each only the single proper divisor $\mathfrak{P}_4$, and so are necessarily irreducible.

[]{#b24} From the irreducible ideals there result the *largest primary* ones:

$$
\begin{gathered}
\mathfrak{Q}_1=\mathfrak{B}_1;\qquad \mathfrak{Q}_2=\mathfrak{B}_2;\qquad \mathfrak{Q}_3=\mathfrak{B}_3;\\
\mathfrak{Q}_4=[\mathfrak{B}_4,\mathfrak{B}_5]=(x^4,x^3y,y^2,xz,yz,z^2);
\end{gathered}
$$ {#f16}

[]{#b25 .cont} the *relatively-prime-irreducible ideals*:

$$
\mathfrak{R}_1=\mathfrak{Q}_1;\qquad \mathfrak{R}_2=\mathfrak{Q}_2;\qquad \mathfrak{R}_3=[\mathfrak{Q}_3,\mathfrak{Q}_4]=(x^4,x^3y,x^2y^2,xy^3,xz,yz,z^2),
$$ {#f17}

[]{#b26 .cont} the *coprime-irreducible ideals*:

$$
\begin{gathered}
\mathfrak{S}_1=\mathfrak{R}_1;\qquad \mathfrak{S}_2=[\mathfrak{R}_2,\mathfrak{R}_3] \\
=((y^2-1)x^4,(y^2-1)x^3y,(y^2-1)x^2y^2,(y^2-1)xy^3,xz,yz,z^2).
\end{gathered}
$$ {#f18}

[]{#b27 .cont} As in the first example we have:

$$
[\mathfrak{B}_4,\mathfrak{B}_5]=[\mathfrak{D}_4,\mathfrak{D}_5];
$$ {#f19}

[]{#b28 .cont} where

$$
\begin{gathered}
\mathfrak{D}_4=(x^4,xy+\lambda x^2,\ldots);\qquad \mathfrak{D}_5=(x^2+\mu xy,\ldots)\qquad \lambda\cdot\mu\ne1; \\
[\mathfrak{Q}_3,\mathfrak{Q}_4]=[\mathfrak{Q}_3,\overline{\mathfrak{Q}}_4];\quad\text{where}\quad \overline{\mathfrak{Q}}_4=(x^4,x^3y,y^2+\lambda xy,\ldots).
\end{gathered}
$$ {#f20}

[]{#b30} The remaining irreducible or largest primary ideals $\mathfrak{B}_1$, $\mathfrak{B}_2$, $\mathfrak{B}_3$ are uniquely determined, being isolated ideals.

[^40]: Über die vollen Invariantensysteme. Math. Ann. 42 (1893), § 3, p. 313.

[^41]: As Lasker [Math. Ann. 60 (1905), p. 607] has shown, this special case can also be proved directly in the case of homogeneous forms, and from it there then follows conversely again the theorem of Hilbert (in the homogeneous and the inhomogeneous case), which we can state thus: if an ideal $\mathfrak{R}$ vanishes at all zeros of $\mathfrak{M}$, then a power of $\mathfrak{R}$ is divisible by $\mathfrak{M}$. But this theorem, and likewise the special case, holds only if the range of values of the $x$ is *algebraically closed*; it can therefore not follow from our theorems alone, but must use the existence of roots, for instance at the place where it is used that an ideal whose zeros consist only of $x_1=0\ldots x_n=0$ contains all power products of the $x$ from a certain degree on. The rest of the proof can be somewhat simplified, compared with Lasker, by using our theorems. For Lasker must use Hilbert's theorem also to prove the decomposition of an ideal into largest primary ones.

[^42]: This property of a primary ideal, to have an irreducible configuration, is taken as the definition by Macaulay (compare the Introduction), while Lasker takes only the concept of the dimension (“Mannigfaltigkeit”) of a configuration into the definition, and otherwise defines abstractly. The primary ideals that vanish only for $x_1=0\ldots x_n=0$ have a special position in Lasker.

[^43]: Compare for instance J. König, Einleitung in die allgemeine Theorie der algebraischen Größen (Leipzig, Teubner, 1903), p. 235.

[^44]: But that here, in the case of ambiguity, inhomogeneous decompositions can exist besides homogeneous ones is shown by the example: $(x^3,xy,y^3)=[(x^3,y);(y^3,x)]=[(xy,x^3,y^3,x+y^2);(xy,x^3,y^3,y+x^2)]$.

[^45]: Of these the first three are irreducible, being prime ideals; $\mathfrak{B}_4$ since it has only the divisors $(x^2,y,z)$ and $(x,y,z)$; $\mathfrak{B}_5$ since *every* divisor contains the polynomial $xy$.

[^46]: If conversely the finiteness condition is satisfied for a polynomial domain, and if every polynomial admits at least one representation in which the multipliers are of lower degree in $x$, then the domain is a finite integral domain.
