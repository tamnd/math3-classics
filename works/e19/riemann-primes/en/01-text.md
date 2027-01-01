---
work: riemann-primes
section: 1
title: On the number of primes below a given size
lang: en
translator: Claude Opus 5.6
source_hash: 2c65857669d4e9cd
---

[]{.pb n=671}

[]{#b1} After this, Mr. *Kummer* presented the following communication of Mr. *Riemann*, a corresponding member of the Academy, "*on the number of primes below a given size*", which Mr. Riemann had sent in with a letter of 19 October of this year to the secretary, Mr. *Encke*:

[]{#b2} I believe that I can best express my thanks for the distinction which the Academy has given me by electing me one of its corresponding members if I make use, as soon as possible, of the permission that comes with it, and communicate an investigation into the frequency of the primes; a subject which, through the interest that *Gauss* and *Dirichlet* gave to it over a long time, perhaps does not appear quite unworthy of such a communication.

[]{#b3} In this investigation I took as my starting point the remark made by *Euler* that the product

$$
\prod \frac{1}{1-\frac{1}{p^s}} = \sum \frac{1}{n^s},
$$ {#f1}

[]{#b4 .cont} []{.pb n=672} if for $p$ we put all primes, and for $n$ all whole numbers. The function of the complex variable $s$ which these two expressions represent, as long as they converge, I denote by $\zeta(s)$. Both converge only as long as the real part of $s$ is greater than 1; but it is easy to find an expression of the function that always remains valid. By applying the equation

$$
\int_0^\infty e^{-nx} x^{s-1}\,dx = \frac{\Pi(s-1)}{n^s}
$$ {#f2}

[]{#b5 .cont} one first obtains

$$
\Pi(s-1)\,\zeta(s) = \int_0^\infty \frac{x^{s-1}\,dx}{e^x-1}.
$$ {#f3}

[]{#b6} If one now considers the integral

$$
\int \frac{(-x)^{s-1}\,dx}{e^x-1},
$$ {#f4}

[]{#b7 .cont} taken from $+\infty$ to $+\infty$ in the positive sense around a domain of values which contains in its interior the value 0, but no other value at which the function under the integral sign is discontinuous, then it is easily found to be equal to

$$
(e^{-\pi s i}-e^{\pi s i}) \int_0^\infty \frac{x^{s-1}\,dx}{e^x-1},
$$ {#f5}

[]{#b8 .cont} provided that in the many-valued function $(-x)^{s-1} = e^{(s-1)\log(-x)}$ the logarithm of $-x$ has been determined so that it becomes real for a negative $x$. Hence one has

$$
2\sin \pi s\,\Pi(s-1)\,\zeta(s) = i\int_\infty^\infty \frac{(-x)^{s-1}\,dx}{e^x-1},
$$ {#f6}

[]{#b9 .cont} where the integral has the meaning just given.

[]{#b10} This equation now gives the value of the function $\zeta(s)$ for every complex $s$, and it shows that the function is single-valued and is finite for all finite values of $s$ except 1, and also that it vanishes if $s$ is equal to a negative even number.

[]{#b11} If the real part of $s$ is negative, the integral can be taken, instead of in the positive sense around the domain of values given above, also in the negative sense around the domain of values which contains all the other complex []{.pb n=673} quantities, because the integral over values of infinitely large modulus is then infinitely small. But inside this domain of values the function under the integral sign becomes discontinuous only if $x$ becomes equal to an integral multiple of $\pm 2\pi i$, and the integral is therefore equal to the sum of the integrals taken in the negative sense around these values. But the integral around the value $n2\pi i$ is $=(-n2\pi i)^{s-1}(-2\pi i)$; hence one obtains

$$
2\sin \pi s\,\Pi(s-1)\,\zeta(s) = (2\pi)^s \sum n^{s-1}\bigl((-i)^{s-1}+i^{s-1}\bigr),
$$ {#f7}

[]{#b12 .cont} and so a relation between $\zeta(s)$ and $\zeta(1-s)$, which, with the use of known properties of the function $\Pi$, can also be expressed in this way:

$$
\Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}}\,\zeta(s)
$$ {#f8}

[]{#b13 .cont} remains unchanged if $s$ is changed into $1-s$.

[]{#b14} This property of the function led me to introduce, instead of $\Pi(s-1)$, the integral $\Pi\bigl(\frac{s}{2}-1\bigr)$ into the general term of the series $\sum\frac{1}{n^s}$, by which one obtains a very convenient expression of the function $\zeta(s)$. In fact one has

$$
\frac{1}{n^s}\,\Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}} = \int_0^\infty e^{-nn\pi x}\,x^{\frac{s}{2}-1}\,dx,
$$ {#f9}

[]{#b15 .cont} and so, if one puts

$$
\sum_1^\infty e^{-nn\pi x} = \psi(x)
$$ {#f10}

[]{#b16 .cont} one has

$$
\Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}}\,\zeta(s) = \int_0^\infty \psi(x)\,x^{\frac{s}{2}-1}\,dx,
$$ {#f11}

[]{#b17 .cont} or, since $2\psi(x)+1 = x^{-\frac{1}{2}}\bigl(2\psi\bigl(\frac{1}{x}\bigr)+1\bigr)$, (Jacobi, Fund. p. 184)

$$
\begin{aligned} \Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}}\,\zeta(s) &= \int_1^\infty (x)\psi\,x^{\frac{s}{2}-1}\,dx + \int_0^1 \psi\Bigl(\frac{1}{x}\Bigr)\,x^{\frac{s}{2}-\frac{3}{2}}\,dx \\
&\quad + \frac{1}{2}\int_0^1 \Bigl(x^{\frac{s}{2}-\frac{3}{2}}-x^{\frac{s}{2}-1}\Bigr)\,dx \\
&= \frac{1}{s(s-1)} + \int_1^\infty \psi(x)\,\Bigl(x^{\frac{s}{2}-1}+x^{-\frac{1}{2}-\frac{s}{2}}\Bigr)\,dx. \end{aligned}
$$ {#f12}

[]{#b18} []{.pb n=674} I now put $s=\frac{1}{2}+ti$ and

$$
\Pi\Bigl(\frac{s}{2}\Bigr)\,(s-1)\,\pi^{-\frac{s}{2}}\,\zeta(s) = \xi(t),
$$ {#f13}

[]{#b19 .cont} so that

$$
\xi(t) = \frac{1}{2} - \Bigl(tt+\frac{1}{4}\Bigr) \int_1^\infty \psi(x)\,x^{-\frac{3}{4}} \cos\Bigl(\frac{1}{2}t\log x\Bigr)\,dx
$$ {#f14}

[]{#b20 .cont} or also

$$
\xi(t) = 4\int_1^\infty \frac{d\bigl(x^{\frac{3}{2}}\,\psi'(x)\bigr)}{dx}\,x^{-\frac{1}{4}} \cos\Bigl(\frac{1}{2}t\log x\Bigr)\,dx.
$$ {#f15}

[]{#b21} This function is finite for all finite values of $t$, and it can be expanded in powers of $tt$ into a very rapidly converging series. Since, for a value of $s$ whose real part is greater than 1, $\log\zeta(s) = -\sum\log(1-p^{-s})$ remains finite, and the same is true of the logarithms of the other factors of $\xi(t)$, the function $\xi(t)$ can vanish only if the imaginary part of $t$ lies between $\frac{1}{2}i$ and $-\frac{1}{2}i$. The number of the roots of $\xi(t)=0$ whose real part lies between 0 and $T$ is about

$$
= \frac{T}{2\pi}\log\frac{T}{2\pi} - \frac{T}{2\pi};
$$ {#f16}

[]{#b22 .cont} for the integral $\int d\log\xi(t)$, taken in the positive sense around the totality of the values of $t$ whose imaginary part lies between $\frac{1}{2}i$ and $-\frac{1}{2}i$ and whose real part lies between 0 and $T$, is equal (up to a fraction of the order of the quantity $\frac{1}{T}$) to $\bigl(T\log\frac{T}{2\pi}-T\bigr)i$; but this integral is equal to the number of the roots of $\xi(t)=0$ that lie in this domain, multiplied by $2\pi i$. Now one in fact finds about this many real roots within these limits, and it is very probable that all roots are real. Of this, to be sure, a rigorous proof would be desirable; but after some hasty futile attempts I have for the present put aside the search for one, because it seemed unnecessary for the immediate purpose of my investigation.

[]{#b23} []{.pb n=675} If one denotes by $\alpha$ each root of the equation $\xi(\alpha)=0$, then one can express $\log\xi(t)$ by

$$
\sum \log\Bigl(1-\frac{tt}{\alpha\alpha}\Bigr) + \log\xi(0)
$$ {#f17}

[]{#b24 .cont} for, since the density of the roots of the size $t$ grows with $t$ only as $\log\frac{t}{2\pi}$, this expression converges, and for an infinite $t$ it becomes infinite only as $t\log t$; so it differs from $\log\xi(t)$ by a function of $tt$ which for a finite $t$ remains continuous and finite and which, divided by $tt$, becomes infinitely small for an infinite $t$. Consequently this difference is a constant, whose value can be determined by putting $t=0$.

[]{#b25} With these means the number of the primes that are smaller than $x$ can now be determined.

[]{#b26} Let $F(x)$ be equal to this number if $x$ is not exactly equal to a prime, but greater by $\frac{1}{2}$ if $x$ is a prime, so that for an $x$ at which $F(x)$ changes by a jump

$$
F(x) = \frac{F(x+0)+F(x-0)}{2}.
$$ {#f18}

[]{#b27} If one now replaces in

$$
\log\zeta(s) = -\sum\log(1-p^{-s}) = \sum p^{-s} + \frac{1}{2}\sum p^{-2s} + \frac{1}{3}\sum p^{-3s} + \dots
$$ {#f19}

$$
p^{-s}\ \text{by}\ s\int_p^\infty x^{-s-1}\,dx,\quad p^{-2s}\ \text{by}\ s\int_{p^2}^\infty x^{-s-1}\,dx,\ \dots,
$$ {#f20}

[]{#b28 .cont} then one obtains

$$
\frac{\log\zeta(s)}{s} = \int_1^\infty f(x)\,x^{-s-1}\,dx,
$$ {#f21}

[]{#b29 .cont} if one denotes

$$
F(x) + \frac{1}{2}F\bigl(x^{\frac{1}{2}}\bigr) + \frac{1}{3}F\bigl(x^{\frac{1}{3}}\bigr) + \dots
$$ {#f22}

[]{#b30 .cont} by $f(x)$.

[]{#b31} This equation is valid for every complex value $a+bi$ of $s$ if $a>1$. But if in this range the equation

$$
g(s) = \int_0^\infty h(x)\,x^{-s}\,d\log x
$$ {#f23}

[]{#b32 .cont} []{.pb n=676} holds, then with the help of Fourier's theorem one can express the function $h$ by the function $g$. If $h(x)$ is real and

$$
g(a+bi) = g_1(b) + ig_2(b),
$$ {#f24}

[]{#b33 .cont} the equation separates into the two following ones

$$
\begin{aligned} g_1(b) &= \int_0^\infty h(x)\,x^{-a} \cos(b\log x)\,d\log x, \\
ig_2(b) &= -i\int_0^\infty h(x)\,x^{-a} \sin(b\log x)\,d\log x. \end{aligned}
$$ {#f25}

[]{#b34} If one multiplies both equations by $\bigl(\cos(b\log y)+i\sin(b\log y)\bigr)\,db$ and integrates from $-\infty$ to $\infty$, then by Fourier's theorem one obtains $\pi h(y)y^{-a}$ on the right-hand side of both, and so, if one adds the two equations and multiplies by $iy^a$,

$$
2\pi i h(y) = \int_{a-\infty i}^{a+\infty i} g(s)\,y^s\,ds,
$$ {#f26}

[]{#b35 .cont} where the integration is to be carried out so that the real part of $s$ remains constant.

[]{#b36} For a value of $y$ at which the function $h(y)$ changes by a jump, the integral represents the mean of the values of the function $h$ on the two sides of the jump. With the definition of the function $f(x)$ assumed here, this function has the same property, and one therefore has quite generally

$$
f(y) = \frac{1}{2\pi i}\int_{a-\infty i}^{a+\infty i} \frac{\log\zeta(s)}{s}\,y^s\,ds.
$$ {#f27}

[]{#b37} For $\log\zeta$ one can now substitute the expression found earlier

$$
\frac{s}{2}\log\pi - \log(s-1) - \log\Pi\,\frac{s}{2} + \log\Bigl(1+\frac{(s-\frac{1}{2})^2}{\alpha\alpha}\Bigr) + \log\xi(0)
$$ {#f28}

[]{#b38 .cont} but the integrals of the individual terms of this expression, extended to infinity, would then not converge, and for this reason it is convenient to transform the equation beforehand into

[]{.pb n=677}

$$
f(x) = -\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{d\frac{\log\zeta(s)}{s}}{ds}\,x^s\,ds
$$ {#f29}

[]{#b39 .cont} by integration by parts.

[]{#b40} Since

$$
-\log\Pi\,\frac{s}{2} = \lim\Bigl(\sum_{n=1}^{n=m}\log\Bigl(1+\frac{s}{2n}\Bigr) - \frac{s}{2}\log m\Bigr),\ \text{for}\ m=\infty,
$$ {#f30}

[]{#b41 .cont} and so

$$
-\frac{d\frac{1}{s}\log\Pi\,\frac{s}{2}}{ds} = \sum_1^\infty \frac{d\frac{1}{s}\log\bigl(1+\frac{s}{2n}\bigr)}{ds},
$$ {#f31}

[]{#b42 .cont} all the terms of the expression for $f(x)$, with the exception of

$$
\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{1}{ss}\log\xi(0)\,x^s\,ds = \log\xi(0)
$$ {#f32}

[]{#b43 .cont} then take the form

$$
\pm\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{d\bigl(\frac{1}{s}\log\bigl(1-\frac{s}{\beta}\bigr)\bigr)}{ds}\,x^s\,ds.
$$ {#f33}

[]{#b44} But now

$$
\frac{d\bigl(\frac{1}{s}\log\bigl(1-\frac{s}{\beta}\bigr)\bigr)}{d\beta} = \frac{1}{(\beta-s)\beta}
$$ {#f34}

[]{#b45 .cont} and, if the real part of $s$ is greater than the real part of $\beta$,

$$
\begin{aligned} \frac{1}{2\pi i}\int_{a-\infty i}^{a+\infty i} \frac{x^s\,ds}{(\beta-s)\beta} = \frac{x^\beta}{\beta} &= \int_\infty^x x^{\beta-1}\,dx, \\
\text{or}\ &= \int_0^x x^{\beta-1}\,dx, \end{aligned}
$$ {#f35}

[]{#b46 .cont} according as the real part of $\beta$ is negative or positive. Hence one has

$$
\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{d\bigl(\frac{1}{s}\log\bigl(1-\frac{s}{\beta}\bigr)\bigr)}{ds}\,x^s\,ds
$$ {#f36}

[]{.pb n=678}

$$
\begin{aligned} &= -\frac{1}{2\pi i}\int_{a-\infty i}^{a+\infty i} \frac{1}{s}\log\Bigl(1-\frac{s}{\beta}\Bigr)\,x^s\,ds \\
&= \int_\infty^x \frac{x^{\beta-1}}{\log x}\,dx + \text{const. in the first case} \\
&\text{and}\ = \int_0^x \frac{x^{\beta-1}}{\log x}\,dx + \text{const. in the second case.} \end{aligned}
$$ {#f36a}

[]{#b47} In the first case the constant of integration is determined if one lets the real part of $\beta$ become negatively infinite; in the second case the integral from 0 to $x$ takes values that differ by $2\pi i$, according as the integration is made through complex values with positive or with negative argument, and, taken on the former path, it becomes infinitely small if the coefficient of $i$ in the value of $\beta$ becomes positively infinite, but on the latter path if this coefficient becomes negatively infinite. From this follows how $\log\bigl(1-\frac{s}{\beta}\bigr)$ on the left-hand side is to be determined so that the constant of integration drops out.

[]{#b48} By putting these values into the expression for $f(x)$ one obtains

$$
\begin{aligned} f(x) = Li(x) &- \sum\nolimits^{\alpha}\Bigl(Li\bigl(x^{\frac{1}{2}+\alpha i}\bigr)+Li\bigl(x^{\frac{1}{2}-\alpha i}\bigr)\Bigr) \\
&+ \int_x^\infty \frac{1}{x^2-1}\,\frac{dx}{x\log x} + \log\xi(0), \end{aligned}
$$ {#f37}

[]{#b49 .cont} if in $\sum\nolimits^{\alpha}$ one puts for $\alpha$ all positive roots (or all roots containing a positive real part) of the equation $\xi(\alpha)=0$, arranged by their size. With the help of a more exact discussion of the function $\xi$, it can easily be shown that with this arrangement the value of the series

$$
\sum\Bigl(Li\bigl(x^{\frac{1}{2}+\alpha i}\bigr)+Li\bigl(x^{\frac{1}{2}-\alpha i}\bigr)\Bigr)\log x
$$ {#f38}

[]{#b50 .cont} agrees with the limit to which

$$
\frac{1}{2\pi i}\int_{a-bi}^{a+bi} \frac{d\frac{1}{s}\sum\log\Bigl(1+\frac{(s-\frac{1}{2})^2}{\alpha\alpha}\Bigr)}{ds}\,x^s\,ds
$$ {#f39}

[]{#b51 .cont} []{.pb n=679} converges when the quantity $b$ grows without bound; but with a changed arrangement the series could take any real value.

[]{#b52} From $f(x)$ one finds $F(x)$ by means of the equation that follows by inversion of the relation

$$
f(x) = \sum\frac{1}{n}\,F\bigl(x^{\frac{1}{n}}\bigr)
$$ {#f40}

[]{#b53 .cont} that is, of the equation

$$
F(x) = \sum(-1)^\mu\,\frac{1}{m}\,f\bigl(x^{\frac{1}{m}}\bigr),
$$ {#f41}

[]{#b54 .cont} in which for $m$ one has to put in turn the numbers that are not divisible by any square except 1, and $\mu$ denotes the number of the prime factors of $m$.

[]{#b55} If one restricts $\sum\nolimits^{\alpha}$ to a finite number of terms, then the derivative of the expression for $f(x)$, or, up to a part that decreases very rapidly with increasing $x$,

$$
\frac{1}{\log x} - 2\sum\nolimits^{\alpha}\frac{\cos(\alpha\log x)\,x^{-\frac{1}{2}}}{\log x}
$$ {#f42}

[]{#b56 .cont} gives an approximate expression for the density of the primes $+$ half the density of the squares of primes $+\frac{1}{3}$ of the density of the cubes of primes etc. of the size $x$.

[]{#b57} The known approximate formula $F(x)=Li(x)$ is therefore correct only up to quantities of the order of $x^{\frac{1}{2}}$, and it gives a value that is somewhat too large; for the terms in the expression of $F(x)$ that are not periodic are, apart from quantities that do not grow to infinity with $x$:

$$
Li(x) - \frac{1}{2}Li\bigl(x^{\frac{1}{2}}\bigr) - \frac{1}{3}Li\bigl(x^{\frac{1}{3}}\bigr) - \frac{1}{5}Li\bigl(x^{\frac{1}{5}}\bigr) + \frac{1}{6}Li\bigl(x^{\frac{1}{6}}\bigr) - \frac{1}{7}Li\bigl(x^{\frac{1}{7}}\bigr) + \dots
$$ {#f43}

[]{#b58} In fact, in the comparison of $Li(x)$ with the number of the primes below $x$ which *Gauss* and *Goldschmidt* undertook and continued up to $x=$ three million, this number has turned out, already from the first hundred thousand on, to be always []{.pb n=680} smaller than $Li(x)$, and the difference grows gradually with $x$, with many fluctuations. But the thickening and thinning of the primes in places, which depend on the periodic terms, have also already attracted attention in the counts, although no law was noticed in them. In a possible new count it would be interesting to follow the influence of the individual periodic terms contained in the expression for the density of the primes. The function $f(x)$ would show a more regular course than $F(x)$; already in the first hundred it can be seen very clearly that this function agrees on average with $Li(x)+\log\xi(0)$.
