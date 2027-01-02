---
work: noether-idealtheorie
section: 4
title: "§ 3. Anzahlgleichheit der Komponenten bei zwei verschiedenen Zerlegungen in irreduzible Ideale"
lang: deu
---

[]{#b1} Zum Beweise der Anzahlgleichheit ist vorerst die Reduzibilität bzw. Irreduzibilität eines Ideals durch Eigenschaften seines Komplementes auszudrücken nach

[]{#b2} *Satz III*[^14]. *Die kürzeste Darstellung $\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]$ sei reduziert in bezug auf $\mathfrak{C}$. Dann ist die notwendige und hinreichende Bedingung dafür, daß $\mathfrak{C}$ reduzibel ist, die Existenz von zwei Idealen $\mathfrak{N}_1$ und $\mathfrak{N}_2$, die echte Teiler von $\mathfrak{M}$ sind, derart, daß*

$$
\mathfrak{N}_1\equiv0(\mathfrak{A});\qquad
\mathfrak{N}_2\equiv0(\mathfrak{A});\qquad
[\mathfrak{N}_1,\mathfrak{N}_2]=\mathfrak{M}. \tag{2}
$$ {#f1}

[]{#b3 .cont} Hieraus folgt noch: *Sind die Bedingungen (2) erfüllt, und $\mathfrak{C}$ irreduzibel, so ist mindestens ein $\mathfrak{N}_i$ kein echter Teiler von $\mathfrak{M}$; $\mathfrak{N}_i=\mathfrak{M}$.*

[]{#b4} Es sei $\mathfrak{C}=[\mathfrak{C}_1,\mathfrak{C}_2]$, wo $\mathfrak{C}_1,\mathfrak{C}_2$ echte Teiler von $\mathfrak{C}$ seien. Dann kommt:

$$
\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]=[\mathfrak{A},\mathfrak{C}_1,\mathfrak{C}_2]
=[[\mathfrak{A},\mathfrak{C}_1],[\mathfrak{A},\mathfrak{C}_2]].
$$ {#f2}

[]{#b5 .cont} Hier sind die Ideale $[\mathfrak{A},\mathfrak{C}_i]$ echte Teiler von $\mathfrak{M}$, da sonst $[\mathfrak{A},\mathfrak{C}]$ nicht reduziert in bezug auf $\mathfrak{C}$ wäre. Da auch die Teilbarkeit durch $\mathfrak{A}$ erfüllt ist, ist die *Bedingung* (2) *als notwendig erwiesen*. (Die Darstellung (2) ist nicht reduziert, da ein $[\mathfrak{A},\mathfrak{C}_i]$ durch $\mathfrak{C}_i$ ersetzbar ist.)

[]{#b6} Sei nun umgekehrt (2) erfüllt. Wir bilden die Ideale:

$$
\mathfrak{C}_1=(\mathfrak{C},\mathfrak{N}_1);\qquad
\mathfrak{C}_2=(\mathfrak{C},\mathfrak{N}_2);\qquad
\mathfrak{C}^*=[\mathfrak{C}_1,\mathfrak{C}_2].
$$ {#f3}

[]{#b7 .cont} Dann ist $\mathfrak{C}$ sowohl durch $\mathfrak{C}_1$, wie durch $\mathfrak{C}_2$, also auch durch das kleinste gemeinsame Vielfache $\mathfrak{C}^*$ teilbar. Um die Teilbarkeit von $\mathfrak{C}^*$ durch $\mathfrak{C}$ zu zeigen, sei[]{.pb n=35}

$$
f\equiv0(\mathfrak{C}^*);\ \text{also}\ f\equiv0(\mathfrak{C}_1);\quad f\equiv0(\mathfrak{C}_2)
\quad\text{oder auch}\quad f=c+n_1;\quad f=\bar c+n_2,
$$ {#f4}

[]{#b8 .cont} wo $c,\bar c,n_1,n_2$ Größen aus $\mathfrak{C},\mathfrak{N}_1,\mathfrak{N}_2$ sind, also insbesondere $n_i$ durch $\mathfrak{A}$ teilbar ist. Somit ist die Differenz

$$
g=c-\bar c=n_2-n_1
$$ {#f5}

[]{#b9 .cont} sowohl durch $\mathfrak{C}$ wie durch $\mathfrak{A}$, also durch $\mathfrak{M}$ teilbar. Wegen $n_1=n_2+m$ ist ferner $n_1$ (ebenso $n_2$) sowohl durch $\mathfrak{N}_1$ wie durch $\mathfrak{N}_2$, also durch $\mathfrak{M}$ teilbar. Also wird

$$
f=c+m;\qquad f\equiv0(\mathfrak{C});\qquad \mathfrak{C}^*=\mathfrak{C}.
$$ {#f6}

[]{#b10 .cont} $\mathfrak{C}_1$ und $\mathfrak{C}_2$ sind dabei echte Teiler von $\mathfrak{C}$; denn für $\mathfrak{C}_i=(\mathfrak{C},\mathfrak{N}_i)=\mathfrak{C}$ wäre $\mathfrak{N}_i$ durch $\mathfrak{C}$ teilbar, also wäre $\mathfrak{N}_i$ wegen der Teilbarkeit durch $\mathfrak{A}$ gleich $\mathfrak{M}$ gegen die Voraussetzung. Somit ist $\mathfrak{C}=[\mathfrak{C}_1,\mathfrak{C}_2]$ als reduzibel erkannt; *Satz* III *bewiesen*.

[]{#b11} Es sei bemerkt, daß fast die gleiche Überlegung noch das folgende zeigt:

[]{#b12} *Hilfssatz II. Läßt sich in einer kürzesten Darstellung $\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]$, das Ideal $\mathfrak{C}$ durch einen echten Teiler ersetzen, so ist $\mathfrak{C}$ reduzibel.*

[]{#b13} Sei also:

$$
\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]=[\mathfrak{A},\mathfrak{C}_1],
$$ {#f7}

[]{#b14 .cont} und sei gesetzt:

$$
\mathfrak{C}^*=[\mathfrak{C}_1,(\mathfrak{A},\mathfrak{C})],
$$ {#f8}

[]{#b15 .cont} dann ist wieder $\mathfrak{C}$ durch $\mathfrak{C}^*$ teilbar. Aus $f\equiv0(\mathfrak{C}^*)$ folgt ferner:

$$
f=c_1=a+c.
$$ {#f9}

[]{#b16 .cont} Die Differenz $a=c_1-c$ ist also sowohl durch $\mathfrak{A}$, wie durch $\mathfrak{C}_1$, folglich durch $\mathfrak{M}$ teilbar; also wird $c_1=c+m$; $f\equiv0(\mathfrak{C})$; $\mathfrak{C}^*=\mathfrak{C}$.

[]{#b17} Da sowohl $\mathfrak{C}_1$ wie $(\mathfrak{A},\mathfrak{C})$ nach Voraussetzung echte Teiler von $\mathfrak{C}$ sind, ist somit $\mathfrak{C}=\mathfrak{C}^*$ als reduzibel erkannt.

[]{#b18} Ein *irreduzibles* $\mathfrak{C}$ läßt sich also nicht durch einen echten Teiler ersetzen.

[]{#b19} Es seien jetzt *zwei verschiedene kürzeste Darstellungen von $\mathfrak{M}$ als kleinstes gemeinsames Vielfaches von* (*endlich*) *vielen irreduziblen Idealen gegeben*:

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]=[\mathfrak{D}_1\ldots\mathfrak{D}_l].
$$ {#f10}

[]{#b20 .cont} Diese Darstellungen sind nach der Bemerkung zu Hilfssatz II zugleich *reduziert*. Dann beweisen wir vorerst

[]{#b21} *Hilfssatz III. Zu jedem Komplement $\mathfrak{A}_i=[\mathfrak{B}_1\ldots\mathfrak{B}_{i-1}\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]$ gibt es ein Ideal $\mathfrak{D}_j$ derart, daß $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{D}_j]$ wird.*

[]{#b22} Setzt man nämlich: $\mathfrak{M}=[\mathfrak{D}_1,\mathfrak{C}_1]$, $\mathfrak{C}_1=[\mathfrak{D}_2,\mathfrak{C}_{12}]$ usf., so kommt:

$$
\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{M}]=[\mathfrak{A}_i,\mathfrak{D}_1,\mathfrak{C}_1]
=[[\mathfrak{A}_i\mathfrak{D}_1],[\mathfrak{A}_i\mathfrak{C}_1]].
$$ {#f11}

[]{#b23 .cont} []{.pb n=36}Hier sind für $\mathfrak{N}_1=[\mathfrak{A}_i,\mathfrak{D}_1]$, $\mathfrak{N}_2=[\mathfrak{A}_i,\mathfrak{C}_1]$ die Bedingungen (2) von Satz II erfüllt, da $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{B}_i]$ reduziert in bezug auf $\mathfrak{B}_i$ ist und die Darstellung eine kürzeste ist. Da nun $\mathfrak{B}_i$ als *irreduzibel* vorausgesetzt war, muß notwendig ein $\mathfrak{N}_i$ gleich $\mathfrak{M}$ werden.

[]{#b24} Für $\mathfrak{N}_1=\mathfrak{M}$ wäre der Hilfssatz bewiesen; für $\mathfrak{N}_2=\mathfrak{M}$ kommt entsprechend: $\mathfrak{M}=[[\mathfrak{A}_i\mathfrak{D}_2],[\mathfrak{A}_i\mathfrak{C}_{12}]]$, wo nach dem gleichen Schluß wieder eine Komponente gleich $\mathfrak{M}$ werden muß. So fortfahrend, kommt entweder: $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{D}_j]$, wo $j<l$; oder es wird $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{C}_{1\ldots l-1}]$; wegen $\mathfrak{C}_{1\ldots l-1}=\mathfrak{D}_l$ ist damit der *Hilfssatz bewiesen*.

[]{#b25} Hieraus ergibt sich nun

[]{#b26} *Satz IV. Bei zwei verschiedenen kürzesten Darstellungen eines Ideals als kleinstes gemeinsames Vielfaches von irreduziblen ist die Anzahl der Komponenten die gleiche.*

[]{#b27} Aus dem Hilfssatz ergibt sich nämlich für $i=1$:

$$
\mathfrak{M}=[\mathfrak{A}_1,\mathfrak{B}_1]=[\mathfrak{A}_1,\mathfrak{D}_{j_1}]
=[\mathfrak{D}_{j_1},\mathfrak{B}_2,\ldots,\mathfrak{B}_k].
$$ {#f12}

[]{#b28 .cont} Betrachtet man nun die beiden Zerlegungen:

$$
\mathfrak{M}=[\mathfrak{D}_{j_1},\mathfrak{B}_2,\ldots,\mathfrak{B}_k]
=[\mathfrak{D}_1,\mathfrak{D}_2,\ldots,\mathfrak{D}_l],
$$ {#f13}

[]{#b29 .cont} und wiederholt den obigen Schluß in bezug auf das Komplement $\bar{\mathfrak{A}}_2=[\mathfrak{D}_{j_1},\mathfrak{B}_3,\ldots,\mathfrak{B}_k]$ von $\mathfrak{B}_2$, so kommt:

$$
\mathfrak{M}=[\bar{\mathfrak{A}}_2,\mathfrak{B}_2]=[\bar{\mathfrak{A}}_2,\mathfrak{D}_{j_2}]
=[\mathfrak{D}_{j_1},\mathfrak{D}_{j_2}\mathfrak{B}_3,\ldots,\mathfrak{B}_k];
$$ {#f14}

[]{#b30 .cont} und durch Fortsetzung des Verfahrens:

$$
\mathfrak{M}=[\mathfrak{D}_{j_1},\mathfrak{D}_{j_2},\ldots,\mathfrak{D}_{j_k}].
$$ {#f15}

[]{#b31 .cont} Da nun nach Voraussetzung die Darstellung $\mathfrak{M}=[\mathfrak{D}_1\ldots\mathfrak{D}_l]$ eine kürzeste ist, also kein $\mathfrak{D}$ weggelassen werden kann, müssen die *verschiedenen* unter den $\mathfrak{D}_{j_i}$ alle $\mathfrak{D}$ erschöpfen; somit kommt: $k\geqq l$. Vertauscht man im Hilfssatz und den anschließenden Schlüssen durchweg die $\mathfrak{B}$ mit den $\mathfrak{D}$, so kommt entsprechend: $l\geqq k$, und somit $k=l$, womit die *Anzahlgleichheit* bewiesen ist. — Daraus ergibt sich noch, daß die Ideale $\mathfrak{D}_{j_i}$ alle untereinander verschieden sind, da sonst in einer kürzesten Darstellung durch die $\mathfrak{D}_{j_i}$ weniger als $k$ Komponenten auftreten würden; man kann also die Bezeichnung so wählen, daß $\mathfrak{D}_{j_i}=\mathfrak{D}_i$ wird. Aus dem gleichen Grunde sind auch alle Zwischendarstellungen $\mathfrak{M}=[\mathfrak{D}_{j_1}\ldots\mathfrak{D}_{j_i},\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]$ kürzeste und nach der Bemerkung zu Hilfssatz II somit reduzierte.

[]{#b32} Die Anzahlgleichheit führt zu einer Umkehrung von Hilfssatz I durch

[]{#b33} *Hilfssatz IV. Faßt man in einer reduzierten Darstellung die Komponenten zu Gruppen zusammen und bildet deren kleinstes gemeinsames Vielfaches, so wird die entstehende Darstellung reduziert.* M. a. W.: *Aus einer reduzierten Darstellung*[]{.pb n=37}

$$
\mathfrak{M}=[\mathfrak{C}_{11}\ldots\mathfrak{C}_{1\mu_1};\;\ldots;\;
\mathfrak{C}_{\sigma1}\ldots\mathfrak{C}_{\sigma\mu_\sigma}]
$$ {#f16}

[]{#b34 .cont} *folgt, daß auch $\mathfrak{M}=[\mathfrak{N}_1\ldots\mathfrak{N}_\sigma]=[\mathfrak{N}_i,\mathfrak{L}_i]$ reduziert ist, wenn $\mathfrak{N}_i=[\mathfrak{C}_{i1}\ldots\mathfrak{C}_{i\mu_i}]$ gesetzt ist.*

[]{#b35} Zuerst ist zu bemerken, daß $\mathfrak{N}_i$ nicht in seinem Komplement $\mathfrak{L}_i$ aufgehen kann, da dies für keinen seiner Teiler $\mathfrak{C}_{ij}$ der Fall ist; die Darstellung ist also eine kürzeste. Um zu zeigen, daß $\mathfrak{N}_i$ durch keinen echten Teiler ersetzbar ist, lösen wir die $\mathfrak{C}$ in ihre irreduziblen Ideale $\mathfrak{B}$ auf[^15], so daß die (nach Hilfssatz I) reduzierten Darstellungen enstehen:

$$
\mathfrak{M}=[\mathfrak{B}_{11}\ldots\mathfrak{B}_{1\lambda_1};\;\ldots;\;
\mathfrak{B}_{\sigma1}\ldots\mathfrak{B}_{\sigma\lambda_\sigma}];
\qquad
\mathfrak{N}_i=[\mathfrak{B}_{i1}\ldots\mathfrak{B}_{i\lambda_i}].
$$ {#f17}

[]{#b36} Es sei nun $\mathfrak{M}=[\mathfrak{N}_i^*,\mathfrak{L}_i]$ reduziert in bezug auf $\mathfrak{N}_i^*$, und $\mathfrak{N}_i^*$ ein *echter* Teiler von $\mathfrak{N}_i$. Nach Hilfssatz II wird:

$$
\mathfrak{N}_i=[\mathfrak{N}_i^*,(\mathfrak{N}_i,\mathfrak{L}_i)];
$$ {#f18}

[]{#b37 .cont} und diese Darstellung ist notwendig reduziert in bezug auf $\mathfrak{N}_i^*$, da sich sonst $\mathfrak{N}_i^*$ auch in $\mathfrak{M}$ durch einen echten Teiler ersetzen ließe. Man ersetze nun gegebenenfalls auch $(\mathfrak{N}_i,\mathfrak{L}_i)$ durch einen echten Teiler, so daß eine reduzierte Darstellung für $\mathfrak{N}_i$ entsteht. Löst man jetzt die beiden Komponenten von $\mathfrak{N}_i$ in irreduzible Ideale auf, so setzt sich die Anzahl $\lambda_i$ der irreduziblen Ideale von $\mathfrak{N}_i$ additiv aus der der Komponenten zusammen; die Anzahl der dem echten Teiler $\mathfrak{N}_i^*$ entsprechenden irreduziblen Ideale wird also notwendig kleiner als $\lambda_i$. Dann führt aber auch die Auflösung von $\mathfrak{M}=[\mathfrak{N}_i^*,\mathfrak{L}]$ in irreduzible Ideale zu weniger als $\sum_i\lambda_i$ Ideale, im *Widerspruch mit der Anzahlgleichheit*. Als Spezialfall $\sigma=2$ folgt noch, daß die Darstellung $\mathfrak{M}=[\mathfrak{N}_i,\mathfrak{L}_i]$ auch in bezug auf das Komplement $\mathfrak{L}_i$ reduziert ist.

[^14]: Satz III entspricht dem Übergang von den Moduln zu den Restgruppen in den Arbeiten von Schmeidler und Noether-Schmeidler (vgl. die Einleitung). Es entspricht $\mathfrak{A}$ der Restgruppe, $\mathfrak{N}_1$ und $\mathfrak{N}_2$ den Untergruppen, in welche die Restgruppe zerlegt wird.

[^15]: Darunter ist immer eine kürzeste, also reduzierte Darstellung durch die $\mathfrak{B}$ zu verstehen.
