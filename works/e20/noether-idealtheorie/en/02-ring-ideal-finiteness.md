---
work: noether-idealtheorie
section: 2
title: "§ 1. Ring, ideal, finiteness condition"
lang: en
translator: Claude Opus 5.6
source_hash: 7c41660dc036f808
---

[]{#b1} *1.* Let the domain $\Sigma$ from which we start be a (commutative) *ring* in the abstract definition[^7]; that is, let $\Sigma$ consist of a system of elements $a,b,c,\ldots,f,g,h,\ldots$ in which a relation that satisfies the usual conditions is defined as *equality*; and in which, by two operations (ways of combining), *addition* and *multiplication*, one obtains from any two ring elements $a$ and $b$ always uniquely a third one, as the sum $a+b$ and as the product $a\cdot b$ respectively. The ring and the operations, which are otherwise quite arbitrary, must satisfy the following laws:

[]{#b2} 1. *The associative law of addition: $(a+b)+c=a+(b+c)$.*

[]{#b3} 2. *The commutative law of addition: $a+b=b+a$.*

[]{#b4} 3. *The associative law of multiplication: $(a\cdot b)\cdot c=a\cdot(b\cdot c)$.*

[]{#b5} 4. *The commutative law of multiplication: $a\cdot b=b\cdot a$.*

[]{#b6} 5. *The distributive law: $a\cdot(b+c)=a\cdot b+a\cdot c$.*

[]{#b7} 6. *The law of unrestricted and unique subtraction.* There is in $\Sigma$ a single element $x$ that satisfies the equation $a+x=b$. (One writes $x=b-a$.)

[]{#b8} From these properties follows the existence of the zero; but a ring need not possess a unit element; and the product of two elements can vanish without one factor vanishing. Rings for which the vanishing of a product always implies the vanishing of a factor, and which in addition possess a unit element, are called *proper integral domains*. For the finite sum $a+a\ldots+a$ we introduce the usual abbreviation $na$, where the integers $n$ are to be regarded merely as abbreviating signs and not as ring elements, and are defined recursively by $a=1\cdot a$, $na+a=(n+1)a$.

[]{#b9} []{.pb n=30}*2.* By an *ideal* $\mathfrak{M}$[^8] in $\Sigma$ we understand a system of elements of $\Sigma$ that satisfies the two conditions:

[]{#b10} 1. *With $f$, $\mathfrak{M}$ also contains $a\cdot f$, where $a$ is an arbitrary element of $\Sigma$.*

[]{#b11} 2. *With $f$ and $g$, $\mathfrak{M}$ also contains the difference $f-g$*; hence with $f$ also $nf$ for every integer $n$.

[]{#b12} If $f$ is an element of $\mathfrak{M}$, we express this as usual by $f\equiv0(\mathfrak{M})$; and we say that *$f$ is divisible by $\mathfrak{M}$*. If every element of $\mathfrak{N}$ is at the same time an element of $\mathfrak{M}$, and so divisible by $\mathfrak{M}$, we say: *$\mathfrak{N}$ is divisible by $\mathfrak{M}$*; in signs: $\mathfrak{N}\equiv0(\mathfrak{M})$. $\mathfrak{M}$ is called a *proper divisor* of $\mathfrak{N}$ if it contains elements different from those of $\mathfrak{N}$, and so is not conversely divisible by $\mathfrak{N}$. From $\mathfrak{N}\equiv0(\mathfrak{M})$; $\mathfrak{M}\equiv0(\mathfrak{N})$ follows $\mathfrak{N}=\mathfrak{M}$.

[]{#b13} The other known concepts are also preserved word for word. By the *greatest common divisor* of two ideals $\mathfrak{A}$ and $\mathfrak{B}$ — $\mathfrak{D}=(\mathfrak{A},\mathfrak{B})$ — we understand the totality of the elements that can be represented in the form $a+b$, where $a$ runs through all elements of $\mathfrak{A}$ and $b$ through all of $\mathfrak{B}$; $\mathfrak{D}$ is again an ideal. In the same way the greatest common divisor of infinitely many ideals — $\mathfrak{D}=(\mathfrak{A}_1,\mathfrak{A}_2,\ldots,\mathfrak{A}_\nu,\ldots)$ — is defined as the totality of the elements $d$ that can be represented as the sum of elements of, in each case, finitely many ideals: $d=a_{i_1}+a_{i_2}+\ldots+a_{i_n}$; here too $\mathfrak{D}$ is again an ideal.

[]{#b14} If in particular the ideal $\mathfrak{M}$ contains a finite number of elements $f_1,f_2,\ldots,f_\varrho$ such that

$$
\mathfrak{M}=(f_1\ldots f_\varrho);\qquad \text{i.e.}\qquad
f=a_1f_1+\ldots+a_\varrho f_\varrho+n_1f_1+\ldots+n_\varrho f_\varrho
$$ {#f1}

[]{#b15 .cont} holds for every $f\equiv0(\mathfrak{M})$, where the $a_i$ are quantities of the *ring* and the $n_i$ are integers, then $\mathfrak{M}$ is called a *finite ideal*, and $f_1,\ldots,f_\varrho$ an *ideal basis*.

[]{#b16} In what follows we now consider only *those rings $\Sigma$ that satisfy the finiteness condition: Every ideal in $\Sigma$ is a finite one, and so has an ideal basis.*

[]{#b17} *3.* The theorem on which all further considerations rest follows directly from the finiteness condition:

[]{#b18} *Theorem I* (*theorem of the finite chain*)[^9]: *If $\mathfrak{M},\mathfrak{M}_1,\mathfrak{M}_2,\ldots,\mathfrak{M}_\nu,\ldots$ []{.pb n=31}is a countably infinite system of ideals in $\Sigma$, each of which is divisible by the following one, then from some finite index $n$ on all ideals are identical, $\mathfrak{M}_n=\mathfrak{M}_{n+1}=\ldots$.* In other words: *If $\mathfrak{M},\mathfrak{M}_1,\mathfrak{M}_2,\ldots,\mathfrak{M}_\nu,\ldots$ forms a simply ordered chain of ideals such that each ideal is a proper divisor of the one immediately before it, then the chain breaks off after finitely many steps.*

[]{#b19} For let $\mathfrak{D}=(\mathfrak{M}_1,\mathfrak{M}_2,\ldots,\mathfrak{M}_\nu,\ldots)$ be the greatest common divisor of the system, and $f_1\ldots f_k$ a basis of $\mathfrak{D}$, which always exists because of the finiteness condition. Then it follows from the assumption on divisibility that every element of $\mathfrak{D}$ is at the same time an element of an ideal of the chain; for from

$$
f=g+h,\qquad g\equiv0(\mathfrak{M}_r),\qquad h\equiv0(\mathfrak{M}_s),\qquad (r\leqq s)
$$ {#f2}

[]{#b20 .cont} it follows that $g\equiv0(\mathfrak{M}_s)$ and hence $f\equiv0(\mathfrak{M}_s)$. The corresponding statement holds if $f$ is a sum of several constituents. So there is also a finite index $n$ such that

$$
f_1\equiv0(\mathfrak{M}_n);\quad\ldots;\quad f_k\equiv0(\mathfrak{M}_n);\quad
\mathfrak{D}=(f_1\ldots f_k)\equiv0(\mathfrak{M}_n).
$$ {#f3}

[]{#b21 .cont} Since conversely $\mathfrak{M}_n\equiv0(\mathfrak{D})$, we get $\mathfrak{M}_n=\mathfrak{D}$; and since further

$$
\mathfrak{M}_{n+i}\equiv0(\mathfrak{D});\qquad
\mathfrak{D}=\mathfrak{M}_n\equiv0(\mathfrak{M}_{n+i}),
$$ {#f4}

[]{#b22 .cont} we also get $\mathfrak{M}_{n+i}=\mathfrak{D}=\mathfrak{M}_n$ for every $i$, which proves the theorem.

[]{#b23} Let it be noted that from this theorem, conversely, the existence of the ideal basis follows again, so that the *finiteness condition could also have been stated in this form, which is free of a basis*.

[^7]: The definition is taken from Fraenkel's Habilitationsschrift, with omission of his restrictive conditions 6, I and II; in their place the commutative law of addition had to be included. We thus have the laws that define a field, with omission of the invertibility of multiplication.

[^8]: Ideals are denoted by capital German letters. $\mathfrak{M}$ is meant to recall the example of the ideal of polynomials usually called a “module” or a module of forms. By the way, §§ 1–3 use only the module property and not the ideal property; on this compare § 9.

[^9]: First stated for number modules by Dedekind: Zahlentheorie, Suppl. XI, § 172, Theorem VIII (4th edition); our proof and the name “chain” are taken over from there. For ideals of polynomials in Lasker, loc. cit. p. 56 (lemma). But in both cases the theorem finds only isolated application. Our applications rest throughout on the *postulate of choice*.
