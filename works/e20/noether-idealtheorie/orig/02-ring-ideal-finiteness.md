---
work: noether-idealtheorie
section: 2
title: "§ 1. Ringbereich, Ideal, Endlichkeitsbedingung"
lang: deu
---

[]{#b1} *1.* Der zugrunde gelegte Bereich $\Sigma$ sei ein (kommutativer) *Ring* in abstrakter Definition[^7]; d. h. $\Sigma$ bestehe aus einem System von Elementen $a,b,c,\ldots,f,g,h,\ldots$, in dem eine den üblichen Bedingungen genügende Relation als *Gleichheit* definiert ist; und in dem durch zwei Operationen (Verknüpfungsarten), *Addition* und *Multiplikation*, aus je zwei Ringelementen $a$ und $b$ stets eindeutig je ein drittes als Summe $a+b$ und als Produkt $a\cdot b$ gewonnen wird. Der Ring und die sonst ganz willkürlichen Operationen müssen dabei den folgenden Gesetzen genügen:

[]{#b2} 1. *Dem assoziativen Gesetz der Addition: $(a+b)+c=a+(b+c)$.*

[]{#b3} 2. *Dem kommutativen Gesetz der Addition: $a+b=b+a$.*

[]{#b4} 3. *Dem assoziativen Gesetz der Multiplikation: $(a\cdot b)\cdot c=a\cdot(b\cdot c)$.*

[]{#b5} 4. *Dem kommutativen Gesetz der Multiplikation: $a\cdot b=b\cdot a$.*

[]{#b6} 5. *Dem distributiven Gesetz: $a\cdot(b+c)=a\cdot b+a\cdot c$.*

[]{#b7} 6. *Dem Gesetz der unbeschränkten und eindeutigen Subtraktion.* Es gibt in $\Sigma$ ein einziges Element $x$, das die Gleichung $a+x=b$ befriedigt. (Man bezeichnet $x=b-a$.)

[]{#b8} Aus diesen Eigenschaften folgt die Existenz der Null; ein Ring braucht aber keine Einheit zu besitzen; und es kann das Produkt zweier Elemente verschwinden, ohne daß ein Faktor verschwindet. Ringe, für die aus dem Verschwinden eines Produktes stets das Verschwinden eines Faktors folgt, und die außerdem eine Einheit besitzen, werden als *eigentliche Integritätsbereiche* bezeichnet. Für die endliche Summe $a+a\ldots+a$ führen wir die übliche abkürzende Bezeichnung $na$ ein, wobei die ganzen Zahlen $n$ lediglich als abkürzende Zeichen, nicht als Ringelemente zu betrachten sind, und durch $a=1\cdot a$, $na+a=(n+1)a$ rekurrierend definiert sind.

[]{#b9} []{.pb n=30}*2.* Unter einem *Ideal* $\mathfrak{M}$[^8] in $\Sigma$ werde ein System von Elementen aus $\Sigma$ verstanden, das den beiden Bedingungen genügt:

[]{#b10} 1. *$\mathfrak{M}$ enthält neben $f$ auch $a\cdot f$, wo $a$ ein beliebiges Element aus $\Sigma$ ist.*

[]{#b11} 2. *$\mathfrak{M}$ enthält neben $f$ und $g$ auch die Differenz $f-g$*; also neben $f$ auch $nf$ für jede ganze Zahl $n$.

[]{#b12} Ist $f$ Element von $\mathfrak{M}$, so drücken wir das wie üblich durch $f\equiv0(\mathfrak{M})$ aus; und sagen, *$f$ ist durch $\mathfrak{M}$ teilbar*. Ist jedes Element von $\mathfrak{N}$ zugleich Element von $\mathfrak{M}$, also teilbar durch $\mathfrak{M}$, so sagen wir: *$\mathfrak{N}$ ist durch $\mathfrak{M}$ teilbar*; in Zeichen: $\mathfrak{N}\equiv0(\mathfrak{M})$. $\mathfrak{M}$ heißt *echter Teiler* von $\mathfrak{N}$, wenn es von $\mathfrak{N}$ verschiedene Elemente enthält, also nicht umgekehrt durch $\mathfrak{N}$ teilbar ist. Aus $\mathfrak{N}\equiv0(\mathfrak{M})$; $\mathfrak{M}\equiv0(\mathfrak{N})$ folgt $\mathfrak{N}=\mathfrak{M}$.

[]{#b13} Auch die übrigen bekannten Begriffe bleiben wörtlich erhalten. Unter dem *größten gemeinsamen Teiler* zweier Ideale $\mathfrak{A}$ und $\mathfrak{B}$ — $\mathfrak{D}=(\mathfrak{A},\mathfrak{B})$ — verstehen wir die Gesamtheit der Elemente, die sich in der Form $a+b$ darstellen lassen, wo $a$ alle Elemente aus $\mathfrak{A}$, $b$ alle aus $\mathfrak{B}$ durchläuft; $\mathfrak{D}$ wird wieder ein Ideal. Ebenso ist der größte gemeinsame Teiler von unendlich vielen Idealen — $\mathfrak{D}=(\mathfrak{A}_1,\mathfrak{A}_2,\ldots,\mathfrak{A}_\nu,\ldots)$ — definiert als Gesamtheit der Elemente $d$, die sich darstellen lassen als Summe der Elemente von jeweils endlich vielen Idealen: $d=a_{i_1}+a_{i_2}+\ldots+a_{i_n}$; auch hier wird $\mathfrak{D}$ wieder ein Ideal.

[]{#b14} Enthält das Ideal $\mathfrak{M}$ insbesondere eine endliche Anzahl von Elementen $f_1,f_2,\ldots,f_\varrho$ derart, daß

$$
\mathfrak{M}=(f_1\ldots f_\varrho);\qquad \text{d. h.}\qquad
f=a_1f_1+\ldots+a_\varrho f_\varrho+n_1f_1+\ldots+n_\varrho f_\varrho
$$ {#f1}

[]{#b15 .cont} wird für jedes $f\equiv0(\mathfrak{M})$, wobei die $a_i$ Größen des *Ringbereiches*, die $n_i$ ganze Zahlen sind, so wird $\mathfrak{M}$ als *endliches Ideal* bezeichnet; $f_1,\ldots,f_\varrho$ als eine *Idealbasis*.

[]{#b16} Wir legen nun im folgenden nur *solche Ringe $\Sigma$ zugrunde, die die Endlichkeitsbedingung erfüllen: Jedes Ideal in $\Sigma$ ist ein endliches, besitzt also eine Idealbasis.*

[]{#b17} *3.* Aus der Endlichkeitsbedingung folgt direkt der allen folgenden Überlegungen zugrunde liegende

[]{#b18} *Satz I* (*Satz von der endlichen Kette*)[^9]: *Ist $\mathfrak{M},\mathfrak{M}_1,\mathfrak{M}_2,\ldots,\mathfrak{M}_\nu,\ldots$ []{.pb n=31}ein abzählbar unendliches System von Idealen in $\Sigma$, von denen jedes durch das folgende teilbar ist, so sind von einem endlichen Index $n$ an alle Ideale identisch, $\mathfrak{M}_n=\mathfrak{M}_{n+1}=\ldots$.* M. a. W.: *Bildet $\mathfrak{M},\mathfrak{M}_1,\mathfrak{M}_2,\ldots,\mathfrak{M}_\nu,\ldots$ eine einfach geordnete Kette von Idealen derart, daß jedes Ideal ein echter Teiler des unmittelbar vorangehenden ist, so bricht die Kette im Endlichen ab.*

[]{#b19} Es sei nämlich $\mathfrak{D}=(\mathfrak{M}_1,\mathfrak{M}_2,\ldots,\mathfrak{M}_\nu,\ldots)$ der größte gemeinsame Teiler des Systems und $f_1\ldots f_k$ eine infolge der Endlichkeitsbedingung stets existierende Basis von $\mathfrak{D}$. Dann folgt aus der Teilbarkeitsvoraussetzung, daß jedes Element von $\mathfrak{D}$ zugleich Element eines Ideals der Kette ist; denn aus

$$
f=g+h,\qquad g\equiv0(\mathfrak{M}_r),\qquad h\equiv0(\mathfrak{M}_s),\qquad (r\leqq s)
$$ {#f2}

[]{#b20 .cont} folgt $g\equiv0(\mathfrak{M}_s)$ und also $f\equiv0(\mathfrak{M}_s)$. Entsprechendes gilt, wenn $f$ Summe von mehreren Bestandteilen ist. Es gibt also auch einen endlichen Index $n$, derart, daß

$$
f_1\equiv0(\mathfrak{M}_n);\quad\ldots;\quad f_k\equiv0(\mathfrak{M}_n);\quad
\mathfrak{D}=(f_1\ldots f_k)\equiv0(\mathfrak{M}_n).
$$ {#f3}

[]{#b21 .cont} Da umgekehrt $\mathfrak{M}_n\equiv0(\mathfrak{D})$, so wird $\mathfrak{M}_n=\mathfrak{D}$; und da weiter

$$
\mathfrak{M}_{n+i}\equiv0(\mathfrak{D});\qquad
\mathfrak{D}=\mathfrak{M}_n\equiv0(\mathfrak{M}_{n+i}),
$$ {#f4}

[]{#b22 .cont} so wird auch $\mathfrak{M}_{n+i}=\mathfrak{D}=\mathfrak{M}_n$ für jedes $i$, womit der Satz bewiesen ist.

[]{#b23} Es sei bemerkt, daß aus diesem Satz umgekehrt wieder die Existenz der Idealbasis folgt, so daß die *Endlichkeitsbedingung auch in dieser basisfreien Form* hätte ausgesprochen werden können.

[^7]: Die Definition ist der Fraenkelschen Habilitationsschrift entnommen, unter Weglassung dessen einschränkender Bedingungen 6, I und II; dafür mußte das kommutative Gesetz der Addition mit aufgenommen werden. Es handelt sich also um die den Körper definierenden Gesetze unter Weglassung der Umkehrbarkeit der Multiplikation.

[^8]: Ideale werden mit großen deutschen Buchstaben bezeichnet. $\mathfrak{M}$ soll an das Beispiel des gewöhnlich als „Modul“ oder Formenmodul bezeichneten Ideals aus Polynomen erinnern. Übrigens benutzen die §§ 1–3 nur die Modul- und nicht die Idealeigenschaft; vgl. dazu § 9.

[^9]: Zuerst ausgesprochen für Zahlenmoduln von Dedekind: Zahlentheorie, Suppl. XI, § 172, Satz VIII (4. Auflage); unser Beweis und die Bezeichnung „Kette“ ist von dort übernommen. Für Ideale aus Polynomen bei Lasker, a. a. O. S. 56 (Hilfssatz). Der Satz findet aber in beiden Fällen nur vereinzelte Anwendung. Unsere Anwenwendungen beruhen durchweg auf dem *Auswahlpostulat*.
