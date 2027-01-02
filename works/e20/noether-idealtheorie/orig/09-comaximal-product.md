---
work: noether-idealtheorie
section: 9
title: "§ 8. Eindeutige Darstellung eines Ideals als Produkt von teilerfremd-irreduziblen Idealen"
lang: deu
---

[]{#b1} Besitzt der zugrunde gelegte Ringbereich $\Sigma$ eine Einheit, d. h. ein Element $\varepsilon$, derart, daß $\varepsilon\cdot a=a$ wird für jedes Element aus $\Sigma$[^32], so lassen sich die teilerfremden Ideale definieren durch

[]{#b2} *Definition VIII. Zwei Ideale $\mathfrak{R}$ und $\mathfrak{S}$ heißen teilerfremd, wenn ihr größter gemeinsamer Teiler gleich dem aus allen Elementen von $\Sigma$ bestehenden Einheitsideal $\mathfrak{O}=(\varepsilon)$ ist. Ein Ideal heißt teilerfremd-irreduzibel, wenn es sich nicht als kleinstes gemeinsames Vielfaches von paarweise teilerfremden Idealen darstellen läßt.*

[]{#b3} Es sei bemerkt, daß zwei teilerfremde Ideale immer gegenseitig relativprim sind. Nach Definition gibt es nämlich zwei Elemente: $r\equiv0(\mathfrak{R})$, $s\equiv0(\mathfrak{S})$ derart, daß $\varepsilon=r+s$ wird. Aus $\mathfrak{T}\cdot\mathfrak{R}\equiv0(\mathfrak{S})$ folgt aber: $\mathfrak{T}\cdot r\equiv0(\mathfrak{S})$, also $\mathfrak{T}\cdot\varepsilon=\mathfrak{T}\equiv0(\mathfrak{S})$; und entsprechend kommt aus $\bar{\mathfrak{T}}\cdot\mathfrak{S}\equiv0(\mathfrak{R})$ auch $\bar{\mathfrak{T}}\equiv0(\mathfrak{R})$[^33]. Aus Hilfssatz V folgt also, daß jede Darstellung durch paarweise teilerfremde Ideale zugleich *reduziert* ist.

[]{#b4} Dem Eindeutigkeitsbeweise liegt zugrunde der Satz X entsprechende

[]{#b5} *Satz XIV. Ist $\mathfrak{R}$ teilerfremd zu jedem der Ideale $\mathfrak{S}_1 \ldots\mathfrak{S}_\lambda$, so ist $\mathfrak{R}$ auch teilerfremd zu $\mathfrak{S}=[\mathfrak{S}_1\ldots\mathfrak{S}_\lambda]$. Umgekehrt folgt aus der Teilerfremdheit von $\mathfrak{R}$ und $\mathfrak{S}$ auch die von $\mathfrak{R}$ mit jedem $\mathfrak{S}_j$. Ist $\mathfrak{R}=[\mathfrak{R}_1\ldots\mathfrak{R}_\mu]$ und jedes $\mathfrak{R}_i$ teilerfremd zu jedem $\mathfrak{S}_j$, so sind $\mathfrak{R}$ und $\mathfrak{S}$ teilerfremd; auch hier gilt die Umkehrung.*

[]{#b6} Ist nämlich $\mathfrak{R}$ teilerfremd zu jedem $\mathfrak{S}_j$, so existieren Elemente $s_j$, derart, daß

$$
s_j\equiv0(\mathfrak{S}_j);
\qquad
s_j\equiv\varepsilon(\mathfrak{R})
$$ {#f1}

[]{#b7 .cont} []{.pb n=52}wird. Folglich wird

$$
s_1\cdot s_2\ldots s_\lambda\equiv0(\mathfrak{S});
\qquad
s_1\cdot s_2\ldots s_\lambda\equiv\varepsilon(\mathfrak{R}),
\qquad
(\mathfrak{R},\mathfrak{S})=(\varepsilon).
$$ {#f2}

[]{#b8 .cont} Da aber $(\mathfrak{R},\mathfrak{S})$ durch jedes $(\mathfrak{R},\mathfrak{S}_j)$ teilbar ist, gilt auch die Umkehrung. Die mehrfache Anwendung des Schlusses ergibt den zweiten Teil der Behauptung. Ist nämlich $\mathfrak{R}_i$ für festes $i$ teilerfremd zu $\mathfrak{S}_1\ldots\mathfrak{S}_\lambda$, so wird $\mathfrak{R}_i$ teilerfremd zu $\mathfrak{S}$. Gilt dies für jedes $i$, so wird, da der Begriff der Teilerfremdheit ein gegenseitiger ist, $\mathfrak{S}$ teilerfremd zu $\mathfrak{R}$. Umgekehrt folgt aus der Teilerfremdheit von $\mathfrak{R}$ und $\mathfrak{S}$ die Teilerfremdheit von $\mathfrak{S}$ zu $\mathfrak{R}_i$, und folglich von $\mathfrak{R}_i$ zu $\mathfrak{S}_j$.

[]{#b9} Der Beweis für Existenz und Eindeutigkeit[^34] der Zerlegung in teilerfremd-irreduzible Ideale kommt, wie der entsprechende Beweis bei den relativprimen Idealen, auf eine *eindeutige* Gruppeneinteilung heraus. Da aber die relativprim-irreduziblen Ideale $\mathfrak{R}_1\ldots\mathfrak{R}_\sigma$ von $\mathfrak{M}$ nach Satz XII *eindeutig* definiert sind, ist hier ein Zurückgehen auf die zugehörigen Primideale unnötig.

[]{#b10} Wir fassen die eindeutig definierten relativprim-irreduziblen Ideale $\mathfrak{R}_1\ldots\mathfrak{R}_\sigma$ von $\mathfrak{M}$ derart in Gruppen zusammen, daß *jedes Ideal einer Gruppe teilerfremd zu jedem Ideal einer davon verschiedenen Gruppe wird, während die einzelne Gruppe sich nicht in zwei Teilgruppen spalten läßt, derart daß jedes Ideal einer Teilgruppe teilerfremd zu jedem Ideal der andern Teilgruppe wird.* Eine solche Gruppeneinteilung ergibt sich wie folgt: Nach Definition muß die einzelne Gruppe $G$ neben jedem Ideal $\mathfrak{R}$ auch alle zu $\mathfrak{R}$ nicht teilerfremden Ideale enthalten. Seien diese etwa gegeben durch $\mathfrak{R}_{i_1}$; zu diesen seien $\mathfrak{R}_{i_1i_2}$ nicht teilerfremd; sei allgemein $\mathfrak{R}_{i_1\ldots i_\lambda}$ nicht teilerfremd zu $\mathfrak{R}_{i_1\ldots i_{\lambda-1}}$. Da es sich im ganzen nur um endlich viele Ideale handelt, muß das Verfahren nach endlich vielen Schritten abbrechen, d. h. keine von allen vorangehenden verschiedenen Ideale liefern; der so gewonnene Inbegriff von Idealen bildet eine Gruppe $G$ von den gewünschten Eigenschaften. Denn alle nicht in $G$ enthaltenen Ideale sind nach Konstruktion von $G$ teilerfremd zu allen in $G$ enthaltenen. Liegt ferner eine Einteilung in zwei Teilgruppen $G^{(1)}$ und $G^{(2)}$ vor; und sei etwa $\mathfrak{R}_{i_1\ldots i_\lambda}$ Element von $G^{(1)}$. Da die Eigenschaft der Teilerfremdheit eine gegenseitige ist, muß $G^{(1)}$ dann auch $\mathfrak{R}_{i_1\ldots i_{\lambda-1}}, \ldots\mathfrak{R}_{i_1}$, also auch $\mathfrak{R}$ und folglich die ganze Gruppe $G$ enthalten, womit die Irreduzibilität bewiesen ist. Verfährt man mit den nicht in $G$ enthaltenen Gruppen []{.pb n=53}entsprechend, so kommt somit eine Gruppeneinteilung $G_1\ldots G_\tau$ aller $\mathfrak{R}$. Diese Gruppeneinteilung ist *eindeutig*; denn sei $G'_1\ldots G'_{\tau'}$ eine zweite Einteilung und $\mathfrak{R}_{i_1\ldots i_\lambda}$ ein Element von $G'_i$. Dann enthält $G'_i$ auch $\mathfrak{R}$ und folglich $G_1$ und kann wegen der Irreduzibilitätsbedingung keine von $G_1$ verschiedenen Elemente enthalten; es wird $G'_i$ gleich $G_1$.

[]{#b12} Es sei jetzt $\mathfrak{T}_i$ das kleinste gemeinsame Vielfache der in einer Gruppe $G_i$ vereinigten Ideale $\mathfrak{R}$. Wir zeigen, daß $\mathfrak{M}=[\mathfrak{T}_1\ldots\mathfrak{T}_\tau]$ *eine Darstellung von $\mathfrak{M}$ durch teilerfremd-irreduzible Ideale wird.* Vorerst zeigt die Auflösung der $\mathfrak{T}$ in die $\mathfrak{R}$, daß $[\mathfrak{T}_1\ldots\mathfrak{T}_\tau]$ wirklich $\mathfrak{M}$ darstellt. Nach Satz XIV sind ferner die $\mathfrak{T}$ paarweise teilerfremd, und jedes $\mathfrak{T}$ ist teilerfremd-irreduzibel. Damit ist also die *Existenz* einer solchen Darstellung bewiesen.

[]{#b14} Zum Eindeutigkeitsbeweis sei $\mathfrak{M}=[\bar{\mathfrak{T}}_1\ldots\bar{\mathfrak{T}}_{\bar\tau}]$ eine zweite derartige Darstellung. Löst man die $\bar{\mathfrak{T}}$ in ihre relativprim-irreduziblen Ideale $\mathfrak{R}$ auf, so sind die bei verschiedenen $\bar{\mathfrak{T}}$ auftretenden $\mathfrak{R}$ nach Satz XIV zueinander teilerfremd, also auch gegenseitig relativprim; sie stimmen also mit den eindeutig definierten relativprim-irreduziblen Idealen $\mathfrak{R}$ von $\mathfrak{M}$ überein. Die $\bar{\mathfrak{T}}_i$ erzeugen ferner nach Satz XIV eine Gruppeneinteilung $G'_i$ der $\mathfrak{R}$ mit den angegebenen Eigenschaften. Da aber diese Gruppeneinteilung *eindeutig* ist und jedes $\bar{\mathfrak{T}}_i$ durch die Gruppe $G'_i=G_i$ *eindeutig* bestimmt ist, wird $\bar{\mathfrak{T}}_i=\mathfrak{T}_i$, womit die *Eindeutigkeit bewiesen* ist.

[]{#b15} Für paarweise teilerfremde Ideale wird ferner das *kleinste gemeinsame Vielfache gleich dem Produkt.*

[]{#b15a} Denn nach Satz XIV ist für $\mathfrak{M}=[\mathfrak{T}_1\ldots\mathfrak{T}_\tau]$ auch das Komplement $\mathfrak{L}_i$ teilerfremd zu $\mathfrak{T}_i$; es gibt also Elemente

$$
t_i\equiv0(\mathfrak{T}_i);
\qquad
l_i\equiv0(\mathfrak{L}_i);
\qquad
\varepsilon=t_i+l_i.
$$ {#f4}

[]{#b16 .cont} Aus $f\equiv0(\mathfrak{T}_i)$; $f\equiv0(\mathfrak{L}_i)$ folgt also wegen

$$
f=f\varepsilon=ft_i+fl_i
\quad\text{auch}\quad
f\equiv0(\mathfrak{L}_i\cdot\mathfrak{T}_i).
$$ {#f5}

[]{#b17 .cont} Da umgekehrt $\mathfrak{L}_i\cdot\mathfrak{T}_i$ durch $[\mathfrak{L}_i,\mathfrak{T}_i]$ teilbar, kommt $[\mathfrak{L}_i,\mathfrak{T}_i]=\mathfrak{L}_i\cdot\mathfrak{T}_i$; und durch Fortsetzung des Verfahrens auf $\mathfrak{L}_i$ schließlich:

$$
\mathfrak{M}=[\mathfrak{T}_1\ldots\mathfrak{T}_\tau]
=\mathfrak{T}_1\cdot\mathfrak{T}_2\cdot\ldots\cdot\mathfrak{T}_\tau.
$$ {#f6}

[]{#b18 .cont} Damit ist bewiesen:

[]{#b19} *Satz XV. Jedes Ideal läßt sich eindeutig darstellen als Produkt von endlich vielen paarweise teilerfremden und teilerfremd-irreduziblen Idealen.*

[^32]: $\Sigma$ kann bekanntlich wegen der Kommutativität der Multiplikation nicht mehr als *eine* Einheit besitzen, denn für irgend zwei Einheiten, $\varepsilon_1$ und $\varepsilon_2$, gilt: $\varepsilon_1\varepsilon_2=\varepsilon_2=\varepsilon_1$.

[^33]: Die Umkehrung gilt dagegen nicht; z. B. sind die Ideale $\mathfrak{R}=(x)$, $\mathfrak{S}=(y)$ gegenseitig relativprim, aber nicht teilerfremd.

[^34]: Die Existenz der Zerlegung läßt sich wieder in Analogie zu § 2 direkt beweisen; auch der Eindeutigkeitsbeweis läßt sich direkt führen (vgl. das in der Einleitung über Schmeidler und Noether-Schmeidler Gesagte). Der hier gegebene Beweis gibt zugleich Einblick in die Struktur der teilerfremd-irreduziblen Ideale.
