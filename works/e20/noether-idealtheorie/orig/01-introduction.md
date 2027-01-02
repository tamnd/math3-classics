---
work: noether-idealtheorie
section: 1
title: "Einleitung"
lang: deu
---

[]{#b1 .center} []{.pb n=24}Von Emmy Noether in Göttingen.

## Inhaltsverzeichnis. {#h1}

[]{#v1}
Einleitung.
§ 1. Ringbereich, Ideal, Endlichkeitsbedingung.
§ 2. Darstellung eines Ideals als kleinstes gemeinsames Vielfaches von endlich vielen irreduziblen Idealen.
§ 3. Anzahlgleichheit der Komponenten bei zwei verschiedenen Zerlegungen in irreduzible Ideale.
§ 4. Primäre Ideale. Eindeutigkeit der zugehörigen Primideale bei zwei verschiedenen Zerlegungen in irreduzible Ideale.
§ 5. Darstellung eines Ideals als kleinstes gemeinsames Vielfaches von größten primären Idealen. Eindeutigkeit der zugehörigen Primideale.
§ 6. Eindeutige Darstellung eines Ideals als kleinstes gemeinsames Vielfaches von relativprim-irreduziblen Idealen.
§ 7. Eindeutigkeit der isolierten Ideale.
§ 8. Eindeutige Darstellung eines Ideals als Produkt von teilerfremd-irreduziblen Idealen.
§ 9. Ausdehnung der Untersuchung auf Moduln. Anzahlgleichheit der Komponenten bei Zerlegungen in irreduzible Moduln.
§ 10. Spezialfall des Polynombereiches.
§ 11. Beispiele aus der Zahlentheorie und der Theorie der Differentialausdrücke.
§ 12. Beispiel aus der Elementarteilertheorie.

[]{.pb n=25}

## Einleitung. {#h2}

[]{#b2} Den Inhalt der vorliegenden Arbeit bildet die *Übertragung der Zerlegungssätze der ganzen rationalen Zahlen, bzw. der Ideale in algebraischen Zahlkörpern, auf Ideale in beliebigen Integritäts-, allgemeiner Ringbereichen*. Zum Verständnis dieser Übertragung seien vorerst für die ganzen rationalen Zahlen die Zerlegungssätze etwas abweichend von der üblichen Formulierung angegeben.

[]{#b3} Faßt man in

$$
a=p_1^{\varrho_1}p_2^{\varrho_2}\ldots p_\sigma^{\varrho_\sigma}=q_1q_2\ldots q_\sigma
$$ {#f1}

[]{#b4 .cont} die Primzahlpotenzen $q_i$ als Komponenten der Zerlegung auf, so kommen diesen Komponenten die folgenden charakteristischen Eigenschaften zu:

[]{#b5} 1. Sie sind *paarweise teilerfremd*; aber kein $q$ ist als Produkt paarweise teilerfremder Zahlen darstellbar, also besteht in diesem Sinne Irreduzibilität. Aus der paarweisen Teilerfremdheit folgt noch, daß das Produkt $q_1\ldots q_\sigma$ gleich dem kleinsten gemeinsamen Vielfachen $[q_1\ldots q_\sigma]$ wird.

[]{#b6} 2. Je zwei der Komponenten, $q_i$ und $q_k$, sind *relativprim*; d. h. ist $b\cdot q_i$ durch $q_k$ teilbar, so ist $b$ durch $q_k$ teilbar. Auch in diesem Sinne besteht Irreduzibilität.

[]{#b7} 3. Jedes $q$ ist *primär*; d. h. ist ein Produkt $b\cdot c$ durch $q$ teilbar, aber $b$ nicht teilbar, so ist eine Potenz[^1] von $c$ teilbar. Die Darstellung ist ferner eine solche durch *größte primäre Komponenten*, da das Produkt zweier verschiedener $q$ nicht mehr primär ist. Auch in bezug auf die Zerlegung in größte primäre Komponenten sind die $q$ irreduzibel.

[]{#b8} 4. Jedes $q$ ist *irreduzibel* in dem Sinne, daß es sich nicht als kleinstes gemeinsames Vielfaches von zwei echten Teilern darstellen läßt.

[]{#b9} Der Zusammenhang dieser primären Zahlen $q$ mit den Primzahlen $p$ besteht darin, daß es zu jedem $q$ ein und (vom Vorzeichen abgesehen) nur ein $p$ gibt, das Teiler von $q$ ist und von dem eine Potenz durch $q$ teilbar ist: die zugehörige Primzahl. Ist $p^\varrho$ die niedrigste derartige Potenz — $\varrho$ der Exponent von $q$ —, so wird hier insbesondere $p^\varrho$ gleich $q$. Der *Eindeutigkeitssatz* läßt sich nun so aussprechen:

[]{#b10} *Bei zwei verschiedenen Zerlegungen einer ganzen rationalen Zahl in die irreduziblen, größten primären Komponenten $q$ stimmen die Anzahl der Komponenten, die zugehörigen Primzahlen (bis auf das Vorzeichen) und die Exponenten überein. Wegen $p^\varrho=q$ folgt hieraus auch das Übereinstimmen der $q$ selbst (bis auf das Vorzeichen).*

[]{#b11} []{.pb n=26}Die durch das Vorzeichen gegebene Unbestimmtheit wird bekanntlich aufgehoben, wenn man statt der Zahlen die aus ihnen abgeleiteten Ideale (alle durch $a$ teilbaren Zahlen) betrachtet; dann gilt die Formulierung genau so für die eindeutige Zerlegung der Ideale der (endlichen) algebraischen Zahlkörper in Primidealpotenzen.

[]{#b12} Im folgenden wird nun (§ 1) ein allgemeiner Ringbereich zugrunde gelegt, der nur der *Endlichkeitsbedingung* genügen muß, daß jedes Ideal des Bereichs eine endliche Idealbasis besitzt. Ohne eine solche Endlichkeitsbedingung brauchten nämlich keine irreduziblen und Prim-Ideale zu existieren, wie der Bereich *aller* ganzen algebraischen Zahlen zeigt, in dem es keine Zerlegung in Primideale gibt.

[]{#b13} Es zeigt sich, daß — entsprechend den vier charakteristischen Eigenschaften der Komponenten $q$ — im allgemeinen *vier getrennte Zerlegungen existieren, die jeweils durch Unterspaltung auseinander hervorgehen*. Dabei handelt es sich bei der Zerlegung in teilerfremd-irreduzible Ideale um eine Produktdarstellung, bei den übrigen drei Zerlegungen um eine reduzierte (§ 2) Darstellung als kleinstes gemeinsames Vielfaches. Auch der Zusammenhang zwischen primärem Ideal — auch die irreduziblen Ideale sind primär — und zugehörigem Primideal bleibt erhalten: Zu jedem primären Ideal $\mathfrak{Q}$ ist eindeutig ein zugehöriges Primideal $\mathfrak{P}$ bestimmt, das Teiler von $\mathfrak{Q}$ ist, und von dem eine Potenz durch $\mathfrak{Q}$ teilbar wird. Ist $\mathfrak{P}^\varrho$ die niedrigste derartige Potenz — $\varrho$ der Exponent von $\mathfrak{Q}$ —, so braucht aber hier $\mathfrak{P}^\varrho$ nicht mit $\mathfrak{Q}$ übereinzustimmen. Der *Eindeutigkeitssatz* spricht sich nun so aus:

[]{#b14} *Die Zerlegungen 1 und 2 sind eindeutig; bei zwei verschiedenen Zerlegungen 3 oder 4 stimmen die Anzahl der Komponenten und die zugehörigen Primideale überein*[^2]*; die unter den Komponenten auftretenden isolierten Ideale (§ 7) sind eindeutig bestimmt.*

[]{#b15} Zum Beweise der Zerlegungssätze wird aus der Endlichkeitsbedingung der zuerst von Dedekind für endliche Zahlenmoduln ausgesprochene „Satz von der endlichen Kette“ gefolgert und daraus die Darstellung 4 eines jeden Ideals als kleinstes gemeinsames Vielfaches von endlich vielen irreduziblen Idealen abgeleitet. Durch Umformung des Begriffs der Reduzibilität einer Komponente ergibt sich daraus der grundlegende *Eindeutigkeitssatz für die Zerlegung 4 in irreduzible Ideale*. Durch Zusammenfassen von je endlich vielen Komponenten wird zu den übrigen Zerlegungen aufgestiegen, deren Eindeutigkeitssätze sich als Folge von Eindeutigkeitssatz 4 ergeben.

[]{#b16} []{.pb n=27}Schließlich wird gezeigt (§ 9), daß die Darstellung durch endlich viele *irreduzible* Komponenten auch unter geringeren Voraussetzungen statthat; die Kommutativität des Ringbereiches ist nicht erforderlich, und es genügt, an Stelle eines Ideals einen Modul in bezug auf den Bereich zu betrachten. In diesem allgemeineren Fall gilt noch die *Anzahlgleichheit der Komponenten* bei zwei verschiedenen Zerlegungen, während die Begriffe prim und primär an Kommutativität und Idealbegriff gebunden sind; dagegen bleibt der Begriff teilerfremd bei Idealen in nichtkommutativen Bereichen erhalten.

[]{#b17} Der einfachste Ringbereich, für den tatsächlich die vier getrennten Zerlegungen auftreten, ist der Bereich aller Polynome von $n$ Variablen mit beliebigen komplexen Koeffizienten. Die einzelnen Zerlegungen lassen sich hier irrational durch das Verhalten der algebraischen Gebilde deuten, und der Eindeutigkeitssatz für die zugehörigen Primideale entspricht dem Fundamentalsatz der Eliminationstheorie von der eindeutigen Zerlegbarkeit der algebraischen Gebilde in irreduzible. Weitere Beispiele sind gegeben durch alle endlichen Integritätsbereiche aus Polynomen (§ 10). Aber auch der einfache Bereich aller geraden Zahlen, allgemeiner aller durch eine feste Zahl teilbaren Zahlen, bietet schon ein Beispiel von teilweise getrennten Zerlegungen (§ 11). Ein Beispiel der Idealtheorie in nichtkommutativen Bereichen liefert die Elementarteilertheorie (§ 12), wo eindeutige Zerlegung in irreduzible Ideale, bzw. Klassen besteht. Diese irreduziblen Klassen charakterisieren vollständig die irreduziblen Bestandteile der Elementarteiler, können vielleicht für Bereiche, wo die gewöhnliche Elementarteilertheorie versagt, als deren Äquivalent angesehen werden.

[]{#b18} Über die vorhandene Literatur ist das Folgende zu bemerken: Die Zerlegung in *größte primäre Ideale* ist für den Polynombereich mit beliebigen komplexen bzw. ganzzahligen Koeffizienten von Lasker gegeben, von Macaulay in einzelnen Punkten weitergeführt[^3]. Beide stützen sich auf die Eliminationstheorie, benutzen also die Tatsache, daß ein Polynom sich eindeutig als Produkt von irreduziblen Polynomen darstellen läßt. Tatsächlich sind die Zerlegungssätze für Ideale von dieser Voraussetzung unabhängig, wie die Idealtheorie in algebraischen Zahlkörpern vermuten läßt und wie die vorliegende Arbeit zeigt. Auch das primäre Ideal ist bei Lasker und Macaulay unter Zugrundelegung von Begriffen aus der Eliminationstheorie definiert.

[]{#b19} Die Zerlegung in *irreduzible* Ideale und die in *relativprim-irreduzible* []{.pb n=28}scheint in der Literatur auch für den Polynombereich nicht bemerkt; nur bei Macaulay findet sich eine Bemerkung über die Eindeutigkeit der isolierten primären Ideale.

[]{#b20} Die Zerlegung in *teilerfremd-irreduzible* Ideale ist für den Polynombereich von Schmeidler[^4] gegeben, unter Benutzung der Eliminationstheorie für den Endlichkeitsnachweis. Doch ist hier der Eindeutigkeitssatz nur für Klassen von Idealen, nicht für die Ideale selbst ausgesprochen. Dieser letztere Eindeutigkeitssatz findet sich in einer gemeinsamen Arbeit[^5], wo es sich um Ideale in nichtkommutativen Polynombereichen handelt. Hier wird nur von der endlichen Idealbasis Gebrauch gemacht, Sätze und Methoden bleiben also für allgemeine Ringbereiche bestehen, lassen sich durch die vorliegende Arbeit in bezug auf die Anzahlgleichheit verschärfen (§ 11). Die vorliegenden Untersuchungen stellen eine starke Verallgemeinerung und Weiterentwicklung der diesen beiden Arbeiten zugrunde liegenden Begriffsbildungen dar. Das Wesentliche der beiden Arbeiten ist der Übergang von der Darstellung als kleinstes gemeinsames Vielfaches zu einer additiven Zerlegung des Systems der Restklassen. Hier wird der einfacheren Darstellung halber wieder beim kleinsten gemeinsamen Vielfachen geblieben; der additiven Zerlegung entspricht dann die Umformung des Begriffs der Reduzibilität in eine Eigenschaft des Komplements (§ 3). Doch lassen sich nach Überlegungen, die wesentlich denen der gemeinsamen Arbeit entsprechen, alle angegebenen Sätze auch als additive Zerlegungssätze für das System der Restklassen und gewisser Teilsysteme auffassen. Dieses System der Restklassen bildet einen Ring von gleicher Allgemeinheit wie der ursprünglich zugrunde gelegte; es kann nämlich jeder Ring aufgefaßt werden als System der Restklassen desjenigen Ideals, das der Gesamtheit der identischen Relationen zwischen den Ringelementen entspricht; oder auch einem Teilsystem dieser Relationen, indem man die übrigen Relationen auch im Bereich als erfüllt annimmt.

[]{#b21} Diese Bemerkung gibt auch die Einordnung der Arbeiten von Fraenkel[^6]. Fraenkel betrachtet additive Zerlegungen von Ringen, die solchen einschränkenden Bedingungen unterworfen werden (Existenz regulärer Elemente, Division durch diese, Zerlegbarkeitsbedingung), daß für das ent[]{.pb n=29}sprechende Ideal die vier Zerlegungen zusammenfallen. Wegen dieses Zusammenfallens bedeutet auch seine Endlichkeitsbedingung, daß das Ideal nur endlich viele echte Teiler besitzen soll — von der übrigens teilweise abgesehen wird —, keine stärkere Einschränkung als unsere. Der Ausgangspunkt Fraenkels ist durch die andersartigen, im wesentlichen algebraischen Ziele seiner Arbeiten bedingt; durch algebraische Erweiterung gelangt er dann zu allgemeineren Ringen mit weniger einschränkenden Bedingungen.

[^1]: Ist diese Potenz stets die erste, so handelt es sich bekanntlich um Primzahlen.

[^2]: Vermutlich gilt darüber hinaus auch das Übereinstimmen der Exponenten, und noch allgemeiner die Isomorphie entsprechender Komponenten.

[^3]: E. Lasker, Zur Theorie der Moduln und Ideale. Math. Ann. 60 (1905), S. 20, Satz VII und XIII. — F. S. Macaulay, On the Resolution of a given Modular System into Primary Systems including some Properties of Hilbert Numbers. Math. Ann. 74 (1913), S. 66.

[^4]: W. Schmeidler, Über Moduln und Gruppen hyperkomplexer Größen. Math. Zeitschr. 3 (1919), S. 29.

[^5]: E. Noether-W. Schmeidler, Moduln in nichtkommutativen Bereichen, insbesondere aus Differential- und Differenzenausdrücken. Math. Zeitschr. 8 (1920), S. 1.

[^6]: A. Fraenkel, Über die Teiler der Null und die Zerlegung von Ringen. J. f. M. 145 (1914), S. 139. Über gewisse Teilbereiche und Erweiterungen von Ringen. Habilitationsschrift, Leipzig, Teubner, 1916. Über einfache Erweiterungen zerlegbarer Ringe. J. f. M. 151 (1920), S. 121.
