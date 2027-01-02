---
work: noether-idealtheorie
section: 13
title: "§ 12. Example from the theory of elementary divisors"
lang: en
translator: Claude Opus 5.6
source_hash: 89099e66e92ca54a
---

[]{#b1} We deal here with a view of the theory of elementary divisors that is suggested by the general developments; the theory itself is assumed as *known*.

[]{#b2} Let $\Sigma$ be the domain of all matrices of $n^2$ elements with integer entries, for which addition and multiplication are defined in the sense usual for matrices. So $\Sigma$ is a *noncommutative ring*; the ideals are thus in general one-sided, and the two-sided ones are contained in them only as a special case[^48].

[]{#b3} We first show that *every ideal* is a *principal ideal*. For this purpose we assign (for right-sided ideals) []{.pb n=64}to every matrix $A=(a_{ik})$ a module

$$
\mathsf{A}=(a_{11}\xi_1+\ldots+a_{1n}\xi_n,\ldots,
a_{n1}\xi_1+\ldots+a_{nn}\xi_n)
$$ {#f1}

[]{#b4 .cont} of linear forms with integer coefficients. Conversely, to this module there corresponds every matrix that gives a basis of $\mathsf{A}$, hence along with $A$ also $UA$, where $U$ is unimodular. More generally, to the product $PA$ there corresponds a module $\mathsf{B}$ that is a multiple of $\mathsf{A}$. A single linear form of $\mathsf{A}$ is given by those $P$ that contain only one row different from zero.

[]{#b5} Now let $A_1,A_2,\ldots,A_\nu,\ldots$ be all elements of an ideal $\mathfrak{M}$; $\mathsf{A}_1,\mathsf{A}_2,\ldots,\mathsf{A}_\nu,\ldots$ the modules assigned to them, $\mathsf{A}$ their greatest common divisor and $UA$ the most general matrix assigned to this module $\mathsf{A}$. Then by the definition of the greatest common divisor there corresponds to every single linear form of $\mathsf{A}$ a matrix $P_1A_{i_1}+\ldots+P_\sigma A_{i_\sigma}$, where by the above the $P$ have only one row different from zero. From this it follows that the matrix $A$ corresponding to a basis of $\mathsf{A}$ also admits such a representation, now with general $P$, and consequently is an element of $\mathfrak{M}$. Since further every module $\mathsf{A}_i$ is divisible by $\mathsf{A}$, every matrix $A_i$ is divisible by $A$; *$A$ and in general $UA$ forms a basis of $\mathfrak{M}$.* For left-sided ideals, the columns of every matrix are correspondingly to be regarded as the basis of a module; every ideal is a principal ideal, for which along with $A$ also $AV$ is a basis, where by $V$ an arbitrary unimodular matrix is understood.

[]{#b6} For the connection with the theory of elementary divisors we now base ourselves in what follows on *two-sided ideals*, in which therefore, in particular, along with $A$ also $PAQ$ belongs to the ideal. Then by the above the most general basis of such an ideal is given by $UAV$, where $U$ and $V$ are unimodular. So the basis elements exhaust a *class of equivalent matrices*[^49], and there is a one-to-one relation between ideal and class, consequently also between ideal and system of elementary divisors $(a_1\mid a_2\mid\ldots\mid a_n)$ of the class, where the $a_i$ are, as is well known, non-negative integers of which each divides the following one. The matrix of the class that occurs in the normal form determined by the elementary divisors can thus be regarded as a special basis of the ideal; from the divisibility of the ideals, or classes, there follows that of the elementary divisors, and conversely.

[]{#b7} Now Du Pasquier, however, has shown, loc. cit. § 11, that for every two-sided ideal the rank is $n$ and all elementary divisors agree. In order to be able to consider the case of general elementary divisors, we must therefore start not from the ideals, but directly from the two-sided classes (which shall likewise be denoted by capital German letters). []{.pb n=65}Here a class $\mathfrak{A}=UAV$ is thus divisible by another one $\mathfrak{B}$ if $A=PBQ$.

[]{#b8} In general we have: *The least common multiple (the greatest common divisor) of two classes is obtained by forming the least common multiple (the greatest common divisor) of the corresponding systems of elementary divisors*[^50]. For let $(a_1\mid a_2\mid\ldots a_n)$; $(b_1\mid b_2\mid\ldots b_n)$; $(c_1\mid c_2\mid\ldots c_n)$, where $c_i=[a_i,b_i]$, be the systems of elementary divisors of $\mathfrak{A}$, $\mathfrak{B}$, $\mathfrak{C}^*$ respectively, and let $\mathfrak{C}=[\mathfrak{A},\mathfrak{B}]$. Then $\mathfrak{C}^*$ is divisible by $\mathfrak{A}$ and $\mathfrak{B}$, hence by $\mathfrak{C}$; conversely the elementary divisors of $\mathfrak{C}$ are divisible by those of $\mathfrak{C}^*$, so $\mathfrak{C}$ is divisible by $\mathfrak{C}^*$ and thus $\mathfrak{C}=\mathfrak{C}^*$. The proof for the greatest common divisor results correspondingly.

[]{#b9} To the unique representation of the elementary divisors $a_i$ as the least common multiple of powers of primes there thus corresponds a representation of $\mathfrak{A}$ as the least common multiple of classes $\mathfrak{Q}$ whose elementary divisors are given by the powers of *one* prime number, in signs

$$
\mathfrak{Q}\sim(p^{r_1}\mid p^{r_2}\mid\ldots p^{r_\varrho}\mid0\mid\ldots\mid0);
\qquad r_1\leqq r_2\leqq\ldots\leqq r_\varrho.
$$ {#f2}

[]{#b10 .cont} If in particular the rank $\varrho$ is equal to $n$, then one has here a decomposition into coprime and coprime-irreducible classes, which is unique in spite of the noncommutative domain.

[]{#b11} The classes $\mathfrak{Q}$ can be decomposed further into classes that correspond to the system of elementary divisors:

$$
\begin{gathered}
\mathfrak{B}_1\sim(p^{r_1}\mid\ldots p^{r_1});\quad
\mathfrak{B}_2\sim(1\mid p^{r_2}\mid\ldots p^{r_2});\quad \ldots;\\
\mathfrak{B}_\varrho\sim(1\mid\ldots 1\mid p^{r_\varrho}\mid\ldots p^{r_\varrho});\quad
\mathfrak{B}_{\varrho+1}\sim(1\mid\ldots 1\mid0\mid\ldots 0),
\end{gathered}
$$ {#f3}

[]{#b12 .cont} where in $\mathfrak{B}_\nu$ the number $1$ occurs $(\nu-1)$ times in each case. If here, say, $r_1=r_2=\ldots=r_\mu=0$, then $\mathfrak{B}_1\ldots \mathfrak{B}_\mu$ are equal to the unit class and are consequently to be omitted in the decomposition; the same holds for $\mathfrak{B}_{\varrho+1}$ if $\varrho=n$. If further, say, $r_\nu=r_{\nu+1}=\ldots=r_{\nu+\lambda}$, then $\mathfrak{B}_{\nu+1},\ldots \mathfrak{B}_{\nu+\lambda}$ are proper divisors of $\mathfrak{B}_\nu$, and so are likewise to be removed. If $\mathfrak{B}_{i_1}\ldots \mathfrak{B}_{i_k}$ denote the remaining ones, which now give a shortest representation, then $\mathfrak{Q}=[\mathfrak{B}_{i_1}\ldots \mathfrak{B}_{i_k}]$ is *the unique decomposition of $\mathfrak{Q}$ into irreducible classes.* For let $\mathfrak{B}_\nu\sim(1\mid\ldots 1\mid p^{r_\nu}\mid\ldots p^{r_\nu})$ be representable as the least common multiple of $\mathfrak{C}\sim(1\mid\ldots 1\mid p^{s_1}\mid\ldots p^{s_\lambda})$ and $\mathfrak{D}\sim(1\mid\ldots 1\mid p^{t_1}\mid\ldots p^{t_\mu})$: then in the system of elementary divisors of $\mathfrak{C}$ []{.pb n=66}and $\mathfrak{D}$ the number $1$ must stand in the first $(\nu-1)$ places; in the $\nu$-th place the exponent $s_1$ or $t_1$, say $s_1$, must be equal to $r_\nu$. But since $r_\nu=s_1\leqq s_2\leqq s_\lambda\leqq r_\nu$, we get $\mathfrak{C}=\mathfrak{B}_\nu$; so $\mathfrak{B}_\nu$ is *irreducible*[^51]. The same holds for $\mathfrak{B}_{\varrho+1}$, where $p$ is to be replaced by $0$. But each of these irreducible classes gives, as the formation of the least common multiple shows, a certain exponent, and the place where this exponent occurs for the first time in the system of elementary divisors of $\mathfrak{Q}$, or of $\mathfrak{A}$, while $\mathfrak{B}_{\varrho+1}$ gives the rank. Since these numbers are uniquely fixed by the system of elementary divisors of $\mathfrak{Q}$, or of $\mathfrak{A}$, and since the relation between elementary divisors and class is one-to-one, the decomposition of $\mathfrak{Q}$, and likewise that of an arbitrary class, into irreducible classes is thus *unique*. To sum up, one can say: *Every two-sided class $\mathfrak{A}$ of matrices with integer entries and of bounded number of elements can be represented uniquely as the least common multiple of finitely many irreducible two-sided classes. Here every irreducible class represents a fixed prime divisor of the system of elementary divisors of $\mathfrak{A}$, an exponent belonging to it, and the place where this exponent occurs for the first time. The irreducible class that corresponds to the divisor $0$ gives the rank of $\mathfrak{A}$.*

[]{#b14} *Erlangen*, October 1920.

[]{#b15 .center} (Received on 16 October 1920.)

[^48]: The ideal theory of these domains is the subject of the papers by Du Pasquier: Zahlentheorie der Tettarionen, Dissertation Zürich, Vierteljahrsschr. d. Naturf. Ges. Zürich, 51 (1906). Zur Theorie der Tettarionenideale, ibid., 52 (1907). The content of the second paper is the proof that every ideal is a principal ideal.

[^49]: To the basis elements of the one-sided ideals there correspond right and left classes respectively.

[^50]: In the paper: Zur Theorie der Moduln, Math. Ann. 52 (1899), p. 1, E. Steinitz defines the least common multiple (the greatest common divisor) of classes by least common multiples and greatest common divisors of the elementary systems. Independently of this, the least common multiple of classes is found as “congruence composition” in H. Brandt, Komposition der binären quadratischen Formen relativ einer Grundform, J. f. M. 150 (1919), p. 1.

[^51]: On the other hand, the $\mathfrak{B}$ are still reducible into one-sided classes; here there is no longer a unique relation between elementary divisors and class, and hence also no unique decomposition into irreducible one-sided classes. This is shown for instance by the following example, given to me by H. Brandt, of the decomposition into right-sided classes (where the classes are represented by a basis matrix, or by the corresponding module): $\mathfrak{B}=[\mathfrak{C}_1,\mathfrak{C}_2]=[\mathfrak{D}_1,\mathfrak{D}_2]$; $\mathfrak{B}\sim\begin{pmatrix}p&0\\0&p\end{pmatrix}$; $\mathfrak{C}_1\sim\begin{pmatrix}1&0\\0&p\end{pmatrix}$; $\mathfrak{C}_2\sim\begin{pmatrix}p&0\\0&1\end{pmatrix}$; $\mathfrak{D}_1\sim\begin{pmatrix}1&0\\0&p\end{pmatrix}$; $\mathfrak{D}_2\sim\begin{pmatrix}p&0\\(p-1)&1\end{pmatrix}$. In fact the modules $(\xi,p\eta)$; $(p\xi,\eta)$; $(p\xi,(p-1)\xi+\eta)$ have in each case as proper divisor only the module $(\xi,\eta)$; so they are irreducible, and further they are different from one another.
