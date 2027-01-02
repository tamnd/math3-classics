---
work: noether-idealtheorie
section: 11
title: "§ 10. Spezialfall des Polynombereichs"
lang: deu
---

[]{#b1} 1. Der zugrunde gelegte Ringbereich $\Sigma$ bestehe aus allen Polynomen von $x_1 \ldots x_n$ mit beliebigen komplexen Koeffizienten, für den nach dem Hilbertschen Theorem von der Modulbasis (Ann. 36) die Endlichkeitsbedingung erfüllt ist. Es handelt sich um den *Zusammenhang unserer Sätze mit den bekannten Sätzen der Eliminations- und Modultheorie*.

[]{#b2} Dieser Zusammenhang wird hergestellt durch den folgenden Spezialfall eines bekannten Hilbertschen Satzes[^40]:

[]{#b3} Verschwindet $f$ für jedes (endliche) Wertsystem von $x_1 \ldots x_n$, das Nullstelle aller Polynome eines Primideals $\mathfrak{P}$ (Nullstelle von $\mathfrak{P}$) ist, so ist $f$ durch $\mathfrak{P}$ teilbar. M. a. W.: Ein Primideal $\mathfrak{P}$ besteht aus der *Gesamtheit* der Polynome, die in seinen Nullstellen verschwinden[^41].

[]{#b4} []{.pb n=58}Verschwindet somit ein Produkt $f\cdot g$ für alle Nullstellen von $\mathfrak{P}$, so verschwindet mindestens ein Faktor; die Nullstellen bilden ein *irreduzibles algebraisches Gebilde*. Legt man umgekehrt diese Definition des irreduziblen Gebildes zugrunde, so zeigt sich, daß die Gesamtheit der in einem irreduziblen Gebilde verschwindenden Polynome ein Primideal bilden; Primideal und irreduzibles Gebilde entsprechen sich somit eineindeutig. Wegen $\mathfrak{Q}\equiv 0\,(\mathfrak{P})$, $\mathfrak{P}^\varrho\equiv 0\,(\mathfrak{Q})$ stimmen ferner die Nullstellen eines primären Ideals mit denen seines zugehörigen Primideals überein[^42]. Die Darstellung eines Ideals als kleinstes gemeinsames Vielfaches von größten primären Idealen ergibt also eine Auflösung aller Nullstellen des Ideals in irreduzible Gebilde; und wie Lasker gezeigt hat, gilt auch das Umgekehrte. *Der Eindeutigkeitsnachweis der zugehörigen Primideale entspricht also hier dem Fundamentalsatz der Eliminationstheorie von der eindeutigen Zerlegbarkeit eines algebraischen Gebildes in irreduzible Gebilde*; kann für spezielle Polynombereiche, wo keine eindeutige Produktdarstellung der Polynome durch irreduzible Polynome des Bereichs und folglich auch keine Eliminationstheorie besteht, als Äquivalent dieses Satzes der Eliminationstheorie gelten.

[]{#b5} Die den isolierten primären Idealen entsprechenden irreduziblen Gebilde sind genau die bei der „Minimalresolvente“[^43] auftretenden; denn die Nullstellen jedes nicht-isolierten größten primären Ideals sind zugleich Nullstellen mindestens eines isolierten; nämlich eines solchen, dessen zugehöriges Primideal durch das des nicht-isolierten Ideals teilbar ist. Die Eindeutigkeit der isolierten primären Ideale ergibt also in den Exponenten neue invariante Multiplizitätszahlen. Auch die Eindeutigkeitssätze bei der Auflösung der primären Ideale in irreduzible können als Ergänzung der Eliminationstheorie im Sinn der Multiplizität angesehen werden.

[]{#b6} []{.pb n=59}Nach diesen Bemerkungen lassen sich die verschiedenen Zerlegungen in ihrem Verhalten zu den algebraischen Gebilden deuten. Den paarweise teilerfremden Idealen entsprechen solche Gebilde, die keine gemeinsame Nullstelle besitzen; bei den gegenseitig relativprimen Idealen ist kein irreduzibles Gebilde des einen Ideals zugleich gemeinsame Nullstelle; die größten primären Ideale verschwinden nur in irreduzibeln Gebilden, die alle voneinander verschieden sind; bei der Zerlegung in irreduzible Ideale können dieselben irreduziblen Gebilde auch mehrfach auftreten.

[]{#b7} Bemerkt sei noch, daß an Stelle des allgemeinen Polynombereichs auch der Bereich aller homogenen Formen zugrunde gelegt werden kann, denn man überzeugt sich leicht, daß auch bei den dort geltenden Verknüpfungen — die Addition ist nur für Formen gleicher Dimensionen definiert — die allgemeinen Sätze erhalten bleiben[^44].

[]{#b8} Ein einfachstes Beispiel der vier verschiedenen Zerlegungen — für das die Formeln unten folgen — ist nach dem obigen etwa gegeben durch eine Gerade und zwei dazu windschiefe, sich schneidende Gerade, von denen eine einen vom Schnittpunkt verschiedenen Punkt in höherer Multiplizität enthält. Der Zerlegung in teilerfremd-irreduzible Ideale entspricht die Zerlegung in die Gerade und das dazu windschiefe Gebilde; dies Gebilde zerfällt bei der Zerlegung in relativprim-irreduzible Ideale in die beiden Geraden; der Zerlegung in größte primäre Ideale entspricht eine Ablösung des Punktes höherer Multiplizität, während die Zerlegung in irreduzible Ideale eine Auflösung dieses Punktes bedingt.

[]{#b9} Nimmt man diesen Punkt zum Anfangspunkt, die durchlaufende Gerade zur $y$-Achse, die diese schneidende Gerade der $x$-Achse parallel, die dazu windschiefe Gerade der $z$-Achse parallel, so wird eine solche Konfiguration etwa dargestellt durch die folgenden *irreduziblen Ideale*[^45]:

$$
\begin{gathered}
\mathfrak{B}_1=(x-1,y);\qquad \mathfrak{B}_2=(y-1,z);\qquad \mathfrak{B}_3=(x,z);\qquad \mathfrak{B}_4=(x^3,y,z); \\
\mathfrak{B}_5=(x^2,y^2,z).
\end{gathered}
$$ {#f1}

[]{#b10 .cont} Die *zugehörigen Primideale* werden:

$$
\mathfrak{P}_1=\mathfrak{B}_1;\qquad \mathfrak{P}_2=\mathfrak{B}_2;\qquad \mathfrak{P}_3=\mathfrak{B}_3;\qquad \mathfrak{P}_4=\mathfrak{P}_5=(x,y,z).
$$ {#f2}

[]{#b11 .cont} Die *größten primären Ideale* werden:

$$
\mathfrak{Q}_1=\mathfrak{B}_1;\qquad \mathfrak{Q}_2=\mathfrak{B}_2;\qquad \mathfrak{Q}_3=\mathfrak{B}_3;\qquad \mathfrak{Q}_4=[\mathfrak{B}_4,\mathfrak{B}_5]=(x^3,y^2,x^2y,z).
$$ {#f3}

[]{#b12 .cont} Die *relativprim-irreduziblen Ideale* werden:

$$
\mathfrak{R}_1=\mathfrak{Q}_1;\qquad \mathfrak{R}_2=\mathfrak{Q}_2;\qquad \mathfrak{R}_3=[\mathfrak{Q}_3,\mathfrak{Q}_4]=(x^3,x^2y,xy^2,z).
$$ {#f4}

[]{#b13 .cont} []{.pb n=60}Die *teilerfremd-irreduzibeln Ideale* werden:

$$
\mathfrak{S}_1=\mathfrak{R}_1;\qquad \mathfrak{S}_2=[\mathfrak{R}_2,\mathfrak{R}_3]=((y-1)x^3,(y-1)x^2y,(y-1)xy^2,z).
$$ {#f5}

[]{#b14 .cont} Daraus kommt das *Gesamtideal*:

$$
\begin{gathered}
\mathfrak{M}=[\mathfrak{S}_1,\mathfrak{S}_2]=\mathfrak{S}_1\cdot\mathfrak{S}_2 \\
=((x-1)(y-1)x^3,(y-1)x^2y,(y-1)xy^2,(x-1)z,y(y-1)x^3,yz),
\end{gathered}
$$ {#f6}

[]{#b15 .cont} wobei

$$
1=-(y-1)x^3+(y-1)(x^3-1)+y,
$$ {#f7}

$$
(y-1)(x^3-1)+y\equiv 0\,(\mathfrak{S}_1);\qquad -(y-1)x^3\equiv 0\,(\mathfrak{S}_2).
$$ {#f8}

[]{#b16} Dabei sind die Ideale $\mathfrak{B}_1$, $\mathfrak{B}_2$, $\mathfrak{B}_3$ isolierte, also auch bei den Zerlegungen in irreduzible und größte primäre Ideale eindeutig bestimmt. Die Ideale $\mathfrak{B}_4$ und $\mathfrak{B}_5$ bzw. $\mathfrak{Q}_4$ sind nicht-isolierte; sie sind nicht eindeutig bestimmt, sondern etwa ersetzbar durch $\mathfrak{D}_4=(x^3,y+\lambda x^2,z)$, $\mathfrak{D}_5=(x^2+\mu xy,y^2,z)$; ebenso ist $\mathfrak{Q}_4$ ersetzbar durch

$$
\overline{\mathfrak{Q}}_4=(x^3,x^2y,y^2+\lambda xy,z).
$$ {#f10}

[]{#b18} 2. Ebenso wie der allgemeine (und der ganzzahlige) Polynombereich erfüllt auch jeder *endliche Integritätsbereich aus Polynomen* — wie das Hilbertsche Theorem von der Modulbasis zeigt — die Endlichkeitsbedingung[^46], wobei die Koeffizienten einem beliebigen Körper zugewiesen werden können. Wir geben noch ein Beispiel für den *Bereich aller geraden Polynome*, als dem einfachsten Bereich, wo wegen $x^2\cdot y^2=(xy)^2$ keine eindeutige Produktdarstellung der Polynome durch irreduzible Polynome des Bereichs existiert. Es handelt sich um die gleiche Konfiguration wie in dem obigen Beispiel, die jetzt gegeben wird durch die *irreduziblen Ideale*:

$$
\begin{gathered}
\mathfrak{B}_1=(x^2-1,xy,y^2,yz);\qquad \mathfrak{B}_2=(y^2-1,xz,yz,z^2); \\
\mathfrak{B}_3=(x^2,xy,xz,yz,z^2);\qquad \mathfrak{B}_4=(x^4,xy,y^2,xz,yz,z^2); \\
\mathfrak{B}_5=(x^2,y^2,xz,yz,z^2).
\end{gathered}
$$ {#f11}

[]{#b19} Die *zugehörigen Primideale* werden:

$$
\mathfrak{P}_1=\mathfrak{B}_1;\qquad \mathfrak{P}_2=\mathfrak{B}_2;\qquad \mathfrak{P}_3=\mathfrak{B}_3;\qquad \mathfrak{P}_4=\mathfrak{P}_5=(x^2,xy,y^2,xz,yz,z^2).
$$ {#f12}

[]{#b20} Daß $\mathfrak{P}_1$ Primideal wird, folgt daraus, daß jedes Polynom des Bereichs von der Form wird:

$$
f\equiv\varphi(z^2)+xz\,\psi(z^2)\; (\mathfrak{P}_1).
$$ {#f13}

[]{#b21 .cont} Sei also

$$
f_1\equiv\varphi_1(z^2)+xz\,\psi_1(z^2);\qquad f_2\equiv\varphi_2(z^2)+xz\,\psi_2(z^2),
$$ {#f14}

[]{#b22 .cont} []{.pb n=61}so folgt aus $f_1\cdot f_2\equiv 0\,(\mathfrak{P}_1)$ das Bestehen der Gleichungen:

$$
\varphi_1\varphi_2+z^2\psi_1\psi_2=0;\qquad \varphi_2\psi_1+\varphi_1\psi_2=0
$$ {#f15}

[]{#b23 .cont} und daraus $f_1\equiv 0\,(\mathfrak{P}_1)$ oder $f_2\equiv 0\,(\mathfrak{P}_1)$.

[]{#b23a} Genau so zeigt sich, daß $\mathfrak{P}_2$ Primideal wird; $\mathfrak{P}_3$ wird Primideal, da jedes Polynom des Bereichs mod $\mathfrak{P}_3$ einem Polynom von $y^2$ kongruent wird; $\mathfrak{P}_4$ besteht aus allen Polynomen des Bereichs. Es werden also auch $\mathfrak{B}_1$; $\mathfrak{B}_2$ und $\mathfrak{B}_3$ als Primideale irreduzibel; $\mathfrak{B}_4$ und $\mathfrak{B}_5$ besitzen aber je nur den einzigen echten Teiler $\mathfrak{P}_4$, sind also notwendig irreduzibel.

[]{#b24} Aus den irreduziblen Idealen ergeben sich die *größten primären*:

$$
\begin{gathered}
\mathfrak{Q}_1=\mathfrak{B}_1;\qquad \mathfrak{Q}_2=\mathfrak{B}_2;\qquad \mathfrak{Q}_3=\mathfrak{B}_3;\\
\mathfrak{Q}_4=[\mathfrak{B}_4,\mathfrak{B}_5]=(x^4,x^3y,y^2,xz,yz,z^2);
\end{gathered}
$$ {#f16}

[]{#b25 .cont} die *relativprim-irreduziblen Ideale*:

$$
\mathfrak{R}_1=\mathfrak{Q}_1;\qquad \mathfrak{R}_2=\mathfrak{Q}_2;\qquad \mathfrak{R}_3=[\mathfrak{Q}_3,\mathfrak{Q}_4]=(x^4,x^3y,x^2y^2,xy^3,xz,yz,z^2),
$$ {#f17}

[]{#b26 .cont} die *teilerfremd-irreduziblen Ideale*:

$$
\begin{gathered}
\mathfrak{S}_1=\mathfrak{R}_1;\qquad \mathfrak{S}_2=[\mathfrak{R}_2,\mathfrak{R}_3] \\
=((y^2-1)x^4,(y^2-1)x^3y,(y^2-1)x^2y^2,(y^2-1)xy^3,xz,yz,z^2).
\end{gathered}
$$ {#f18}

[]{#b27 .cont} Es wird wie im ersten Beispiel:

$$
[\mathfrak{B}_4,\mathfrak{B}_5]=[\mathfrak{D}_4,\mathfrak{D}_5];
$$ {#f19}

[]{#b28 .cont} wo

$$
\begin{gathered}
\mathfrak{D}_4=(x^4,xy+\lambda x^2,\ldots);\qquad \mathfrak{D}_5=(x^2+\mu xy,\ldots)\qquad \lambda\cdot\mu\ne1; \\
[\mathfrak{Q}_3,\mathfrak{Q}_4]=[\mathfrak{Q}_3,\overline{\mathfrak{Q}}_4];\quad\text{wo}\quad \overline{\mathfrak{Q}}_4=(x^4,x^3y,y^2+\lambda xy,\ldots).
\end{gathered}
$$ {#f20}

[]{#b30} Die übrigen irreduziblen bzw. größten primären Ideale $\mathfrak{B}_1$, $\mathfrak{B}_2$, $\mathfrak{B}_3$ sind als isolierte Ideale eindeutig bestimmt.

[^40]: Über die vollen Invariantensysteme. Math. Ann. 42 (1893), § 3, S. 313.

[^41]: Dieser Spezialfall läßt sich, wie Lasker [Math. Ann. 60 (1905), S. 607] gezeigt hat, im Fall homogener Formen auch direkt beweisen, und es folgt dann umgekehrt hieraus wieder der Hilbertsche Satz (im homogenen und inhomogenen Fall), den wir so aussprechen können: Verschwindet ein Ideal $\mathfrak{R}$ in allen Nullstellen von $\mathfrak{M}$, so ist eine Potenz von $\mathfrak{R}$ durch $\mathfrak{M}$ teilbar. Dieser Satz, und ebenso der Spezialfall, gilt aber nur, wenn der Wertevorrat der $x$ *algebraisch abgeschlossen* ist, kann daher aus unsern Sätzen allein nicht folgen, sondern muß die Wurzelexistenz benutzen; etwa an der Stelle, daß ein Ideal, dessen Nullstellen nur aus $x_1=0\ldots x_n=0$ bestehen, alle Potenzprodukte der $x$ von einer gewissen Dimension an enthält. Der übrige Beweis läßt sich unter Benutzung unserer Sätze gegenüber Lasker etwas vereinfachen. Lasker muß nämlich auch zum Nachweis der Zerlegung eines Ideals in größte primäre den Hilbertschen Satz heranziehen.

[^42]: Diese Eigenschaft eines primären Ideals, ein irreduzibles Gebilde zu besitzen, nimmt Macaulay (vgl. Einleitung) zur Definition, während Lasker nur den Begriff der Mannigfaltigkeit eines Gebildes in die Definition aufnimmt, im übrigen abstrakt definiert. Die nur für $x_1=0\ldots x_n=0$ verschwindenden primären Ideale nehmen bei Lasker eine Sonderstellung ein.

[^43]: Vgl. etwa J. König, Einleitung in die allgemeine Theorie der algebraischen Größen (Leipzig, Teubner, 1903), S. 235.

[^44]: Daß hier aber im Falle der Mehrdeutigkeit neben homogenen auch inhomogene Zerlegungen existieren können, zeigt das Beispiel: $(x^3,xy,y^3)=[(x^3,y);(y^3,x)]=[(xy,x^3,y^3,x+y^2);(xy,x^3,y^3,y+x^2)]$.

[^45]: Davon sind die drei ersten als Primideale irreduzibel; $\mathfrak{B}_4$ da es nur die Teiler $(x^2,y,z)$ und $(x,y,z)$ besitzt; $\mathfrak{B}_5$ da *jeder* Teiler das Polynom $xy$ enthält.

[^46]: Ist umgekehrt für einen Polynombereich die Endlichkeitsbedingung erfüllt, und läßt jedes Polynom mindestens eine Darstellung zu, wo die Multiplikatoren von geringerem Grad in $x$ sind, so ist der Bereich ein endlicher Integritätsbereich.
