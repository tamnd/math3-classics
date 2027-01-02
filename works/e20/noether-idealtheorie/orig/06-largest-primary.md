---
work: noether-idealtheorie
section: 6
title: "§ 5. Darstellung eines Ideals als kleinstes gemeinsames Vielfaches von größten primären Idealen. Eindeutigkeit der zugehörigen Primideale"
lang: deu
---

[]{#b1} *Definition IV. Eine kürzeste Darstellung $\mathfrak{M}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_\alpha]$ soll als kleinstes gemeinsames Vielfaches von größten primären Idealen bezeichnet werden, wenn alle $\mathfrak{Q}$ primär sind, aber das kleinste gemeinsame Vielfache zweier $\mathfrak{Q}$ nicht mehr primär ist.*

[]{#b2} Daß mindestens eine solche Darstellung stets existiert, folgt aus der Darstellung von $\mathfrak{M}$ als kleinstes gemeinsames Vielfaches von irreduziblen Idealen. Denn diese Ideale sind primär; entweder liegt nun schon eine Darstellung durch größte primäre vor, oder aber das kleinste gemeinsame Vielfache irgend zweier Ideale wird wieder primär. Da hier die Anzahl der Ideale um eins abgenommen hat, führt die Wiederholung des Verfahrens nach endlich vielen Schritten zu der gewünschten Darstellung.

[]{#b3} Diese Darstellung ist nach Hilfssatz IV reduziert. Umgekehrt entsteht jede reduzierte Darstellung durch größte primäre Ideale auf diese Art, wie die Auflösung der $\mathfrak{Q}$ in irreduzible Ideale zeigt.

[]{#b4} Um hier aus Satz VII einen entsprechenden Eindeutigkeitssatz zu folgern, ist der Zusammenhang mit den zugehörigen Primidealen zu untersuchen nach

[]{#b5} *Satz VIII. Besitzen die primären Ideale $\mathfrak{N}_1,\mathfrak{N}_2,\ldots,\mathfrak{N}_\lambda$ alle dasselbe zugehörige Primideal $\mathfrak{P}$, so ist auch ihr kleinstes gemeinsames Vielfaches $\mathfrak{Q}=[\mathfrak{N}_1,\mathfrak{N}_2,\ldots,\mathfrak{N}_\lambda]$ primär und hat $\mathfrak{P}$ zum zugehörigen Primideal. Ist umgekehrt $\mathfrak{Q}=[\mathfrak{N}_1\ldots\mathfrak{N}_\lambda]$ eine reduzierte Darstellung für das primäre Ideal $\mathfrak{Q}$, so sind alle $\mathfrak{N}_i$ primär und besitzen als zugehöriges Primideal das zugehörige Primideal $\mathfrak{P}$ von $\mathfrak{Q}$.*

[]{#b6} Zum Nachweis des ersten Teiles der Behauptung sei zunächst bemerkt, daß aus $\mathfrak{P}^{\varrho_i}\equiv0(\mathfrak{N}_i)$ für jedes $i$ auch folgt: $\mathfrak{P}^\tau\equiv0(\mathfrak{Q})$, wo $\tau$ den größten der Indizes $\varrho_i$ bedeutet. Da $\mathfrak{P}$ ferner auch Teiler von $\mathfrak{Q}$ ist, ist $\mathfrak{P}$ notwendig das zugehörige Primideal, wenn $\mathfrak{Q}$ primär ist. Aus

$$
\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{Q});\qquad
\mathfrak{B}^k\not\equiv0(\mathfrak{Q})\quad\text{(für jedes }k)
$$ {#f1}

[]{#b7 .cont} folgt somit

$$
\mathfrak{B}\not\equiv0(\mathfrak{P});
\quad\text{also}\quad
\mathfrak{B}^k\not\equiv(\mathfrak{N}_i)\quad\text{(für jedes }k);
$$ {#f2}

[]{#b8 .cont} und somit $\mathfrak{A}\equiv0(\mathfrak{N}_i)$; also $\mathfrak{A}\equiv0(\mathfrak{Q})$, womit $\mathfrak{Q}$ als primär, $\mathfrak{P}$ als zugehöriges Primideal erwiesen ist.

[]{#b9} []{.pb n=43}Sei umgekehrt vorerst

$$
\mathfrak{Q}=[\mathfrak{N}_1\ldots\mathfrak{N}_\lambda]=[\mathfrak{N}_i,\mathfrak{L}_i]
$$ {#f3}

[]{#b10 .cont} eine kürzeste Darstellung von $\mathfrak{Q}$ durch *primäre* Ideale $\mathfrak{N}_i$ und seien jeweils $\mathfrak{P}_i$ die zugehörigen Primideale. Aus

$$
\mathfrak{L}_i\cdot\mathfrak{N}_i\equiv0(\mathfrak{Q});\qquad
\mathfrak{L}_i\not\equiv0(\mathfrak{Q})
$$ {#f4}

[]{#b11 .cont} (wegen der kürzesten Darstellung) kommt dann:

$$
\mathfrak{N}_i^{\sigma_i}\equiv0(\mathfrak{Q});\qquad
\text{oder}\qquad
\mathfrak{P}_i^{\varrho_i\sigma_i}\equiv0(\mathfrak{Q}).
$$ {#f5}

[]{#b12} Da $\mathfrak{P}_i$ zugleich Teiler von $\mathfrak{Q}$ ist, stimmt also $\mathfrak{P}_i$ für jedes $i$ mit dem zugehörigen Primideal $\mathfrak{P}$ von $\mathfrak{Q}$ überein.

[]{#b13} Es ist noch zu zeigen, daß bei *jeder reduzierten* Darstellung $\mathfrak{Q}=[\mathfrak{N}_1\ldots\mathfrak{N}_\lambda]$ die $\mathfrak{N}_i$ primär sind[^22]. Dazu löse man die $\mathfrak{N}_i$ in ihre irreduziblen Ideale $\mathfrak{B}$ auf; in der so entstehenden *kürzesten* Darstellung $\mathfrak{Q}=[\mathfrak{B}_1\ldots\mathfrak{B}_\mu]$ ist dann jedes Ideal primär und besitzt nach dem eben Bewiesenen $\mathfrak{P}$ als zugehöriges Primideal. Dann gilt aber nach dem oben bewiesenen ersten Teil des Satzes das gleiche für jedes $\mathfrak{N}_i$, womit *Satz* VIII *vollständig bewiesen ist*.

[]{#b14} *Zusatz.* Hieraus folgt noch, daß ein *Primideal notwendig irreduzibel* ist. Denn aus der reduzierten Darstellung $\mathfrak{P}=[\mathfrak{N},\mathfrak{L}]$ kommt nach Satz VIII: $\mathfrak{N}\equiv0(\mathfrak{P})$; also wegen $\mathfrak{P}\equiv0(\mathfrak{N})$ auch $\mathfrak{P}=\mathfrak{N}$ und ebenso $\mathfrak{P}=\mathfrak{L}$. Die Irreduzibilität von $\mathfrak{P}$ ergibt sich auch direkt: denn aus $\mathfrak{P}=[\mathfrak{N},\mathfrak{L}]$ folgt: $\mathfrak{N}\cdot\mathfrak{L}\equiv0(\mathfrak{P})$; $\mathfrak{N}\not\equiv(\mathfrak{P})$; $\mathfrak{L}\not\equiv0(\mathfrak{P})$ im Widerspruch zu der Definitionseigenschaft des Primideals.

[]{#b15} Seien jetzt

$$
\mathfrak{M}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_\alpha]=[\bar{\mathfrak{Q}}_1\ldots\bar{\mathfrak{Q}}_\beta]
$$ {#f6}

[]{#b16 .cont} zwei reduzierte Darstellungen von $\mathfrak{M}$ als kleinstes gemeinsames Vielfaches von größten primären Idealen. Indem man die $\mathfrak{Q}$ in ihre irreduziblen Ideale $\mathfrak{B}$, die $\bar{\mathfrak{Q}}$ entsprechend in die irreduziblen Ideale $\mathfrak{D}$ auflöst, kommen zwei reduzierte Darstellungen für $\mathfrak{M}$ als kleinstes gemeinsames Vielfaches von irreduziblen Idealen, bei denen nach Satz VII sowohl die Anzahl der Komponenten wie die zugehörigen Primideale übereinstimmen. Nach Satz VIII besitzen dabei alle bei einem festem $\mathfrak{Q}_i$ auftretenden irreduziblen Ideale $\mathfrak{B}$ *dasselbe zugehörige Primideal* $\mathfrak{P}_i$; während das zu $\mathfrak{Q}_k$ gehörige $\mathfrak{P}_k$ notwendig davon verschieden ist, da sonst nach Satz VIII keine Darstellung []{.pb n=44}durch größte primäre Ideale vorläge. Die Anzahl $\alpha$ der $\mathfrak{Q}$ ist also gleich der Anzahl der verschiedenen zugehörigen Primideale $\mathfrak{P}$ der $\mathfrak{B}$; diese verschiedenen $\mathfrak{P}$ bilden die zugehörigen Primideale der $\mathfrak{Q}$. Das gleiche gilt von den $\bar{\mathfrak{Q}}$ in bezug auf ihre Auflösung in die $\mathfrak{D}$. Aus Satz VII folgt also die *Anzahlgleichheit der $\mathfrak{Q}$ und $\bar{\mathfrak{Q}}$*, und das *Übereinstimmen ihrer zugehörigen Primideale*. Zugleich zeigt sich, daß die am Anfang des Paragraphen angegebene Zusammenfassung der irreduziblen Ideale zu größten primären darin besteht, alle mit demselben zugehörigen Primideal, und nur diese, zusammenzufassen. Satz VIII zeigt weiter die Irreduzibilitätseigenschaft der größten primären Ideale: Sie lassen keine reduzierte Darstellung als kleinstes gemeinsames Vielfaches von größten primären zu.

[]{#b17} Zusamenfassend ist bewiesen:

[]{#b18} *Satz IX. Bei zwei reduzierten Darstellungen eines Ideals als kleinstes gemeinsames Vielfaches von größten primären Idealen stimmen die Anzahl der Komponenten und die zugehörigen Primideale, die alle voneinander verschieden sind, überein.* M. a. W.: *Jedem $\mathfrak{Q}$ läßt sich eineindeutig ein $\bar{\mathfrak{Q}}$ zuordnen, derart, daß eine Potenz von $\mathfrak{Q}$ durch $\bar{\mathfrak{Q}}$ teilbar ist, und umgekehrt*[^23]. — *Die $\mathfrak{Q}$ und $\bar{\mathfrak{Q}}$ haben Irreduzibilitätseigenschaft in bezug auf die Zerlegung in größte primäre Ideale.*

[]{#b19} *Zusatz.* Es sei bemerkt, daß Satz IX im wesentlichen erhalten bleibt, wenn man anstatt reduzierter nur *kürzeste* Darstellung voraussetzt. Ist dann etwa $\mathfrak{M}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_i^*\ldots\mathfrak{Q}_\alpha]$ reduziert in bezug auf $\mathfrak{Q}_i^*$, und $\mathfrak{Q}_i^*$ ein echter Teiler von $\mathfrak{Q}_i$, $\mathfrak{L}_i$ das Komplement von $\mathfrak{Q}_i$, so kommt nach Hilfssatz IV: $\mathfrak{Q}_i=[\mathfrak{Q}_i^*,(\mathfrak{L}_i,\mathfrak{Q}_i)]$; und diese Darstellung ist reduziert in bezug auf $\mathfrak{Q}_i^*$. Nach Satz VIII, bei dessen Anwendung nötigenfalls $(\mathfrak{L}_i,\mathfrak{Q}_i)$ durch einen echten Teiler zu ersetzen ist, ist also $\mathfrak{Q}_i^*$ primär und hat dasselbe zugehörige Primideal $\mathfrak{P}_i$ wie $\mathfrak{Q}_i$. Die Fortsetzung des Verfahrens zeigt, daß jeder solchen Darstellung eine reduzierte durch größte primäre Ideale zugeordnet werden kann, derart, daß die Anzahl der Komponenten und die zugehörigen Primideale übereinstimmen. *Es gilt also auch bei kürzester Darstellung, daß bei zwei verschiedenen Darstellungen die Anzahl der Komponenten und die zugehörigen Primideale übereinstimmen.*

[]{#b20} Die derart *eindeutig* definierten zugehörigen, voneinander verschiedenen Primideale sollen kurz als „*die zugehörigen Primideale von $\mathfrak{M}$*“ bezeichnet werden.

[^22]: Daß hier die reduzierte Darstellung wesentlich ist, zeigt das Beispiel der nicht-reduzierten Darstellung: $\mathfrak{Q}=[x^2,xy,y^\lambda]=[(x^2,xy,y^2,yz),(x,y^\lambda)]$, wo $\lambda\geqq2$. Hier ist $(x^2,xy,y^2,yz)=[(x^2,y),(x,y^2,z)]$ nach dem oben Bewiesenen nicht primär; denn letztere Darstellung ist eine kürzeste durch primäre Ideale, aber die zugehörigen Primideale $(x,y)$ und $(x,y,z)$ sind verschieden. ($\mathfrak{Q}$ ist nach $^{19)}$ primär.)

[^23]: Ein Beispiel verschiedener Darstellungen ist das in $^{12)}$ zu Satz II gegebene: $(x^2,xy)=[(x),(x^2,\mu x+y)]$ für beliebiges $\mu$. Da die zugehörigen Primideale $\mathfrak{P}_1=(x)$; $\mathfrak{P}_2=(x,y)$ voneinander verschieden sind, handelt es sich um größte primäre Ideale. — Für die Eindeutigkeit der „isolierten“ größten primären Ideale vgl. § 7.
