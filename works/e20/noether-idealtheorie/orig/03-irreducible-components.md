---
work: noether-idealtheorie
section: 3
title: "§ 2. Darstellung eines Ideals als kleinstes gemeinsames Vielfaches von endlich vielen irreduziblen Idealen"
lang: deu
---

[]{#b1} Das *kleinste gemeinsame Vielfache* $[\mathfrak{B}_1,\mathfrak{B}_2,\ldots,\mathfrak{B}_k]$ der Ideale $\mathfrak{B}_1,\mathfrak{B}_2,\ldots,\mathfrak{B}_k$ sei wie üblich definiert als Gesamtheit der Elemente, die sowohl durch $\mathfrak{B}_1$, wie durch $\mathfrak{B}_2$, $\ldots$ wie durch $\mathfrak{B}_k$ teilbar sind; in Zeichen:

$$
\text{aus } f\equiv0(\mathfrak{B}_i),\quad (i=1,2,\ldots,k),
\quad\text{folgt: }\quad
f\equiv0([\mathfrak{B}_1,\mathfrak{B}_2,\ldots,\mathfrak{B}_k])
$$ {#f1}

[]{#b2 .cont} und umgekehrt. Das kleinste gemeinsame Vielfache wird wieder ein Ideal; die Ideale $\mathfrak{B}_i$ bezeichnen wir auch als *Komponenten der Zerlegung*.

[]{#b3} *Definition I. Eine Darstellung $\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]$ heißt reduzierte Darstellung, wenn kein $\mathfrak{B}_i$ im kleinsten gemeinsamen Vielfachen $\mathfrak{A}_i$ der übrigen Ideale aufgeht, und wenn kein $\mathfrak{B}_i$ sich durch einen echten Teiler ersetzen läßt[^10]. Sind die Bedingungen nur für das Ideal $\mathfrak{B}_i$ erfüllt, so []{.pb n=32}heißt die Darstellung reduziert in bezug auf $\mathfrak{B}_i$. Das kleinste gemeinsame Vielfache $\mathfrak{A}_i=[\mathfrak{B}_1,\ldots,\mathfrak{B}_{i-1},\mathfrak{B}_{i+1},\ldots,\mathfrak{B}_k]$ wird als Komplement von $\mathfrak{B}_i$ bezeichnet. Darstellungen, bei denen nur die erste Bedingung erfüllt ist, heißen kürzeste Darstellungen.*

[]{#b4} Es genügt nun, sich bei der Darstellung eines Ideals als kleinstes gemeinsames Vielfaches auf reduzierte Darstellungen zu beschränken, nach

[]{#b5} *Hilfssatz I. Jede Darstellung eines Ideals als kleinstes gemeinsames Vielfaches von endlich vielen Idealen läßt sich auf mindestens eine Art durch eine reduzierte Darstellung ersetzen; eine solche Darstellung läßt sich insbesondere erreichen durch sukzessive Zerlegung.*

[]{#b6} Sei nämlich $\mathfrak{M}=[\mathfrak{B}_1^*\ldots\mathfrak{B}_l^*]$ eine beliebige Darstellung von $\mathfrak{M}$, so lassen wir der Reihe nach diejenigen $\mathfrak{B}_i^*$ fort, die im kleinsten gemeinsamen Vielfachen der stehen gelassenen aufgehen. Da die übrigen Ideale noch $\mathfrak{M}$ ergeben, ist in der so entstehenden Darstellung:

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]=[\mathfrak{A}_i,\mathfrak{B}_i]
$$ {#f2}

[]{#b7 .cont} dann die erste Bedingung erfüllt, sie ist also eine kürzeste Darstellung; und diese Bedingung bleibt erfüllt, wenn man irgendein $\mathfrak{B}_i$ durch einen echten Teiler ersetzt. Die zweite Bedingung aber ist nach dem Satz von der endlichen Kette (Satz I) stets erfüllbar. Denn sei gesetzt:

$$
\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{B}_i]=[\mathfrak{A}_i,\mathfrak{B}_i^{(1)}]
=\ldots=[\mathfrak{A}_i,\mathfrak{B}_i^{(\nu)}],\ldots,
$$ {#f3}

[]{#b8 .cont} wo jedes $\mathfrak{B}_i^{(\nu)}$ ein echter Teiler des unmittelbar vorangehenden ist, so muß nach diesem Satz die Kette $\mathfrak{B}_i,\mathfrak{B}_i^{(1)},\ldots,\mathfrak{B}_i^{(\nu)},\ldots$ im Endlichen abbrechen; in der Darstellung: $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{B}_i^{(n)}]$ läßt sich also $\mathfrak{B}_i^{(n)}$ durch seinen echten Teiler ersetzen; und dies gilt a fortiori, wenn man $\mathfrak{A}_i$ durch einen echten Teiler ersetzt. Wendet man also das Verfahren der Reihe nach auf jedes $\mathfrak{B}_i$ an, indem man jeweils das Komplement mit den schon reduzierten $\mathfrak{B}$ bildet, so entsteht eine reduzierte Darstellung[^11].

[]{#b9} Um eine solche Darstellung sukzessiv zu gewinnen, ist zu zeigen, daß aus den einzelnen reduzierten Darstellungen:

$$
\mathfrak{M}=[\mathfrak{B}_1,\mathfrak{C}_1],\quad
\mathfrak{C}_1=[\mathfrak{B}_2,\mathfrak{C}_2],\quad\ldots,\quad
\mathfrak{C}_{l-1}=[\mathfrak{B}_l,\mathfrak{C}_l]
$$ {#f4}

[]{#b10 .cont} folgt, daß auch die daraus entstehende Darstellung: $\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_l\mathfrak{C}_l]$ []{.pb n=33}reduziert ist. Dazu genügt es zu zeigen, daß mit den reduzierten Darstellungen:

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_\varrho\mathfrak{C}];\qquad
\mathfrak{C}=[\mathfrak{C}_1,\mathfrak{C}_2]\quad\text{auch}\quad
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_\varrho\mathfrak{C}_1\mathfrak{C}_2]
$$ {#f5}

[]{#b11 .cont} reduziert ist. In der Tat geht hier nach Voraussetzung kein $\mathfrak{B}$ in seinem Komplement auf; wäre dies für ein $\mathfrak{C}_i$ der Fall, so wäre gegen die Voraussetzung in der ersten Darstellung $\mathfrak{C}$ durch einen echten Teiler ersetzbar, da wegen der zweiten reduzierten Darstellung $\mathfrak{C}_1$ und $\mathfrak{C}_2$ echte Teiler von $\mathfrak{C}$ sind; die Darstellung wird also eine kürzeste. Ferner läßt sich nach Voraussetzung kein $\mathfrak{B}$ durch einen echten Teiler ersetzen; wäre dies für ein $\mathfrak{C}_i$ der Fall, so entspräche dies gegen Voraussetzung dem Ersetzen von $\mathfrak{C}$ durch einen echten Teiler, da die Darstellung für $\mathfrak{C}$ reduziert ist. Somit ist der *Hilfssatz bewiesen*.

[]{#b12} *Definition II. Ein Ideal $\mathfrak{M}$ heißt reduzibel, wenn es als kleinstes gemeinsames Vielfaches von zwei echten Teilern darstellbar ist; im entgegengesetzten Fall heißt $\mathfrak{M}$ irreduzibel.*

[]{#b13} Wir beweisen jetzt vermöge des Satzes I von der endlichen Kette unter Benutzung der reduzierten Darstellung

[]{#b14} *Satz II. Jedes Ideal ist darstellbar als kleinstes gemeinsames Vielfaches von endlich vielen irreduziblen Idealen*[^12].

[]{#b15} Es ist nämlich ein beliebiges Ideal $\mathfrak{M}$ entweder irreduzibel; dann ist $\mathfrak{M}=[\mathfrak{M}]$ eine Darstellung, wie Satz II verlangt; oder aber es wird $\mathfrak{M}=[\mathfrak{B}_1,\mathfrak{C}_1]$, wo $\mathfrak{B}_1,\mathfrak{C}_1$ echte Teiler von $\mathfrak{M}$ sind, und wo die Darstellung nach Hilfssatz I als reduziert angenommen werden kann. Für $\mathfrak{C}_1$ gilt die gleiche Alternative; entweder es ist irreduzibel oder es gibt eine reduzierte Darstellung: $\mathfrak{C}_1=[\mathfrak{B}_2,\mathfrak{C}_2]$.

[]{#b16} So fortfahrend erhält man die Reihe reduzierter Darstellungen:

$$
\begin{aligned}
\mathfrak{M}&=[\mathfrak{B}_1,\mathfrak{C}_1];\qquad
\mathfrak{C}_1=[\mathfrak{B}_2,\mathfrak{C}_2];\quad\ldots,\\
\mathfrak{C}_{\nu-1}&=[\mathfrak{B}_\nu,\mathfrak{C}_\nu];\quad\ldots.
\end{aligned} \tag{1}
$$ {#f6}

[]{#b17} In der Kette $\mathfrak{C}_1,\mathfrak{C}_2,\ldots,\mathfrak{C}_\nu,\ldots$ ist also jeweils $\mathfrak{C}_i$ ein echter Teiler des unmittelbar vorangehenden, und folglich bricht die Kette im Endlichen ab; es gibt einen Index $n$, so daß $\mathfrak{C}_n$ irreduzibel wird. Nach Hilfssatz I ist ferner die Darstellung: $\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_n\mathfrak{C}_n]$ reduziert; $\mathfrak{C}_n$ kann also nicht in seinem Komplement $\mathfrak{A}_n$ aufgehen, und in der Darstellung: $\mathfrak{M}=[\mathfrak{A}_n,\mathfrak{C}_n]$ ist $\mathfrak{C}_n$ durch keinen echten Teiler ersetzbar. Ersetzt man []{.pb n=34}nötigenfalls $\mathfrak{A}_n$ durch einen echten Teiler[^13], so daß die Darstellung reduziert wird, so ist damit gezeigt, daß jedes *reduzible Ideal eine reduzierte Darstellung als kleinstes gemeinsames Vielfaches eines irreduziblen und eines dazu komplementären Ideals zuläßt*. In der Reihe (1) können also ohne Beschränkung der Allgemeinheit alle $\mathfrak{B}_i$ als irreduzibel angenommen werden; die Wiederholung der obigen Schlußweise ergibt die Existenz eines irreduziblen $\mathfrak{C}_n$, womit *Satz* II *bewiesen ist*.

[^10]: Ein Beispiel einer nicht reduzierten Darstellung ist: $(x^2,xy)=[(x),(x^2,xy,y^\lambda)]$ für jeden Exponenten $\lambda\geqq2$; die $\lambda=1$ entsprechende Darstellung $[(x),(x^2,y)]$ ist eine zugehörige reduzierte. (Diese Darstellung gab mir der im Krieg gefallene K. Hentzelt als einfachstes Beispiel einer nicht eindeutigen Zerlegung in primäre Ideale an.)

[^11]: Daß eine solche durch die gegebene Darstellung nicht eindeutig definiert ist, zeigt das vorige Beispiel. Für $(x^2,xy)=[(x),(x^2,xy,y^\lambda)]$, wo $\lambda\geqq2$, ist neben $[(x),(x^2,y)]$ auch $[(x),(x^2,\mu x+y)]$ für beliebiges $\mu$ eine reduzierte Darstellung.

[^12]: Daß eine solche Darstellung im allgemeinen nicht eindeutig ist, zeigt das vorige Beispiel: $(x^2,xy)=[(x),(x^2,\mu x+y)]$. Die beiden Komponenten sind bei beliebigem $\mu$ irreduzibel. Alle Teiler von $(x)$ sind nämlich von der Form $(x,g(y))$, wo $g(y)$ ein Polynom in $y$ bedeutet; also hat auch das kleinste gemeinsame Vielfache von zweien diese Form, wird also ein echter Teiler von $(x)$; $(x^2,\mu x+y)$ besitzt nur den *einen* Teiler $(x,y)$, ist also notwendigerweise ebenfalls irreduzibel.

[^13]: Tatsächlich ist die Darstellung auch in bezug auf $\mathfrak{A}_n$ reduziert, wie in § 3 (Hilfssatz IV) als Umkehrung von Hilfssatz I gezeigt werden wird.
