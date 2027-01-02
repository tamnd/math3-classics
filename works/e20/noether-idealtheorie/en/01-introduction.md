---
work: noether-idealtheorie
section: 1
title: "Introduction"
lang: en
translator: Claude Opus 5.6
source_hash: b0ff824fbab05af3
---

[]{#b1 .center} []{.pb n=24}By Emmy Noether in Göttingen.

## Contents. {#h1}

[]{#v1}
Introduction.
§ 1. Ring, ideal, finiteness condition.
§ 2. Representation of an ideal as the least common multiple of finitely many irreducible ideals.
§ 3. Equality of the number of components in two different decompositions into irreducible ideals.
§ 4. Primary ideals. Uniqueness of the associated prime ideals in two different decompositions into irreducible ideals.
§ 5. Representation of an ideal as the least common multiple of largest primary ideals. Uniqueness of the associated prime ideals.
§ 6. Unique representation of an ideal as the least common multiple of relatively-prime-irreducible ideals.
§ 7. Uniqueness of the isolated ideals.
§ 8. Unique representation of an ideal as a product of coprime-irreducible ideals.
§ 9. Extension of the investigation to modules. Equality of the number of components in decompositions into irreducible modules.
§ 10. Special case of the polynomial domain.
§ 11. Examples from number theory and the theory of differential expressions.
§ 12. Example from the theory of elementary divisors.

[]{.pb n=25}

## Introduction. {#h2}

[]{#b2} The content of the present paper is the *transfer of the decomposition theorems of the rational integers, and of the ideals in algebraic number fields, to ideals in arbitrary integral domains and, more generally, in arbitrary rings*. So that this transfer can be understood, I first state the decomposition theorems for the rational integers in a form that differs a little from the usual one.

[]{#b3} If in

$$
a=p_1^{\varrho_1}p_2^{\varrho_2}\ldots p_\sigma^{\varrho_\sigma}=q_1q_2\ldots q_\sigma
$$ {#f1}

[]{#b4 .cont} one regards the prime powers $q_i$ as components of the decomposition, then these components have the following characteristic properties:

[]{#b5} 1. They are *coprime in pairs*; but no $q$ can be represented as a product of numbers that are coprime in pairs, and so irreducibility holds in this sense. From the coprimeness in pairs it follows also that the product $q_1\ldots q_\sigma$ is equal to the least common multiple $[q_1\ldots q_\sigma]$.

[]{#b6} 2. Any two of the components, $q_i$ and $q_k$, are *relatively prime*; that is, if $b\cdot q_i$ is divisible by $q_k$, then $b$ is divisible by $q_k$. In this sense too irreducibility holds.

[]{#b7} 3. Each $q$ is *primary*; that is, if a product $b\cdot c$ is divisible by $q$, but $b$ is not divisible, then a power[^1] of $c$ is divisible. Moreover, the representation is one by *largest primary components*, since the product of two different $q$ is no longer primary. With respect to the decomposition into largest primary components the $q$ are irreducible as well.

[]{#b8} 4. Each $q$ is *irreducible* in the sense that it cannot be represented as the least common multiple of two proper divisors.

[]{#b9} The connection of these primary numbers $q$ with the prime numbers $p$ is that for each $q$ there is one and (apart from the sign) only one $p$ that is a divisor of $q$ and of which a power is divisible by $q$: the associated prime number. If $p^\varrho$ is the lowest such power — $\varrho$ the exponent of $q$ —, then here in particular $p^\varrho$ is equal to $q$. The *uniqueness theorem* can now be stated as follows:

[]{#b10} *In two different decompositions of a rational integer into the irreducible, largest primary components $q$, the number of the components, the associated prime numbers (up to the sign) and the exponents agree. Because $p^\varrho=q$, it follows that the $q$ themselves also agree (up to the sign).*

[]{#b11} []{.pb n=26}As is well known, the indeterminacy that comes from the sign is removed if, in place of the numbers, one considers the ideals derived from them (all numbers divisible by $a$); then the formulation holds in exactly the same way for the unique decomposition of the ideals of the (finite) algebraic number fields into powers of prime ideals.

[]{#b12} In what follows (§ 1) we now start from a general ring, which has to satisfy only the *finiteness condition* that every ideal of the domain has a finite ideal basis. For without such a finiteness condition irreducible ideals and prime ideals would not have to exist, as is shown by the domain of *all* algebraic integers, in which there is no decomposition into prime ideals.

[]{#b13} It turns out that — corresponding to the four characteristic properties of the components $q$ — there exist in general *four separate decompositions, which arise from one another successively by subdivision*. Here the decomposition into coprime-irreducible ideals is a representation as a product, and the other three decompositions are a reduced (§ 2) representation as a least common multiple. The connection between a primary ideal — the irreducible ideals are primary too — and the associated prime ideal is also preserved: for every primary ideal $\mathfrak{Q}$ there is uniquely determined an associated prime ideal $\mathfrak{P}$, which is a divisor of $\mathfrak{Q}$ and of which a power is divisible by $\mathfrak{Q}$. If $\mathfrak{P}^\varrho$ is the lowest such power — $\varrho$ the exponent of $\mathfrak{Q}$ —, then here, however, $\mathfrak{P}^\varrho$ need not agree with $\mathfrak{Q}$. The *uniqueness theorem* now reads as follows:

[]{#b14} *The decompositions 1 and 2 are unique; in two different decompositions 3 or 4 the number of the components and the associated prime ideals agree*[^2]*; the isolated ideals (§ 7) that occur among the components are uniquely determined.*

[]{#b15} For the proof of the decomposition theorems, we derive from the finiteness condition the “theorem of the finite chain”, which Dedekind was the first to state, for finite number modules; and from it we derive the representation 4 of every ideal as the least common multiple of finitely many irreducible ideals. By a transformation of the concept of the reducibility of a component, this gives the fundamental *uniqueness theorem for the decomposition 4 into irreducible ideals*. By combining finitely many components at a time we ascend to the other decompositions, whose uniqueness theorems result as a consequence of uniqueness theorem 4.

[]{#b16} []{.pb n=27}Finally it is shown (§ 9) that the representation by finitely many *irreducible* components holds under weaker assumptions as well; the commutativity of the ring is not required, and it is enough to consider, in place of an ideal, a module with respect to the domain. In this more general case there still holds the *equality of the number of components* in two different decompositions, whereas the concepts prime and primary are tied to commutativity and to the concept of an ideal; the concept coprime, on the other hand, is preserved for ideals in noncommutative domains.

[]{#b17} The simplest ring for which the four separate decompositions really occur is the domain of all polynomials in $n$ variables with arbitrary complex coefficients. Here the single decompositions can be interpreted irrationally through the behaviour of the algebraic configurations, and the uniqueness theorem for the associated prime ideals corresponds to the fundamental theorem of elimination theory on the unique decomposability of the algebraic configurations into irreducible ones. Further examples are given by all finite integral domains of polynomials (§ 10). But even the simple domain of all even numbers, and more generally of all numbers divisible by a fixed number, already offers an example of decompositions that are in part separate (§ 11). An example of ideal theory in noncommutative domains is supplied by the theory of elementary divisors (§ 12), where there is unique decomposition into irreducible ideals, or classes. These irreducible classes characterize completely the irreducible constituents of the elementary divisors, and can perhaps be regarded as their equivalent for domains in which the usual theory of elementary divisors fails.

[]{#b18} On the existing literature the following is to be noted: The decomposition into *largest primary ideals* was given for the polynomial domain with arbitrary complex or with integral coefficients by Lasker, and was carried further in single points by Macaulay[^3]. Both rely on elimination theory, and so use the fact that a polynomial can be represented uniquely as a product of irreducible polynomials. In fact the decomposition theorems for ideals are independent of this assumption, as the ideal theory in algebraic number fields lets one suspect and as the present paper shows. The primary ideal too is defined by Lasker and Macaulay on the basis of concepts from elimination theory.

[]{#b19} The decomposition into *irreducible* ideals and the one into *relatively-prime-irreducible* ideals []{.pb n=28}seem not to have been noticed in the literature even for the polynomial domain; only in Macaulay is there a remark on the uniqueness of the isolated primary ideals.

[]{#b20} The decomposition into *coprime-irreducible* ideals was given for the polynomial domain by Schmeidler[^4], with the use of elimination theory for the proof of finiteness. But there the uniqueness theorem is stated only for classes of ideals, not for the ideals themselves. This last uniqueness theorem is found in a joint paper[^5], which deals with ideals in noncommutative polynomial domains. There only the finite ideal basis is used, and so theorems and methods remain valid for general rings; by the present paper they can be sharpened with respect to the equality of the number (§ 11). The present investigations are a strong generalization and further development of the concepts on which these two papers are based. The essential point of the two papers is the passage from the representation as a least common multiple to an additive decomposition of the system of the residue classes. Here, for the sake of a simpler presentation, we stay with the least common multiple; to the additive decomposition there then corresponds the transformation of the concept of reducibility into a property of the complement (§ 3). But by considerations that correspond essentially to those of the joint paper, all the theorems given here can also be understood as additive decomposition theorems for the system of the residue classes and certain subsystems. This system of the residue classes forms a ring of the same generality as the one we started from; for every ring can be regarded as the system of the residue classes of that ideal which corresponds to the totality of the identical relations between the ring elements; or else to a subsystem of these relations, if one assumes that the remaining relations are satisfied in the domain as well.

[]{#b21} This remark also gives the place of the papers of Fraenkel[^6]. Fraenkel considers additive decompositions of rings that are subjected to such restrictive conditions (existence of regular elements, division by these, decomposability condition) that for the corresponding []{.pb n=29}ideal the four decompositions coincide. Because of this coincidence his finiteness condition, that the ideal shall have only finitely many proper divisors — from which, by the way, he refrains in part —, is also no stronger restriction than ours. Fraenkel's starting point is determined by the different, essentially algebraic aims of his papers; by algebraic extension he then arrives at more general rings with less restrictive conditions.

[^1]: If this power is always the first, then, as is well known, we have prime numbers.

[^2]: Presumably, beyond this, the exponents agree too, and still more generally corresponding components are isomorphic.

[^3]: E. Lasker, Zur Theorie der Moduln und Ideale. Math. Ann. 60 (1905), p. 20, Theorems VII and XIII. — F. S. Macaulay, On the Resolution of a given Modular System into Primary Systems including some Properties of Hilbert Numbers. Math. Ann. 74 (1913), p. 66.

[^4]: W. Schmeidler, Über Moduln und Gruppen hyperkomplexer Größen. Math. Zeitschr. 3 (1919), p. 29.

[^5]: E. Noether-W. Schmeidler, Moduln in nichtkommutativen Bereichen, insbesondere aus Differential- und Differenzenausdrücken. Math. Zeitschr. 8 (1920), p. 1.

[^6]: A. Fraenkel, Über die Teiler der Null und die Zerlegung von Ringen. J. f. M. 145 (1914), p. 139. Über gewisse Teilbereiche und Erweiterungen von Ringen. Habilitationsschrift, Leipzig, Teubner, 1916. Über einfache Erweiterungen zerlegbarer Ringe. J. f. M. 151 (1920), p. 121.
