---
work: noether-idealtheorie
section: 10
title: "§ 9. Extension of the investigation to modules. Equality of the number of components in decompositions into irreducible modules"
lang: en
translator: Claude Opus 5.6
source_hash: 6f7638008bfdd1af
---

[]{#b1} []{.pb n=54}We now show that the content of the first three sections, which refers to *irreducible* ideals and not to primary and prime ideals, remains valid under weaker assumptions. For these sections do not use the commutative law of multiplication, and they refer only to the property of the ideals of being modules; so they remain valid for modules with respect to noncommutative domains, which are now to be defined. The definition of the modules is to be based on a *double domain $(\Sigma,T)$* with the following properties:

[]{#b2} *$\Sigma$ is an abstractly defined noncommutative ring*, i.e. $\Sigma$ is a system of elements $a,b,c,\ldots$ for which two kinds of operation are defined, the ring addition $(\#)$ and the ring multiplication $(\times)$, which satisfy the laws set up in § 1, with the exception of the commutative law 4. of ring multiplication.

[]{#b3} $T$ is a system of elements $\alpha,\beta,\gamma,\ldots$ for which, in connection with $\Sigma$, two operations are likewise defined: *addition*, which from any two elements $\alpha,\beta$ uniquely produces a third $\alpha+\beta$; and the *multiplication of an element $\alpha$ of $T$ by an element $c$ of $\Sigma$*, which uniquely produces an element $c\cdot\alpha$ of $T$[^35].

[]{#b4} For these operations the following laws hold:

[]{#b5} 1. The associative law of addition: $(\alpha+\beta)+\gamma=\alpha+(\beta+\gamma)$.

[]{#b6} 2. The commutative law of addition: $\alpha+\beta=\beta+\alpha$.

[]{#b7} 3. The law of unrestricted and unique subtraction: there is in $T$ one and only one element $\xi$ that satisfies the equation $\alpha+\xi=\beta$ (one writes $\xi=\beta-\alpha$).

[]{#b8} 4. The associative law of multiplication: $a\cdot(b\cdot\gamma)=(a\times b)\cdot\gamma$.

[]{#b9} 5. The distributive law: $(a\# b)\cdot\gamma=a\cdot\gamma+b\cdot\gamma;\qquad c\cdot(\alpha+\beta)=c\cdot\alpha+c\cdot\beta.$

[]{#b10} From these conditions there follows, as is well known, the existence of the zero element, and the validity of the distributive law also for the combination of subtraction and multiplication:

$$
(a\mathbin{\dot{-}}b)\cdot\gamma=a\cdot\gamma-b\cdot\gamma;\qquad c\cdot(\alpha-\beta)=c\cdot\alpha-c\cdot\beta;
$$ {#f2}

[]{#b11 .cont} where $(\dot{-})$ denotes subtraction in $\Sigma$. If $\Sigma$ contains a unit element $\varepsilon$, then $\varepsilon\cdot\alpha=\alpha$ shall hold for every element $\alpha$ of $T$.

[]{#b12} []{.pb n=55}By a *module $M$* in $(\Sigma,T)$ we understand a system of elements of $T$ that satisfies the two conditions:

[]{#b13} 1. *Along with $\alpha$, $M$ also contains $c\cdot\alpha$, where $c$ is an arbitrary element of $\Sigma$.*

[]{#b14} 2. *Along with $\alpha$ and $\beta$, $M$ also contains the difference $\alpha-\beta$;* hence along with $\alpha$ also $n\alpha$ for every integer $n$[^36].

[]{#b15} By this definition *$T$ itself forms a module in $(\Sigma,T)$*. If in particular the domain $T$ and the operations laid down there coincide with the domain $\Sigma$ and the operations that hold there, then the module $M$ passes into a (right-sided) ideal $\mathfrak{M}$ in $\Sigma$. If moreover $\Sigma$ is assumed to be commutative, then there arises the ordinary concept of ideal, which thus results as a special case of the concept of module[^37].

[]{#b16} For modules all definitions of § 1 are preserved: thus $\alpha\equiv 0\,(M)$ or $N\equiv 0\,(M)$ means that $\alpha$, or every element of $N$, is an element of $M$; in other words, $\alpha$ or $N$ is divisible by $M$. $M$ becomes a proper divisor of $N$ if $M$ contains elements different from those of $N$; from $N\equiv 0\,(M)$, $M\equiv 0\,(N)$ it follows that $M=N$. The definition of the greatest common divisor and of the least common multiple is also preserved word for word. If in particular the module $M$ contains a finite number of elements $\alpha_1\ldots\alpha_\varrho$ such that $M=(\alpha_1\ldots\alpha_\varrho)$, i.e. $\alpha=c_1\alpha_1+\ldots+c_\varrho\alpha_\varrho+n_1\alpha_1+\ldots+n_\varrho\alpha_\varrho$ for every $\alpha\equiv 0\,(M)$, where the $c_i$ are quantities of $\Sigma$ and the $n_i$ are integers, then $M$ is called a *finite module*, and $\alpha_1\ldots\alpha_\varrho$ a *module basis*.

[]{#b18} In what follows, analogously to § 1, we now base ourselves only on *such domains $(\Sigma,T)$ as satisfy the finiteness condition: every module in $(\Sigma,T)$ is a finite one, and so has a module basis.*

[]{#b19} Then for this domain $(\Sigma,T)$ Theorem I of the finite chain holds for modules too, as the proof there shows, and with this all assumptions for §§ 2 and 3 are satisfied. Definition I and Lemma I on shortest and reduced representation can be carried over directly; likewise []{.pb n=56}Theorem II on the representability of every module as the least common multiple of finitely many irreducible modules, where Lemma II shows that every such shortest representation is at the same time reduced. Further, Theorem III is preserved, which expresses the reducibility of a module by properties of its complement; and from this follow Lemma III and finally Theorem IV, which states the *equality of the number of components in two different shortest representations of a module as the least common multiple of irreducible modules*. Theorem IV also gives Lemma IV as the converse of Lemma I on reduced representation.

[]{#b20} *Supplement.* The same consideration shows that all these theorems and definitions are preserved if, for two-sided domains $T$, i.e. those that are both right-sided and left-sided, one understands by a module throughout a *two-sided module*, i.e. one that along with $\alpha$ also contains $c\cdot\alpha$ and $\alpha\cdot c$, and along with $\alpha$ and $\beta$ also $\alpha-\beta$.

[]{#b21} While all these theorems rest only on the concept of *divisibility* and of the *least common multiple*, the further uniqueness theorems are based essentially on the *concept of product* and therefore do not admit a direct transfer. Thus the definition of the primary and of the prime ideal cannot be carried over to modules, since the product of two quantities of $T$ is not defined. The transfer to noncommutative rings, which is formally possible, loses its sense, however, since here the existence of the associated prime ideal cannot be proved[^38] and the proof that an irreducible ideal is primary also fails. But these two facts form the basis of the following uniqueness theorems. — On the other hand, if the noncommutative ring has a unit element, then the coprime and the coprime-irreducible ideals can be defined, and the considerations used for the proof of Theorem II show that every ideal can be represented as the least common multiple of *finitely many* pairwise coprime and coprime-irreducible ideals[^39].

[]{#b22} Finally, let a sufficient criterion be mentioned for the finiteness condition to be satisfied in $(\Sigma,T)$: *If $\Sigma$ contains a unit element []{.pb n=57}and satisfies the finiteness condition, and if $T$ itself is a finite module in $(\Sigma,T)$, then every module in $(\Sigma,T)$ is a finite one.*

[]{#b23} For from the existence of the unit element in $\Sigma$ it follows that for

$$
\mathfrak{M}=(f_1
\ldots f_\varrho);\qquad
f=\bar b_1f_1+\ldots+\bar b_\varrho f_\varrho+n_1f_1+\ldots+n_\varrho f_\varrho,
$$ {#f4}

[]{#b24 .cont} where $\bar b_i$ are elements of $\Sigma$ and $n_i$ are integers, there is also a representation: $f=b_1f_1+\ldots+b_\varrho f_\varrho,$ where $b_i$ are elements of $\Sigma$. For because $f_i=\varepsilon f_i$ we have $n_if_i=n_i\varepsilon f_i$, and since $n_i\varepsilon=(\varepsilon+\ldots+\varepsilon)$ belongs to $\Sigma$, $b_i=\bar b_i+n_i\varepsilon$ is an element of $\Sigma$. The assumption on $T$ now says that every element $\alpha$ of $T$ admits a representation:

$$
\alpha=\bar a_1\tau_1+\ldots+\bar a_k\tau_k+n_1\tau_1+\ldots+n_k\tau_k,
$$ {#f6}

[]{#b26 .cont} and consequently:

$$
\alpha=a_1\tau_1+\ldots+a_k\tau_k,
$$ {#f7}

[]{#b27 .cont} where the second representation results from the first as above, because $\varepsilon\tau_i=\tau_i$.

[]{#b28} If now the $\alpha$ run through the elements of a module $M$ of $(\Sigma,T)$, then the coefficients $a_k$ of $\tau_k$ run through an ideal $\mathfrak{M}_k$ of $\Sigma$; so by the above we also have for every $a_k\equiv 0\,(\mathfrak{M}_k)$: $a_k=b_1a_k^{(1)}+\ldots+b_\varrho a_k^{(\varrho)}.$ If $\alpha^{(i)}$ denotes an element of $M$ for which the coefficient of $\tau_k$ is equal to $a_k^{(i)}$, then $\alpha-b_1\alpha^{(1)}\ldots-b_\varrho\alpha^{(\varrho)}$ is an element belonging to $M$ that depends only on $\tau_1, \ldots,\tau_{k-1}$. To the totality of these elements, which no longer contain $\tau_k$ and which form a module $M'$, the procedure can be applied again, so that by finitely many repetitions the *assertion is proved*.

[^35]: So here we deal with a “right-sided” multiplication, a “right-sided” domain $T$ and consequently with “right-sided” modules and ideals. If one based $T$ on a left-sided multiplication $\alpha\cdot c$, then one would get a corresponding theory of the left-sided modules and ideals; along with $\alpha$, $M$ also contains $\alpha\cdot c$. The associative law would here be of the form $(\gamma\cdot b)\cdot a=\gamma\cdot(b\times a)$.

[^36]: The integers are again to be regarded as abbreviating signs, not as elements of the ring.

[^37]: The simplest example of a module is the module of linear forms with integer coefficients; here $\Sigma$ consists of all rational integers, $T$ of all linear forms with integer coefficients. A somewhat more general module arises if in $\Sigma$ and $T$ one takes algebraic integers instead of the rational integers, or, say, all even numbers. If instead of the linear forms one considers in each case the system of all coefficients as *one* element, then the operations in $\Sigma$ and $T$ are in fact different. Ideals in noncommutative rings of polynomials are the subject of the joint paper Noether-Schmeidler. Ideals in further special noncommutative domains are treated in the lectures on the number theory of quaternions by Hurwitz (Berlin, Springer 1919) and in the papers by Du Pasquier cited there.

[^38]: For here it does not follow from $p_1^{\lambda_1}\equiv 0\,(\mathfrak{Q})$; $p_2^{\lambda_2}\equiv 0\,(\mathfrak{Q})$ that $(p_1-p_2)^{\lambda_1+\lambda_2}\equiv 0\,(\mathfrak{Q})$, and likewise it does not follow from $(a\cdot b)^\lambda\equiv 0\,(\mathfrak{Q})$ that $a^\lambda\cdot b^\lambda\equiv 0\,(\mathfrak{Q})$. So by this means $\mathfrak{P}$ cannot be shown to be an ideal, nor does it have the property of the prime ideals. — For two-sided ideals $\mathfrak{P}$ can indeed be shown to be an ideal, but not to be a prime ideal.

[^39]: For special, “completely reducible” ideals uniqueness theorems can be set up here too; compare the joint paper Noether-Schmeidler.
