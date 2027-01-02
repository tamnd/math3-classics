---
work: noether-idealtheorie
section: 10
title: "§ 9. Ausdehnung der Untersuchung auf Moduln. Anzahlgleichheit der Komponenten bei Zerlegungen in irreduzible Moduln"
lang: deu
---

[]{#b1} []{.pb n=54}Wir zeigen jetzt, daß der Inhalt der drei ersten Paragraphen, der sich auf *irreduzible*, nicht auf primäre und Prim-Ideale bezieht, unter geringeren Voraussetzungen bestehen bleibt. Diese Paragraphen benutzen nämlich das kommutative Gesetz der Multiplikation nicht und beziehen sich nur auf die Eigenschaft der Ideale, Moduln zu sein, bleiben also erhalten für Moduln in bezug auf nicht-kommutative Bereiche, die jetzt zu definieren sind. Der Definition der Moduln ist ein *Doppelbereich $(\Sigma,T)$* zugrunde zu legen von folgenden Eigenschaften:

[]{#b2} *$\Sigma$ ist ein abstrakt-definierter nicht-kommutativer Ring*, d. h. $\Sigma$ ist ein System von Elementen $a,b,c,\ldots$, für die zwei Verknüpfungsarten definiert sind, die Ringaddition $(\#)$ und die Ringmultiplikation $(\times)$, die den in § 1 aufgestellten Gesetzen genügen, mit Ausnahme des kommutativen Gesetzes 4. der Ringmultiplikation.

[]{#b3} $T$ ist ein System von Elementen $\alpha,\beta,\gamma,\ldots$, für das in Verbindung mit $\Sigma$ ebenfalls zwei Verknüpfungen definiert sind, die *Addition*, die aus je zwei Elementen $\alpha,\beta$ eindeutig ein drittes $\alpha+\beta$ erzeugt; die *Multiplikation eines Elementes $\alpha$ aus $T$ mit einem Element $c$ aus $\Sigma$*, die eindeutig ein Element $c\cdot\alpha$ aus $T$ erzeugt[^35].

[]{#b4} Für diese Verknüpfungen gelten die folgenden Gesetze:

[]{#b5} 1. Das assoziative Gesetz der Addition: $(\alpha+\beta)+\gamma=\alpha+(\beta+\gamma)$.

[]{#b6} 2. Das kommutative Gesetz der Addition: $\alpha+\beta=\beta+\alpha$.

[]{#b7} 3. Das Gesetz der unbeschränkten und eindeutigen Subtraktion: es gibt in $T$ ein und nur ein Element $\xi$, das die Gleichung $\alpha+\xi=\beta$ befriedigt (man bezeichnet $\xi=\beta-\alpha$).

[]{#b8} 4. Das assoziative Gesetz der Multiplikation: $a\cdot(b\cdot\gamma)=(a\times b)\cdot\gamma$.

[]{#b9} 5. Das distributive Gesetz: $(a\# b)\cdot\gamma=a\cdot\gamma+b\cdot\gamma;\qquad c\cdot(\alpha+\beta)=c\cdot\alpha+c\cdot\beta.$

[]{#b10} Aus diesen Bedingungen folgt bekanntlich die Existenz des Nullelements, und die Gültigkeit des distributiven Gesetzes auch für die Verknüpfung von Subtraktion und Multiplikation:

$$
(a\mathbin{\dot{-}}b)\cdot\gamma=a\cdot\gamma-b\cdot\gamma;\qquad c\cdot(\alpha-\beta)=c\cdot\alpha-c\cdot\beta;
$$ {#f2}

[]{#b11 .cont} wo $(\dot{-})$ die Subtraktion in $\Sigma$ bedeutet. Enthält $\Sigma$ eine Einheit $\varepsilon$, so soll $\varepsilon\cdot\alpha=\alpha$ gelten für jedes Element $\alpha$ aus $T$.

[]{#b12} []{.pb n=55}Unter einem *Modul $M$* in $(\Sigma,T)$ sei ein System von Elementen aus $T$ verstanden, das den beiden Bedingungen genügt:

[]{#b13} 1. *$M$ enthält neben $\alpha$ auch $c\cdot\alpha$, wo $c$ ein beliebiges Element aus $\Sigma$ ist.*

[]{#b14} 2. *$M$ enthält neben $\alpha$ und $\beta$ auch die Differenz $\alpha-\beta$;* also neben $\alpha$ auch $n\alpha$ für jede ganze Zahl $n$[^36].

[]{#b15} Nach dieser Definition *bildet $T$ selbst einen Modul in $(\Sigma,T)$*. Fällt insbesondere der Bereich $T$ und die dort festgelegten Verknüpfungen mit dem Bereich $\Sigma$ und den dort geltenden Verknüpfungen zusammen, so geht der Modul $M$ über in ein (rechtsseitiges) Ideal $\mathfrak{M}$ in $\Sigma$. Wird $\Sigma$ noch als kommutativ angenommen, so entsteht der gewöhnliche Idealbegriff, der sich somit als Spezialfall des Modulbegriffs ergibt[^37].

[]{#b16} Für Moduln bleiben alle Definitionen des § 1 erhalten: So bedeutet $\alpha\equiv 0\,(M)$ bzw. $N\equiv 0\,(M)$, daß $\alpha$ bzw. jedes Element von $N$ Element von $M$ ist; anders ausgedrückt, $\alpha$ bzw. $N$ ist durch $M$ teilbar. $M$ wird ein echter Teiler von $N$, wenn $M$ von $N$ verschiedene Elemente enthält; aus $N\equiv 0\,(M)$, $M\equiv 0\,(N)$ folgt $M=N$. Auch die Definition des größten gemeinsamen Teilers und des kleinsten gemeinsamen Vielfachen bleibt wörtlich erhalten. Enthält der Modul $M$ insbesondere eine endliche Anzahl von Elementen $\alpha_1\ldots\alpha_\varrho$, derart, daß $M=(\alpha_1\ldots\alpha_\varrho)$, d. h. $\alpha=c_1\alpha_1+\ldots+c_\varrho\alpha_\varrho+n_1\alpha_1+\ldots+n_\varrho\alpha_\varrho$ wird für jedes $\alpha\equiv 0\,(M)$, wobei die $c_i$ Größen aus $\Sigma$, die $n_i$ ganze Zahlen sind, so heißt $M$ ein *endlicher Modul*, $\alpha_1\ldots\alpha_\varrho$ eine *Modulbasis*.

[]{#b18} Wir legen nun im folgenden, analog wie in § 1, nur *solche Bereiche $(\Sigma,T)$ zugrunde, die die Endlichkeitsbedingung erfüllen: Jeder Modul in $(\Sigma,T)$ ist ein endlicher, besitzt also eine Modulbasis.*

[]{#b19} Dann gilt für diesen Bereich $(\Sigma,T)$ Satz I von der endlichen Kette auch für Moduln, wie der dortige Beweis zeigt, und damit sind alle Voraussetzungen für die §§ 2 und 3 erfüllt. Es läßt sich Definition I und Hilfssatz I über kürzeste und reduzierte Darstellung direkt übertragen; ebenso []{.pb n=56}Satz II über die Darstellbarkeit jedes Moduls als kleinstes gemeinsames Vielfaches von endlich vielen irreduziblen Moduln, wobei Hilfssatz II zeigt, daß jede solche kürzeste Darstellung zugleich reduziert ist. Weiter bleibt Satz III erhalten, der die Reduzibilität eines Moduls durch Eigenschaften seines Komplements ausdrückt; und daraus folgt Hilfssatz III und schließlich Satz IV, der die *Anzahlgleichheit der Komponenten bei zwei verschiedenen kürzesten Darstellungen eines Moduls als kleinstes gemeinsames Vielfaches von irreduziblen Moduln* aussagt. Satz IV ergibt noch den Hilfssatz IV als Umkehrung von Hilfssatz I über reduzierte Darstellung.

[]{#b20} *Zusatz.* Dieselbe Überlegung zeigt, daß alle diese Sätze und Definitionen erhalten bleiben, wenn man für zweiseitige Bereiche $T$, d. h. solche, die sowohl rechts- wie linksseitig sind, unter Modul durchweg einen *zweiseitigen Modul* versteht, d. h. einen solchen, der neben $\alpha$ auch $c\cdot\alpha$ und $\alpha\cdot c$ enthält; neben $\alpha$ und $\beta$ auch $\alpha-\beta$.

[]{#b21} Während all diese Sätze sich nur auf den Begriff der *Teilbarkeit* und des *kleinsten gemeinsamen Vielfachen* stützen, beruhen die weiteren Eindeutigkeitssätze wesentlich auf dem *Produktbegriff* und lassen deshalb eine direkte Übertragung nicht zu. So läßt sich die Definition des primären und Prim-Ideals nicht auf Moduln übertragen, da das Produkt zweier Größen aus $T$ nicht definiert ist. Die formal mögliche Übertragung auf nicht-kommutative Ringe verliert aber ihren Sinn, da hier die Existenz des zugehörigen Primideals sich nicht beweisen läßt[^38] und auch der Beweis, daß ein irreduzibles Ideal primär ist, versagt. Diese beiden Tatsachen bilden aber die Grundlage der folgenden Eindeutigkeitssätze. — Dagegen lassen sich, wenn der nichtkommutative Ring eine Einheit besitzt, die teilerfremden und teilerfremd-irreduziblen Ideale definieren, und die zum Beweise von Satz II benutzten Überlegungen lassen erkennen, daß jedes Ideal sich als kleinstes gemeinsames Vielfaches von *endlich vielen* paarweise teilerfremden und teilerfremd-irreduziblen Idealen darstellen läßt[^39].

[]{#b22} Schließlich sei noch ein hinreichendes Kriterium dafür erwähnt, daß in $(\Sigma,T)$ die Endlichkeitsbedingung erfüllt ist: *Enthält $\Sigma$ eine Einheit []{.pb n=57}und erfüllt die Endlichkeitsbedingung, und ist $T$ selbst ein endlicher Modul in $(\Sigma,T)$, so ist jeder Modul in $(\Sigma,T)$ ein endlicher.*

[]{#b23} Aus der Existenz der Einheit in $\Sigma$ folgt nämlich für

$$
\mathfrak{M}=(f_1
\ldots f_\varrho);\qquad
f=\bar b_1f_1+\ldots+\bar b_\varrho f_\varrho+n_1f_1+\ldots+n_\varrho f_\varrho,
$$ {#f4}

[]{#b24 .cont} wo $\bar b_i$ Elemente aus $\Sigma$, $n_i$ ganze Zahlen sind, auch eine Darstellung: $f=b_1f_1+\ldots+b_\varrho f_\varrho,$ wo $b_i$ Elemente aus $\Sigma$ sind. Denn wegen $f_i=\varepsilon f_i$ wird $n_if_i=n_i\varepsilon f_i$, und da $n_i\varepsilon=(\varepsilon+\ldots+\varepsilon)$ zu $\Sigma$ gehört, wird $b_i=\bar b_i+n_i\varepsilon$ ein Element aus $\Sigma$. Die Voraussetzung über $T$ sagt nun aus, daß jedes Element $\alpha$ aus $T$ eine Darstellung zuläßt:

$$
\alpha=\bar a_1\tau_1+\ldots+\bar a_k\tau_k+n_1\tau_1+\ldots+n_k\tau_k,
$$ {#f6}

[]{#b26 .cont} und folglich:

$$
\alpha=a_1\tau_1+\ldots+a_k\tau_k,
$$ {#f7}

[]{#b27 .cont} wo die zweite Darstellung wegen $\varepsilon\tau_i=\tau_i$ sich wie oben aus der ersten ergibt.

[]{#b28} Durchlaufen nun die $\alpha$ die Elemente eines Moduls $M$ aus $(\Sigma,T)$, so durchlaufen die Koeffizienten $a_k$ von $\tau_k$ ein Ideal $\mathfrak{M}_k$ aus $\Sigma$; nach dem Obigen wird also für jedes $a_k\equiv 0\,(\mathfrak{M}_k)$ auch $a_k=b_1a_k^{(1)}+\ldots+b_\varrho a_k^{(\varrho)}.$ Bezeichnet $\alpha^{(i)}$ ein Element aus $M$, für das der Koeffizient von $\tau_k$ gleich $a_k^{(i)}$ wird, so wird $\alpha-b_1\alpha^{(1)}\ldots-b_\varrho\alpha^{(\varrho)}$ ein zu $M$ gehöriges Element, das nur von $\tau_1, \ldots,\tau_{k-1}$ abhängt. Auf die Gesamtheit dieser $\tau_k$ nicht mehr enthaltenden Elemente, die einen Modul $M'$ bilden, läßt sich das Verfahren wiederholen, so daß durch endlich oftmalige Wiederholung die *Behauptung bewiesen* ist.

[^35]: Es handelt sich also hier um eine „rechtsseitige“ Multiplikation, einen „rechtsseitigen“ Bereich $T$ und folglich um „rechtsseitige“ Moduln und Ideale. Würde man für $T$ eine linksseitige Multiplikation $\alpha\cdot c$ zugrunde legen, so käme eine entsprechende Theorie der linksseitigen Moduln und Ideale; $M$ enthält neben $\alpha$ auch $\alpha\cdot c$. Das assoziative Gesetz wäre hier von der Form $(\gamma\cdot b)\cdot a=\gamma\cdot(b\times a)$.

[^36]: Die ganzen Zahlen sind wieder als abkürzende Zeichen, nicht als Ringelemente zu betrachten.

[^37]: Das einfachste Beispiel eines Moduls bildet der Modul aus ganzzahligen Linearformen; $\Sigma$ besteht hier aus allen ganzen rationalen Zahlen, $T$ aus allen ganzzahligen Linearformen. Ein etwas allgemeinerer Modul entsteht, wenn man in $\Sigma$ und $T$ ganze algebraische Zahlen statt der ganzrationalen Zahlen nimmt, oder etwa alle geraden Zahlen. Betrachtet man statt der Linearformen jeweils den Komplex aller Koeffizienten als *ein* Element, so sind die Verknüpfungen in $\Sigma$ und $T$ tatsächlich verschiedene. Ideale in nicht-kommutativen Ringbereichen aus Polynomen bilden den Gegenstand der gemeinsamen Arbeit Noether-Schmeidler. Von Idealen in weiteren speziellen nichtkommutativen Bereichen handeln die Vorlesungen über die Zahlentheorie der Quaternionen von Hurwitz (Berlin, Springer 1919) und die dort zitierten Arbeiten von Du Pasquier.

[^38]: Es folgt nämlich aus $p_1^{\lambda_1}\equiv 0\,(\mathfrak{Q})$; $p_2^{\lambda_2}\equiv 0\,(\mathfrak{Q})$ hier nicht: $(p_1-p_2)^{\lambda_1+\lambda_2}\equiv 0\,(\mathfrak{Q})$ und ebenso folgt aus $(a\cdot b)^\lambda\equiv 0\,(\mathfrak{Q})$ nicht: $a^\lambda\cdot b^\lambda\equiv 0\,(\mathfrak{Q})$. Dadurch läßt sich also $\mathfrak{P}$ weder als Ideal nachweisen, noch kommt ihm die Eigenschaft der Primideale zu. — Für zweiseitige Ideale läßt $\mathfrak{P}$ sich zwar als Ideal, nicht aber als Primideal nachweisen.

[^39]: Für spezielle, „vollständig reduzible“ Ideale lassen sich auch hier Eindeutigkeitssätze aufstellen; vgl. gemeinsame Arbeit Noether-Schmeidler.
