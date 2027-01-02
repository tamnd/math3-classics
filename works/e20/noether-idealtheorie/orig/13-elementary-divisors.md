---
work: noether-idealtheorie
section: 13
title: "§ 12. Beispiel aus der Elementarteilertheorie"
lang: deu
---

[]{#b1} Es handelt sich um eine durch die allgemeinen Entwicklungen bedingte Auffassung der Elementarteilertheorie, die aber selbst als *bekannt* vorausgesetzt wird.

[]{#b2} Sei $\Sigma$ der Bereich aller ganzzahligen Matrizen aus $n^2$ Elementen, für die Addition und Multiplikation in dem für Matrizen gebräuchlichen Sinn definiert sei. $\Sigma$ wird also ein *nicht-kommutativer Ringbereich*; die Ideale sind somit im allgemeinen einseitig, die zweiseitigen nur als Spezialfall darin enthalten[^48].

[]{#b3} Wir zeigen zuerst, daß *jedes Ideal* ein *Hauptideal* wird. Dazu ordnen []{.pb n=64}wir (bei rechtsseitigen Idealen) jeder Matrix $A=(a_{ik})$ einen Modul

$$
\mathsf{A}=(a_{11}\xi_1+\ldots+a_{1n}\xi_n,\ldots,
a_{n1}\xi_1+\ldots+a_{nn}\xi_n)
$$ {#f1}

[]{#b4 .cont} aus ganzzahligen Linearformen zu. Umgekehrt entspricht diesem Modul jede Matrix, die eine Basis von $\mathsf{A}$ liefert, also neben $A$ auch $UA$, wo $U$ unimodular ist. Allgemeiner entspricht dem Produkt $PA$ ein Modul $\mathsf{B}$, der Vielfaches von $\mathsf{A}$ wird. Eine einzelne Linearform aus $\mathsf{A}$ wird durch solche $P$ gegeben, die nur eine von Null verschiedene Zeile enthalten.

[]{#b5} Seien nun $A_1,A_2,\ldots,A_\nu,\ldots$ alle Elemente eines Ideals $\mathfrak{M}$; $\mathsf{A}_1,\mathsf{A}_2,\ldots,\mathsf{A}_\nu,\ldots$ die ihnen zugeordneten Moduln, $\mathsf{A}$ deren größter gemeinsamer Teiler und $UA$ die allgemeinste, diesem Modul $\mathsf{A}$ zugeordnete Matrix. Jeder einzelnen Linearform aus $\mathsf{A}$ entspricht dann nach der Definition des größten gemeinsamen Teilers eine Matrix $P_1A_{i_1}+\ldots+P_\sigma A_{i_\sigma}$, wo nach dem obigen die $P$ nur eine von Null verschiedene Zeile besitzen. Daraus folgt, daß auch die einer Basis von $\mathsf{A}$ entsprechende Matrix $A$ eine solche Darstellung, jetzt mit allgemeinem $P$, zuläßt und folglich ein Element aus $\mathfrak{M}$ wird. Da ferner jeder Modul $\mathsf{A}_i$ durch $\mathsf{A}$ teilbar ist, wird jede Matrix $A_i$ durch $A$ teilbar; *$A$ und allgemein $UA$ bildet eine Basis von $\mathfrak{M}$.* Handelt es sich um linksseitige Ideale, so sind entsprechend die Spalten jeder Matrix als Basis eines Moduls zu betrachten; jedes Ideal wird ein Hauptideal, für das neben $A$ auch $AV$ eine Basis wird, unter $V$ eine beliebige unimodulare Matrix verstanden.

[]{#b6} Wir legen nun im folgenden zum Zusammenhang mit der Elementarteilertheorie *zweiseitige Ideale* zugrunde, bei denen also insbesondere neben $A$ auch $PAQ$ zum Ideal gehört. Dann ist die allgemeinste Basis eines solchen Ideals nach dem obigen gegeben durch $UAV$, wo $U$ und $V$ unimodular sind. Die Basiselemente erschöpfen also eine *Klasse äquivalenter Matrizen*[^49], und es besteht eineindeutige Beziehung zwischen Ideal und Klasse, folglich auch zwischen Ideal und Elementarteilersystem $(a_1\mid a_2\mid\ldots\mid a_n)$ der Klasse, wo die $a_i$ bekanntlich nicht-negative ganze Zahlen sind, von denen jede in der folgenden aufgeht. Die in der durch die Elementarteiler bedingten Normalform auftretende Matrix der Klasse läßt sich somit als spezielle Basis des Ideals auffassen; aus der Teilbarkeit der Ideale, bzw. Klassen folgt die der Elementarteiler, und umgekehrt.

[]{#b7} Nun hat aber Du Pasquier a. a. O. § 11 gezeigt, daß bei jedem zweiseitigen Ideal der Rang $n$ ist und alle Elementarteiler übereinstimmen. Um den Fall allgemeiner Elementarteiler betrachten zu können, müssen wir daher nicht von den Idealen, sondern direkt von den zweiseitigen Klassen ausgehen (die ebenfalls durch große deutsche Buchstaben bezeichnet []{.pb n=65}werden sollen). Eine Klasse $\mathfrak{A}=UAV$ ist dabei also durch eine andere $\mathfrak{B}$ teilbar, wenn $A=PBQ$ wird.

[]{#b8} Allgemein gilt: *Das kleinste gemeinsame Vielfache (der größte gemeinsame Teiler) zweier Klassen wird erhalten durch Bildung des kleinsten gemeinsamen Vielfachen (des größten gemeinsamen Teilers) der entsprechenden Elementarteilersysteme*[^50]. Denn seien $(a_1\mid a_2\mid\ldots a_n)$; $(b_1\mid b_2\mid\ldots b_n)$; $(c_1\mid c_2\mid\ldots c_n)$, wo $c_i=[a_i,b_i]$, bzw. die Elementarteilersysteme von $\mathfrak{A}$, $\mathfrak{B}$, $\mathfrak{C}^*$, und sei $\mathfrak{C}=[\mathfrak{A},\mathfrak{B}]$. Dann ist $\mathfrak{C}^*$ durch $\mathfrak{A}$ und $\mathfrak{B}$, also durch $\mathfrak{C}$ teilbar, umgekehrt sind die Elementarteiler von $\mathfrak{C}$ durch die von $\mathfrak{C}^*$ teilbar, also ist $\mathfrak{C}$ durch $\mathfrak{C}^*$ teilbar und somit $\mathfrak{C}=\mathfrak{C}^*$. Entsprechend ergibt sich der Beweis für den größten gemeinsamen Teiler,

[]{#b9} Der eindeutigen Darstellung der Elementarteiler $a_i$ als kleinstes gemeinsames Vielfaches von Primzahlpotenzen entspricht somit eine Darstellung von $\mathfrak{A}$ als kleinstes gemeinsames Vielfaches von Klassen $\mathfrak{Q}$, deren Elementarteiler gegeben sind durch die Potenzen *einer* Primzahl, in Zeichen

$$
\mathfrak{Q}\sim(p^{r_1}\mid p^{r_2}\mid\ldots p^{r_\varrho}\mid0\mid\ldots\mid0);
\qquad r_1\leqq r_2\leqq\ldots\leqq r_\varrho.
$$ {#f2}

[]{#b10 .cont} Ist insbesondere der Rang $\varrho$ gleich $n$, so hat man hier eine Zerlegung in teilerfremde und teilerfremd-irreduzible Klassen, die trotz des nicht-kommutativen Bereichs eindeutig ist.

[]{#b11} Die Klassen $\mathfrak{Q}$ lassen sich weiter zerlegen in Klassen, die dem Elementarteilersystem ensprechen:

$$
\begin{gathered}
\mathfrak{B}_1\sim(p^{r_1}\mid\ldots p^{r_1});\quad
\mathfrak{B}_2\sim(1\mid p^{r_2}\mid\ldots p^{r_2});\quad \ldots;\\
\mathfrak{B}_\varrho\sim(1\mid\ldots 1\mid p^{r_\varrho}\mid\ldots p^{r_\varrho});\quad
\mathfrak{B}_{\varrho+1}\sim(1\mid\ldots 1\mid0\mid\ldots 0),
\end{gathered}
$$ {#f3}

[]{#b12 .cont} wo in $\mathfrak{B}_\nu$ jeweils $(\nu-1)$-mal die Zahl $1$ auftritt. Ist dabei etwa $r_1=r_2=\ldots=r_\mu=0$, so werden $\mathfrak{B}_1\ldots \mathfrak{B}_\mu$ gleich der Einheitsklasse und sind folglich bei der Zerlegung wegzulassen; das gleiche gilt für $\mathfrak{B}_{\varrho+1}$, wenn $\varrho=n$ ist. Ist ferner etwa $r_\nu=r_{\nu+1}=\ldots=r_{\nu+\lambda}$, so werden $\mathfrak{B}_{\nu+1},\ldots \mathfrak{B}_{\nu+\lambda}$ echte Teiler von $\mathfrak{B}_\nu$, sind also gleichfalls auszuscheiden. Bezeichnen $\mathfrak{B}_{i_1}\ldots \mathfrak{B}_{i_k}$ die übrigbleibenden, die jetzt eine kürzeste Darstellung ergeben, so wird $\mathfrak{Q}=[\mathfrak{B}_{i_1}\ldots \mathfrak{B}_{i_k}]$ *die eindeutige Zerlegung von $\mathfrak{Q}$ in irreduzible Klassen.* Sei nämlich $\mathfrak{B}_\nu\sim(1\mid\ldots 1\mid p^{r_\nu}\mid\ldots p^{r_\nu})$ darstellbar als kleinstes gemeinsames Vielfaches von $\mathfrak{C}\sim(1\mid\ldots 1\mid p^{s_1}\mid\ldots p^{s_\lambda})$ und $\mathfrak{D}\sim(1\mid\ldots 1\mid p^{t_1}\mid\ldots p^{t_\mu})$: dann muß im Elementarteilersystem von $\mathfrak{C}$ []{.pb n=66}und $\mathfrak{D}$ an den ersten $(\nu-1)$ Stellen die Zahl $1$ stehen; an $\nu$-ter Stelle muß der Exponent $s_1$ oder $t_1$, etwa $s_1$, gleich $r_\nu$ werden. Da aber $r_\nu=s_1\leqq s_2\leqq s_\lambda\leqq r_\nu$ wird, so kommt $\mathfrak{C}=\mathfrak{B}_\nu$, also ist $\mathfrak{B}_\nu$ *irreduzibel*[^51]. Dasselbe gilt für $\mathfrak{B}_{\varrho+1}$, wo $p$ durch $0$ zu ersetzen ist. Jede dieser irreduziblen Klassen gibt aber, wie die Bildung des kleinsten gemeinsamen Vielfachen zeigt, einen bestimmten Exponenten, und die Stelle, wo dieser Exponent im Elementarteilersystem von $\mathfrak{Q}$, bzw. $\mathfrak{A}$ zum erstenmal auftritt, während $\mathfrak{B}_{\varrho+1}$ den Rang angibt. Da diese Zahlen durch das Elementarteilersystem von $\mathfrak{Q}$, bzw. $\mathfrak{A}$ eindeutig festgelegt sind, und da die Beziehung zwischen Elementarteilern und Klasse eineindeutig ist, ist somit die Zerlegung von $\mathfrak{Q}$, und ebenso die einer beliebigen Klasse, in irrreduzible Klassen, *eindeutig*. Zusammenfassend läßt sich sagen: *Jede zweiseitige Klasse $\mathfrak{A}$ aus ganzzahligen Matrizen von beschränkter Elementenzahl läßt sich eindeutig darstellen als kleinstes gemeinsames Vielfaches von endlich vielen irreduziblen zweiseitigen Klassen. Jede irreduzible Klasse repräsentiert dabei einen festen Primteiler des Elementarteilersystems von $\mathfrak{A}$, einen zugehörigen Exponenten und die Stelle, wo dieser Exponent zum erstenmal auftritt. Die dem Teiler $0$ entsprechende irreduzible Klasse gibt den Rang von $\mathfrak{A}$ an.*

[]{#b14} *Erlangen*, Oktober 1920.

[]{#b15 .center} (Eingegangen am 16. 10. 1920.)

[^48]: Die Idealtheorie dieser Bereiche bildet den Gegenstand der Arbeiten von Du Pasquier: Zahlentheorie der Tettarionen, Dissertation Zürich, Vierteljahrsschr. d. Naturf. Ges. Zürich, 51 (1906). Zur Theorie der Tettarionenideale, ibid,, 52 (1907). Der Inhalt der zweiten Arbeit ist der Nachweis, daß jedes Ideal ein Hauptideal wird.

[^49]: Den Basiselementen der einseitigen Ideale entsprechen Rechts- bzw. Linksklassen.

[^50]: In der Arbeit: Zur Theorie der Moduln, Math. Ann. 52 (1899), S. 1 definiert E. Steinitz das kleinste gemeinsame Vielfache (den größten gemeinsamen Teiler) von Klassen durch kleinste gemeinsame Vielfache und größte gemeinsame Teiler der Elementarsysteme. Unabhängig davon findet sich das kleinste gemeinsame Vielfache von Klassen als „Kongruenzkomposition“ bei H. Brandt, Komposition der binären quadratischen Formen relativ einer Grundform, J. f. M. 150 (1919), S. 1.

[^51]: Dagegen sind die $\mathfrak{B}$ noch in einseitige Klassen reduzibel; hier besteht keine eindeutige Beziehung mehr zwischen Elementarteilern und Klasse, und damit auch keine eindeutige Zerlegung in irreduzible einseitige Klassen. Das zeigt etwa das folgende mir von H. Brandt angegebene Beispiel der Zerlegung in rechtsseitige Klassen (wo die Klassen durch eine Basismatrix dargestellt sind, bzw. durch den entsprechenden Modul): $\mathfrak{B}=[\mathfrak{C}_1,\mathfrak{C}_2]=[\mathfrak{D}_1,\mathfrak{D}_2]$; $\mathfrak{B}\sim\begin{pmatrix}p&0\\0&p\end{pmatrix}$; $\mathfrak{C}_1\sim\begin{pmatrix}1&0\\0&p\end{pmatrix}$; $\mathfrak{C}_2\sim\begin{pmatrix}p&0\\0&1\end{pmatrix}$; $\mathfrak{D}_1\sim\begin{pmatrix}1&0\\0&p\end{pmatrix}$; $\mathfrak{D}_2\sim\begin{pmatrix}p&0\\(p-1)&1\end{pmatrix}$. In der Tat besitzen die Moduln $(\xi,p\eta)$; $(p\xi,\eta)$; $(p\xi,(p-1)\xi+\eta)$ jeweils als echten Teiler nur den Modul $(\xi,\eta)$, sind also irreduzibel und sind ferner voneinander verschieden.
