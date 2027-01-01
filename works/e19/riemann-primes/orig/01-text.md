---
work: riemann-primes
section: 1
title: Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse
lang: deu
---

[]{.pb n=671}

[]{#b1} Hierauf trug Hr. *Kummer* folgende von Hrn. *Riemann*, Correspondenten der Akademie, mittelst eines an den Sekretar Hrn. *Encke* gerichteten Schreibens vom 19. October d. J. eingesandte Mittheilung „*über die Anzahl der Primzahlen unter einer gegebenen Grösse*” vor:

[]{#b2} Meinen Dank für die Auszeichnung, welche mir die Akademie durch die Aufnahme unter ihre Correspondenten hat zu Theil werden lassen, glaube ich am besten dadurch zu erkennen zu geben, dass ich von der hiedurch erhaltenen Erlaubniss baldigst Gebrauch mache durch Mittheilung einer Untersuchung über die Häufigkeit der Primzahlen; ein Gegenstand, welcher durch das Interesse, welches *Gauss* und *Dirichlet* demselben längere Zeit geschenkt haben, einer solchen Mittheilung vielleicht nicht ganz unwerth erscheint.

[]{#b3} Bei dieser Untersuchung diente mir als Ausgangspunkt die von *Euler* gemachte Bemerkung, dass das Product

$$
\prod \frac{1}{1-\frac{1}{p^s}} = \sum \frac{1}{n^s},
$$ {#f1}

[]{#b4 .cont} []{.pb n=672} wenn für $p$ alle Primzahlen, für $n$ alle ganzen Zahlen gesetzt werden. Die Function der complexen Veränderlichen $s$, welche durch diese beiden Ausdrücke, so lange sie convergiren, dargestellt wird, bezeichne ich durch $\zeta(s)$. Beide convergiren nur, so lange der reelle Theil von $s$ grösser als 1 ist; es lässt sich indess leicht ein immer gültig bleibender Ausdruck der Function finden. Durch Anwendung der Gleichung

$$
\int_0^\infty e^{-nx} x^{s-1}\,dx = \frac{\Pi(s-1)}{n^s}
$$ {#f2}

[]{#b5 .cont} erhält man zunächst

$$
\Pi(s-1)\,\zeta(s) = \int_0^\infty \frac{x^{s-1}\,dx}{e^x-1}.
$$ {#f3}

[]{#b6} Betrachtet man nun das Integral

$$
\int \frac{(-x)^{s-1}\,dx}{e^x-1},
$$ {#f4}

[]{#b7 .cont} von $+\infty$ bis $+\infty$ positiv um ein Grössengebiet erstreckt, welches den Werth 0, aber keinen andern Unstetigkeitswerth der Function unter dem Integralzeichen im Innern enthält, so ergiebt sich dieses leicht als gleich

$$
(e^{-\pi s i}-e^{\pi s i}) \int_0^\infty \frac{x^{s-1}\,dx}{e^x-1},
$$ {#f5}

[]{#b8 .cont} vorausgesetzt, dass in der vieldeutigen Function $(-x)^{s-1} = e^{(s-1)\log(-x)}$ der Logarithmus von $-x$ so bestimmt worden ist, dass er für ein negatives $x$ reell wird. Man hat daher

$$
2\sin \pi s\,\Pi(s-1)\,\zeta(s) = i\int_\infty^\infty \frac{(-x)^{s-1}\,dx}{e^x-1},
$$ {#f6}

[]{#b9 .cont} das Integral in der eben angegebenen Bedeutung verstanden.

[]{#b10} Diese Gleichung giebt nun den Werth der Function $\zeta(s)$ für jedes beliebige complexe $s$ und zeigt, dass sie einwerthig und für alle endlichen Werthe von $s$, ausser 1, endlich ist, so wie auch, dass sie verschwindet, wenn $s$ gleich einer negativen geraden Zahl ist.

[]{#b11} Wenn der reelle Theil von $s$ negativ ist, kann das Integral, statt positiv um das oben angegebene Grössengebiet, auch negativ um das Grössengebiet welches sämmtliche übrigen complexen []{.pb n=673} Grössen enthält erstreckt werden, da das Integral durch Werthe mit unendlich grossem Modul dann unendlich klein ist. Im Innern dieses Grössengebiets aber wird die Function unter dem Integralzeichen nur unstetig, wenn $x$ gleich einem ganzen Vielfachen von $\pm 2\pi i$ wird und das Integral ist daher gleich der Summe der Integrale negativ um diese Werthe genommen. Das Integral um den Werth $n2\pi i$ aber ist $=(-n2\pi i)^{s-1}(-2\pi i)$; man erhält daher

$$
2\sin \pi s\,\Pi(s-1)\,\zeta(s) = (2\pi)^s \sum n^{s-1}\bigl((-i)^{s-1}+i^{s-1}\bigr),
$$ {#f7}

[]{#b12 .cont} also eine Relation zwischen $\zeta(s)$ und $\zeta(1-s)$, welche sich mit Benutzung bekannter Eigenschaften der Function $\Pi$ auch so ausdrücken lässt:

$$
\Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}}\,\zeta(s)
$$ {#f8}

[]{#b13 .cont} bleibt ungeändert, wenn $s$ in $1-s$ verwandelt wird.

[]{#b14} Diese Eigenschaft der Function veranlasste mich statt $\Pi(s-1)$ das Integral $\Pi\bigl(\frac{s}{2}-1\bigr)$ in dem allgemeinen Gliede der Reihe $\sum\frac{1}{n^s}$ einzuführen, wodurch man einen sehr bequemen Ausdruck der Function $\zeta(s)$ erhält. In der That hat man

$$
\frac{1}{n^s}\,\Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}} = \int_0^\infty e^{-nn\pi x}\,x^{\frac{s}{2}-1}\,dx,
$$ {#f9}

[]{#b15 .cont} also, wenn man

$$
\sum_1^\infty e^{-nn\pi x} = \psi(x)
$$ {#f10}

[]{#b16 .cont} setzt,

$$
\Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}}\,\zeta(s) = \int_0^\infty \psi(x)\,x^{\frac{s}{2}-1}\,dx,
$$ {#f11}

[]{#b17 .cont} oder da $2\psi(x)+1 = x^{-\frac{1}{2}}\bigl(2\psi\bigl(\frac{1}{x}\bigr)+1\bigr)$, (Jacobi. Fund. S. 184)

$$
\begin{aligned} \Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}}\,\zeta(s) &= \int_1^\infty (x)\psi\,x^{\frac{s}{2}-1}\,dx + \int_0^1 \psi\Bigl(\frac{1}{x}\Bigr)\,x^{\frac{s}{2}-\frac{3}{2}}\,dx \\
&\quad + \frac{1}{2}\int_0^1 \Bigl(x^{\frac{s}{2}-\frac{3}{2}}-x^{\frac{s}{2}-1}\Bigr)\,dx \\
&= \frac{1}{s(s-1)} + \int_1^\infty \psi(x)\,\Bigl(x^{\frac{s}{2}-1}+x^{-\frac{1}{2}-\frac{s}{2}}\Bigr)\,dx. \end{aligned}
$$ {#f12}

[]{#b18} []{.pb n=674} Ich setze nun $s=\frac{1}{2}+ti$ und

$$
\Pi\Bigl(\frac{s}{2}\Bigr)\,(s-1)\,\pi^{-\frac{s}{2}}\,\zeta(s) = \xi(t),
$$ {#f13}

[]{#b19 .cont} so dass

$$
\xi(t) = \frac{1}{2} - \Bigl(tt+\frac{1}{4}\Bigr) \int_1^\infty \psi(x)\,x^{-\frac{3}{4}} \cos\Bigl(\frac{1}{2}t\log x\Bigr)\,dx
$$ {#f14}

[]{#b20 .cont} oder auch

$$
\xi(t) = 4\int_1^\infty \frac{d\bigl(x^{\frac{3}{2}}\,\psi'(x)\bigr)}{dx}\,x^{-\frac{1}{4}} \cos\Bigl(\frac{1}{2}t\log x\Bigr)\,dx.
$$ {#f15}

[]{#b21} Diese Function ist für alle endlichen Werthe von $t$ endlich, und lässt sich nach Potenzen von $tt$ in eine sehr schnell convergirende Reihe entwickeln. Da für einen Werth von $s$, dessen reeller Bestandtheil grösser als 1 ist, $\log\zeta(s) = -\sum\log(1-p^{-s})$ endlich bleibt und von den Logarithmen der übrigen Factoren von $\xi(t)$ dasselbe gilt, so kann die Function $\xi(t)$ nur verschwinden, wenn der imaginäre Theil von $t$ zwischen $\frac{1}{2}i$ und $-\frac{1}{2}i$ liegt. Die Anzahl der Wurzeln von $\xi(t)=0$, deren reeller Theil zwischen 0 und $T$ liegt, ist etwa

$$
= \frac{T}{2\pi}\log\frac{T}{2\pi} - \frac{T}{2\pi};
$$ {#f16}

[]{#b22 .cont} denn das Integral $\int d\log\xi(t)$ positiv um den Inbegriff der Werthe von $t$ erstreckt, deren imaginärer Theil zwischen $\frac{1}{2}i$ und $-\frac{1}{2}i$ und deren reeller Theil zwischen 0 und $T$ liegt, ist, (bis auf einen Bruchtheil von der Ordnung der Grösse $\frac{1}{T}$) gleich $\bigl(T\log\frac{T}{2\pi}-T\bigr)i$; dieses Integral aber ist gleich der Anzahl der in diesem Gebiet liegenden Wurzeln von $\xi(t)=0$, multiplicirt mit $2\pi i$. Man findet nun in der That etwa so viel reelle Wurzeln innerhalb dieser Grenzen, und es ist sehr wahrscheinlich, dass alle Wurzeln reell sind. Hiervon wäre allerdings ein strenger Beweis zu wünschen; ich habe indess die Aufsuchung desselben nach einigen flüchtigen vergeblichen Versuchen vorläufig bei Seite gelassen, da er für den nächsten Zweck meiner Untersuchung entbehrlich schien.

[]{#b23} []{.pb n=675} Bezeichnet man durch $\alpha$ jede Wurzel der Gleichung $\xi(\alpha)=0$, so kann man $\log\xi(t)$ durch

$$
\sum \log\Bigl(1-\frac{tt}{\alpha\alpha}\Bigr) + \log\xi(0)
$$ {#f17}

[]{#b24 .cont} ausdrücken; denn da die Dichtigkeit der Wurzeln von der Grösse $t$ mit $t$ nur wie $\log\frac{t}{2\pi}$ wächst, so convergirt dieser Ausdruck und wird für ein unendliches $t$ nur unendlich wie $t\log t$; er unterscheidet sich also von $\log\xi(t)$ um eine Function von $tt$, die für ein endliches $t$ stetig und endlich bleibt und mit $tt$ dividirt für ein unendliches $t$ unendlich klein wird. Dieser Unterschied ist folglich eine Constante, deren Werth durch Einsetzung von $t=0$ bestimmt werden kann.

[]{#b25} Mit diesen Hülfsmitteln lässt sich nun die Anzahl der Primzahlen, die kleiner als $x$ sind, bestimmen.

[]{#b26} Es sei $F(x)$, wenn $x$ nicht gerade einer Primzahl gleich ist, gleich dieser Anzahl, wenn aber $x$ eine Primzahl ist, um $\frac{1}{2}$ grösser, so dass für ein $x$, bei welchem $F(x)$ sich sprungweise ändert,

$$
F(x) = \frac{F(x+0)+F(x-0)}{2}.
$$ {#f18}

[]{#b27} Ersetzt man nun in

$$
\log\zeta(s) = -\sum\log(1-p^{-s}) = \sum p^{-s} + \frac{1}{2}\sum p^{-2s} + \frac{1}{3}\sum p^{-3s} + \dots
$$ {#f19}

$$
p^{-s}\ \text{durch}\ s\int_p^\infty x^{-s-1}\,dx,\quad p^{-2s}\ \text{durch}\ s\int_{p^2}^\infty x^{-s-1}\,dx,\ \dots,
$$ {#f20}

[]{#b28 .cont} so erhält man

$$
\frac{\log\zeta(s)}{s} = \int_1^\infty f(x)\,x^{-s-1}\,dx,
$$ {#f21}

[]{#b29 .cont} wenn man

$$
F(x) + \frac{1}{2}F\bigl(x^{\frac{1}{2}}\bigr) + \frac{1}{3}F\bigl(x^{\frac{1}{3}}\bigr) + \dots
$$ {#f22}

[]{#b30 .cont} durch $f(x)$ bezeichnet.

[]{#b31} Diese Gleichung ist gültig für jeden complexen Werth $a+bi$ von $s$, wenn $a>1$. Wenn aber in diesem Umfange die Gleichung

$$
g(s) = \int_0^\infty h(x)\,x^{-s}\,d\log x
$$ {#f23}

[]{#b32 .cont} []{.pb n=676} gilt, so kann man mit Hülfe des Fourier'schen Satzes die Function $h$ durch die Function $g$ ausdrücken. Die Gleichung zerfällt, wenn $h(x)$ reell ist und

$$
g(a+bi) = g_1(b) + ig_2(b),
$$ {#f24}

[]{#b33 .cont} in die beiden folgenden

$$
\begin{aligned} g_1(b) &= \int_0^\infty h(x)\,x^{-a} \cos(b\log x)\,d\log x, \\
ig_2(b) &= -i\int_0^\infty h(x)\,x^{-a} \sin(b\log x)\,d\log x. \end{aligned}
$$ {#f25}

[]{#b34} Wenn man beide Gleichungen mit $\bigl(\cos(b\log y)+i\sin(b\log y)\bigr)\,db$ multiplicirt und von $-\infty$ bis $\infty$ integrirt, so erhält man in beiden auf der rechten Seite nach dem Fourier'schen Satze $\pi h(y)y^{-a}$, also, wenn man beide Gleichungen addirt und mit $iy^a$ multiplicirt

$$
2\pi i h(y) = \int_{a-\infty i}^{a+\infty i} g(s)\,y^s\,ds,
$$ {#f26}

[]{#b35 .cont} worin die Integration so auszuführen ist, dass der reelle Theil von $s$ constant bleibt.

[]{#b36} Das Integral stellt für einen Werth von $y$, bei welchem eine sprungweise Änderung der Function $h(y)$ stattfindet, den Mittelwerth aus den Werthen der Function $h$ zu beiden Seiten des Sprunges dar. Bei der hier vorausgesetzten Bestimmungsweise der Function $f(x)$ besitzt diese dieselbe Eigenschaft, und man hat daher völlig allgemein

$$
f(y) = \frac{1}{2\pi i}\int_{a-\infty i}^{a+\infty i} \frac{\log\zeta(s)}{s}\,y^s\,ds.
$$ {#f27}

[]{#b37} Für $\log\zeta$ kann man nun den früher gefundenen Ausdruck

$$
\frac{s}{2}\log\pi - \log(s-1) - \log\Pi\,\frac{s}{2} + \log\Bigl(1+\frac{(s-\frac{1}{2})^2}{\alpha\alpha}\Bigr) + \log\xi(0)
$$ {#f28}

[]{#b38 .cont} substituiren; die Integrale der einzelnen Glieder dieses Ausdrucks würden aber dann in's Unendliche ausgedehnt nicht convergiren, weshalb es zweckmässig ist, die Gleichung vorher durch partielle Integration in

[]{.pb n=677}

$$
f(x) = -\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{d\frac{\log\zeta(s)}{s}}{ds}\,x^s\,ds
$$ {#f29}

[]{#b39 .cont} umzuformen.

[]{#b40} Da

$$
-\log\Pi\,\frac{s}{2} = \lim\Bigl(\sum_{n=1}^{n=m}\log\Bigl(1+\frac{s}{2n}\Bigr) - \frac{s}{2}\log m\Bigr),\ \text{für}\ m=\infty,
$$ {#f30}

[]{#b41 .cont} also

$$
-\frac{d\frac{1}{s}\log\Pi\,\frac{s}{2}}{ds} = \sum_1^\infty \frac{d\frac{1}{s}\log\bigl(1+\frac{s}{2n}\bigr)}{ds},
$$ {#f31}

[]{#b42 .cont} so erhalten dann sämmtliche Glieder des Ausdrucks für $f(x)$ mit Ausnahme von

$$
\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{1}{ss}\log\xi(0)\,x^s\,ds = \log\xi(0)
$$ {#f32}

[]{#b43 .cont} die Form

$$
\pm\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{d\bigl(\frac{1}{s}\log\bigl(1-\frac{s}{\beta}\bigr)\bigr)}{ds}\,x^s\,ds.
$$ {#f33}

[]{#b44} Nun ist aber

$$
\frac{d\bigl(\frac{1}{s}\log\bigl(1-\frac{s}{\beta}\bigr)\bigr)}{d\beta} = \frac{1}{(\beta-s)\beta}
$$ {#f34}

[]{#b45 .cont} und, wenn der reelle Theil von $s$ grösser als der reelle Theil von $\beta$ ist,

$$
\begin{aligned} \frac{1}{2\pi i}\int_{a-\infty i}^{a+\infty i} \frac{x^s\,ds}{(\beta-s)\beta} = \frac{x^\beta}{\beta} &= \int_\infty^x x^{\beta-1}\,dx, \\
\text{oder}\ &= \int_0^x x^{\beta-1}\,dx, \end{aligned}
$$ {#f35}

[]{#b46 .cont} je nachdem der reelle Theil von $\beta$ negativ oder positiv ist. Man hat daher

$$
\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{d\bigl(\frac{1}{s}\log\bigl(1-\frac{s}{\beta}\bigr)\bigr)}{ds}\,x^s\,ds
$$ {#f36}

[]{.pb n=678}

$$
\begin{aligned} &= -\frac{1}{2\pi i}\int_{a-\infty i}^{a+\infty i} \frac{1}{s}\log\Bigl(1-\frac{s}{\beta}\Bigr)\,x^s\,ds \\
&= \int_\infty^x \frac{x^{\beta-1}}{\log x}\,dx + \text{const. im ersten} \\
&\text{und}\ = \int_0^x \frac{x^{\beta-1}}{\log x}\,dx + \text{const. im zweiten Falle.} \end{aligned}
$$ {#f36a}

[]{#b47} Im ersten Falle bestimmt sich die Integrationsconstante, wenn man den reellen Theil von $\beta$ negativ unendlich werden lässt; im zweiten Falle erhält das Integral von 0 bis $x$ um $2\pi i$ verschiedene Werthe, je nachdem die Integration durch complexe Werthe mit positiven oder negativen Arcus geschieht, und wird, auf jenem Wege genommen, unendlich klein, wenn der Coefficient von $i$ in dem Werthe von $\beta$ positiv unendlich wird, auf letzterem aber, wenn dieser Coefficient negativ unendlich wird. Hieraus ergiebt sich, wie auf der linken Seite $\log\bigl(1-\frac{s}{\beta}\bigr)$ zu bestimmen ist, damit die Integrationsconstante wegfällt.

[]{#b48} Durch Einsetzung dieser Werthe in den Ausdruck für $f(x)$ erhält man

$$
\begin{aligned} f(x) = Li(x) &- \sum\nolimits^{\alpha}\Bigl(Li\bigl(x^{\frac{1}{2}+\alpha i}\bigr)+Li\bigl(x^{\frac{1}{2}-\alpha i}\bigr)\Bigr) \\
&+ \int_x^\infty \frac{1}{x^2-1}\,\frac{dx}{x\log x} + \log\xi(0), \end{aligned}
$$ {#f37}

[]{#b49 .cont} wenn in $\sum\nolimits^{\alpha}$ für $\alpha$ sämmtliche positiven (oder einen positiven reellen Theil enthaltenden) Wurzeln der Gleichung $\xi(\alpha)=0$, ihrer Grösse nach geordnet, gesetzt werden. Es lässt sich, mit Hülfe einer genaueren Discussion der Function $\xi$, leicht zeigen, dass bei dieser Anordnung der Werth der Reihe

$$
\sum\Bigl(Li\bigl(x^{\frac{1}{2}+\alpha i}\bigr)+Li\bigl(x^{\frac{1}{2}-\alpha i}\bigr)\Bigr)\log x
$$ {#f38}

[]{#b50 .cont} mit dem Grenzwerth, gegen welchen

$$
\frac{1}{2\pi i}\int_{a-bi}^{a+bi} \frac{d\frac{1}{s}\sum\log\Bigl(1+\frac{(s-\frac{1}{2})^2}{\alpha\alpha}\Bigr)}{ds}\,x^s\,ds
$$ {#f39}

[]{#b51 .cont} []{.pb n=679} bei unaufhörlichem Wachsen der Grösse $b$ convergirt, übereinstimmt; durch veränderte Anordnung aber würde sie jeden beliebigen reellen Werth erhalten können.

[]{#b52} Aus $f(x)$ findet sich $F(x)$ mittelst der durch Umkehrung der Relation

$$
f(x) = \sum\frac{1}{n}\,F\bigl(x^{\frac{1}{n}}\bigr)
$$ {#f40}

[]{#b53 .cont} sich ergebenden Gleichung

$$
F(x) = \sum(-1)^\mu\,\frac{1}{m}\,f\bigl(x^{\frac{1}{m}}\bigr),
$$ {#f41}

[]{#b54 .cont} worin für $m$ der Reihe nach die durch kein Quadrat ausser 1 theilbaren Zahlen zu setzen sind und $\mu$ die Anzahl der Primfactoren von $m$ bezeichnet.

[]{#b55} Beschränkt man $\sum\nolimits^{\alpha}$ auf eine endliche Zahl von Gliedern, so giebt die Derivirte des Ausdrucks für $f(x)$ oder, bis auf einen mit wachsendem $x$ sehr schnell abnehmenden Theil,

$$
\frac{1}{\log x} - 2\sum\nolimits^{\alpha}\frac{\cos(\alpha\log x)\,x^{-\frac{1}{2}}}{\log x}
$$ {#f42}

[]{#b56 .cont} einen angenäherten Ausdruck für die Dichtigkeit der Primzahlen $+$ der halben Dichtigkeit der Primzahlquadrate $+\frac{1}{3}$ von der Dichtigkeit der Primzahlcuben u. s. w. von der Grösse $x$.

[]{#b57} Die bekannte Näherungsformel $F(x)=Li(x)$ ist also nur bis auf Grössen von der Ordnung der Grösse $x^{\frac{1}{2}}$ richtig und giebt einen etwas zu grossen Werth; denn die nicht periodischen Glieder in dem Ausdrucke von $F(x)$ sind, von Grössen, die mit $x$ nicht in's Unendliche wachsen, abgesehen:

$$
Li(x) - \frac{1}{2}Li\bigl(x^{\frac{1}{2}}\bigr) - \frac{1}{3}Li\bigl(x^{\frac{1}{3}}\bigr) - \frac{1}{5}Li\bigl(x^{\frac{1}{5}}\bigr) + \frac{1}{6}Li\bigl(x^{\frac{1}{6}}\bigr) - \frac{1}{7}Li\bigl(x^{\frac{1}{7}}\bigr) + \dots
$$ {#f43}

[]{#b58} In der That hat sich bei der von *Gauss* und *Goldschmidt* vorgenommenen und bis zu $x=$ drei Millionen fortgesetzten Vergleichung von $Li(x)$ mit der Anzahl der Primzahlen unter $x$ diese Anzahl schon vom ersten Hunderttausend an stets []{.pb n=680} kleiner als $Li(x)$ ergeben, und zwar wächst die Differenz unter manchen Schwankungen allmählich mit $x$. Aber auch die von den periodischen Gliedern abhängige stellenweise Verdichtung und Verdünnung der Primzahlen hat schon bei den Zählungen die Aufmerksamkeit erregt, ohne dass jedoch hierin eine Gesetzmässigkeit bemerkt worden wäre. Bei einer etwaigen neuen Zählung würde es interessant sein, den Einfluss der einzelnen in dem Ausdrucke für die Dichtigkeit der Primzahlen enthaltenen periodischen Glieder zu verfolgen. Einen regelmässigeren Gang als $F(x)$ würde die Function $f(x)$ zeigen, welche sich schon im ersten Hundert sehr deutlich als mit $Li(x)+\log\xi(0)$ im Mittel übereinstimmend erkennen lässt.
