---
work: noether-idealtheorie
section: 5
title: "§ 4. Primäre Ideale. Eindeutigkeit der zugehörigen Primideale bei zwei verschiedenen Zerlegungen in irreduzible Ideale"
lang: deu
---

[]{#b1} Es handelt sich im folgenden um den Zusammenhang zwischen primären und irreduziblen Idealen.

[]{#b2} *Definition III. Ein Ideal $\mathfrak{Q}$ heißt primär, wenn aus $a\cdot b\equiv0(\mathfrak{Q})$; $a\not\equiv0(\mathfrak{Q})$ notwendig folgt: $b^\varkappa\equiv0(\mathfrak{Q})$, wo der Exponent $\varkappa$ eine endliche Zahl ist.*

[]{#b3} Die Definition läßt sich auch so aussprechen: Ist ein Produkt $a\cdot b$ durch $\mathfrak{Q}$ teilbar, so ist entweder ein Faktor teilbar oder eine Potenz jedes Faktors. *Ist insbesondere $\varkappa$ stets gleich 1, so heißt das Ideal ein Primideal.*

[]{#b4} []{.pb n=38}Aus der Definition des primären (bzw. Prim-) Ideals folgt vermöge der Basisexistenz die nur von Produkten von Idealen[^16] handelnde

[]{#b5} *Definition IIIa. Ein Ideal $\mathfrak{Q}$ heißt primär, wenn aus $\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{Q})$; $\mathfrak{A}\not\equiv0(\mathfrak{Q})$ notwendig folgt: $\mathfrak{B}^\lambda\equiv0(\mathfrak{Q})$. Ist $\lambda$ stets gleich 1, so heißt das Ideal ein Primideal. Für ein Primideal $\mathfrak{P}$ folgt also aus $\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{P})$, $\mathfrak{A}\not\equiv0(\mathfrak{P})$ stets $\mathfrak{B}\equiv0(\mathfrak{P})$.*

[]{#b6} Da nämlich in IIIa für $\mathfrak{A}=(a)$, $\mathfrak{B}=(b)$ die Definition III als Spezialfall enthalten ist, ist jedes nach IIIa primäre Ideal auch primär nach III. Sei umgekehrt $\mathfrak{Q}$ primär nach III, und sei die Voraussetzung von IIIa erfüllt: $\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{Q})$, so daß also entweder $\mathfrak{A}\equiv0(\mathfrak{Q})$ folgt, oder aber daß es mindestens eine Größe $a\equiv0(\mathfrak{A})$ gibt, so daß $a\cdot\mathfrak{B}\equiv0(\mathfrak{Q})$, $a\not\equiv0(\mathfrak{Q})$ wird. Ist nun $b_1\ldots b_r$ eine Idealbasis von $\mathfrak{B}$, so kommt nach Definition III, da $a\cdot b_i\equiv0(\mathfrak{Q})$ wird:

$$
b_1^{\varkappa_1}\equiv0(\mathfrak{Q});\quad\ldots;\quad
b_r^{\varkappa_r}\equiv0(\mathfrak{Q}).
$$ {#f1}

[]{#b7} Wegen $b=f_1b_1+\ldots+f_r b_r+n_1b_1+\ldots+n_r b_r$ wird also für $\lambda=\varkappa_1+\ldots+\varkappa_r$ das Produkt von je $\lambda$ Größen $b$ durch $\mathfrak{Q}$ teilbar, womit für nach III primäre Ideale das Erfülltsein der Definition IIIa bewiesen ist. Speziell für Primideale $\mathfrak{P}$ folgt aber aus: $a\cdot\mathfrak{B}\equiv0(\mathfrak{P})$, also auch $a\cdot b\equiv0(\mathfrak{P})$ für jedes $b\equiv0(\mathfrak{B})$ und $a\not\equiv0(\mathfrak{P})$, daß $b\equiv0(\mathfrak{P})$ und damit $\mathfrak{B}\equiv0(\mathfrak{P})$. Damit ist die Äquivalenz der beiden Definitionen gezeigt.

[]{#b8} Der Zusammenhang zwischen primären und Prim-Idealen wird hergestellt durch die Bemerkung, daß die Gesamtheit $\mathfrak{P}$ aller Elemente $p$ von der Eigenschaft, daß eine Potenz von $p$ durch $\mathfrak{Q}$ teilbar ist, ein *Primideal* bildet. Zunächst ist klar, daß $\mathfrak{P}$ ein Ideal ist; da neben $p_1$ und $p_2$ auch $a p_1$ und $(p_1-p_2)$ die genannte Eigenschaft zukommt. Nach dem bei der Definition von IIIa angewandten Basisschluß ergibt sich ferner die Existenz einer Zahl $\lambda$, derart, daß $\mathfrak{P}^\lambda\equiv0(\mathfrak{Q})$ wird.

[]{#b9} Sei jetzt:

$$
a\cdot b\equiv0(\mathfrak{P});\qquad a\not\equiv0(\mathfrak{P}),
$$ {#f2}

[]{#b10 .cont} so kommt nach der Definition von $\mathfrak{P}$:

$$
a^\lambda\cdot b^\lambda\equiv0(\mathfrak{Q});\qquad a^\lambda\not\equiv0(\mathfrak{Q});
$$ {#f3}

[]{#b11 .cont} also nach der Definition von $\mathfrak{Q}$:

$$
b^{\lambda\varkappa}\equiv0(\mathfrak{Q})\qquad\text{und folglich}\qquad b\equiv0(\mathfrak{P}),
$$ {#f4}

[]{#b12 .cont} womit $\mathfrak{P}$ *als Primideal nachgewiesen ist*. $\mathfrak{P}$ ist auch definiert als größter gemeinsamer Teiler aller Ideale $\mathfrak{B}$ von der Eigenschaft, daß eine Potenz von $\mathfrak{B}$ durch $\mathfrak{Q}$ teilbar ist. Denn jedes solche $\mathfrak{B}$ ist nach Definition []{.pb n=39}durch $\mathfrak{P}$ teilbar; also auch der größte gemeinsame Teiler $\mathfrak{D}$ dieser $\mathfrak{B}$. Umgekehrt ist $\mathfrak{P}$ selbst ein Ideal $\mathfrak{B}$, also durch $\mathfrak{D}$ teilbar, womit $\mathfrak{P}=\mathfrak{D}$ erwiesen ist. $\mathfrak{P}$ ist also ein Primideal, das Teiler von $\mathfrak{Q}$ ist und von dem eine Potenz durch $\mathfrak{Q}$ teilbar ist; durch diese Eigenschaft ist es eindeutig definiert. Denn aus:

$$
\mathfrak{Q}\equiv0(\mathfrak{P});\qquad \mathfrak{P}^\lambda\equiv0(\mathfrak{Q});
\qquad
\mathfrak{Q}\equiv0(\bar{\mathfrak{P}});\qquad \bar{\mathfrak{P}}^{\mu}\equiv0(\mathfrak{Q})
$$ {#f5}

[]{#b13 .cont} folgt:

$$
\mathfrak{P}^\lambda\equiv0(\bar{\mathfrak{P}});\qquad
\bar{\mathfrak{P}}^{\mu}\equiv0(\mathfrak{P});
$$ {#f6}

[]{#b14 .cont} also nach der Eigenschaft der Primideale:

$$
\mathfrak{P}\equiv0(\bar{\mathfrak{P}});\qquad
\bar{\mathfrak{P}}\equiv0(\mathfrak{P});\qquad
\mathfrak{P}=\bar{\mathfrak{P}}.
$$ {#f7}

[]{#b15 .cont} Zusammenfassend haben wir

[]{#b16} *Satz V. Zu jedem primären Ideal $\mathfrak{Q}$ existiert ein und nur ein Primideal $\mathfrak{P}$, das Teiler von $\mathfrak{Q}$ ist und von dem eine Potenz durch $\mathfrak{Q}$ teilbar ist; $\mathfrak{P}$ soll als „zugehöriges Primideal“ bezeichnet werden*[^17]. *$\mathfrak{P}$ ist definiert als größter gemeinsamer Teiler aller Ideale $\mathfrak{B}$ von der Eigenschaft, daß eine Potenz von $\mathfrak{B}$ durch $\mathfrak{Q}$ teilbar ist. Ist $\varrho$ die kleinste Zahl derart, daß $\mathfrak{P}^\varrho\equiv0(\mathfrak{Q})$, so soll $\varrho$ als Exponent von $\mathfrak{Q}$ bezeichnet werden*[^18].

[]{#b17} Wir beweisen jetzt, als Zusammenhang zwischen primär und irreduzibel:

[]{#b18} *Satz VI. Jedes nichtprimäre Ideal ist reduzibel; m. a. W.: jedes irreduzible Ideal ist primär*[^19].

[]{#b19} Es sei $\mathfrak{K}$ ein *nichtprimäres* Ideal, so daß nach Definition III mindestens ein Größenpaar $a,b$ existiert, derart, daß

$$
a\cdot b\equiv0(\mathfrak{K});\qquad
a\not\equiv0(\mathfrak{K});\qquad
b^\varkappa\not\equiv0(\mathfrak{K})\quad\text{für jedes }\varkappa. \tag{3}
$$ {#f8}

[]{#b20 .cont} []{.pb n=40}Wir bilden nun die beiden Ideale:

$$
\mathfrak{L}_0=(\mathfrak{K},a);\qquad \mathfrak{N}_0=(\mathfrak{K},b),
$$ {#f9}

[]{#b21 .cont} die nach (3) echte Teiler von $\mathfrak{K}$ sind und für die nach (3) gilt:

$$
\mathfrak{L}_0\cdot\mathfrak{N}_0\equiv0(\mathfrak{K}). \tag{4}
$$ {#f10}

[]{#b22 .cont} Für die Elemente $f$ des kleinsten gemeinsamen Vielfachen $\mathfrak{K}_0=[\mathfrak{L}_0,\mathfrak{N}_0]$ gilt nun die Alternative:

[]{#b23} *Entweder* es folgt aus

$$
f\equiv0(\mathfrak{L}_0);\qquad f\equiv0(\mathfrak{N}_0),
\qquad\text{d. h.}\qquad f\equiv a_1\cdot b\;(\mathfrak{K})
$$ {#f11}

[]{#b24 .cont} stets eine Darstellung:

$$
f\equiv l_0\cdot b\;(\mathfrak{K});\qquad l_0\equiv0(\mathfrak{L}_0);
$$ {#f12}

[]{#b25 .cont} also nach (4): $f\equiv0(\mathfrak{K})$, somit $\mathfrak{K}_0\equiv0(\mathfrak{K})$, und wegen $\mathfrak{K}\equiv0(\mathfrak{K}_0)$ auch $\mathfrak{K}=\mathfrak{K}_0$, womit $\mathfrak{K}$ als *reduzibel* nachgewiesen ist.

[]{#b26} *Oder* es gibt mindestens ein $f\equiv0(\mathfrak{K}_0)$, für das kein solches $l_0$ existiert. Wir bilden dann mit dem zu diesem $f$ gehörigen $a_1$:

$$
\mathfrak{L}_1=(\mathfrak{L}_0,a_1)=(\mathfrak{K},a,a_1);\qquad
\mathfrak{N}_1=(\mathfrak{K},b^2).
$$ {#f13}

[]{#b27 .cont} Dann wird wegen $a_1\cdot b\equiv0(\mathfrak{L}_0)$ nach (4) auch:

$$
\mathfrak{L}_1\cdot\mathfrak{N}_1\equiv0(\mathfrak{K}); \tag{4'}
$$ {#f14}

[]{#b28 .cont} und $\mathfrak{L}_1$ wird ein *echter* Teiler von $\mathfrak{L}_0$.

[]{#b29} Für die Elemente $f$ von $\mathfrak{K}_1=[\mathfrak{L}_1,\mathfrak{N}_1]$ gilt die gleiche Alternative:

[]{#b30} *Entweder* es folgt aus

$$
f\equiv0(\mathfrak{L}_1);\qquad f\equiv0(\mathfrak{N}_1);
$$ {#f15}

[]{#b30a .cont} d. h.: $f\equiv a_2\cdot b^2\;(\mathfrak{K})$ stets:

$$
f\equiv l_1\cdot b^2;\qquad l_1\equiv0(\mathfrak{L}_1);
$$ {#f16}

[]{#b31 .cont} und damit nach (4'):

$$
\mathfrak{K}=\mathfrak{K}_1.
$$ {#f16a}

[]{#b32} *Oder* für mindestens ein $f$ gibt es kein solches $l_1$, was zur Bildung von $\mathfrak{L}_2=(\mathfrak{L}_1,a_2)$, $\mathfrak{N}_2=(\mathfrak{K},b^{2^2})$ führt; mit $\mathfrak{L}_2\cdot\mathfrak{N}_2\equiv0(\mathfrak{K})$, wo $\mathfrak{L}_2$ ein *echter* Teiler von $\mathfrak{L}_1$ ist. — So fortfahrend, definieren wir allgemein:

$$
\mathfrak{L}_0=(\mathfrak{K},a);\quad
\mathfrak{L}_1=(\mathfrak{L}_0,a_1);\quad\ldots;\quad
\mathfrak{L}_\nu=(\mathfrak{L}_{\nu-1},a_\nu);\quad\ldots;
$$ {#f17}

$$
\mathfrak{N}_0=(\mathfrak{K},b);\quad
\mathfrak{N}_1=(\mathfrak{K},b^2);\quad\ldots;\quad
\mathfrak{N}_\nu=(\mathfrak{K},b^{2^\nu});\quad\ldots,
$$ {#f18}

[]{#b33 .cont} wo die $a_i$ dadurch definiert sind, daß es ein $f$ gibt, derart, daß

$$
f\equiv0(\mathfrak{L}_{i-1});\qquad f\equiv0(\mathfrak{N}_{i-1}),
$$ {#f19}

[]{#b33a .cont} d. h.

$$
f\equiv a_i\cdot b^{2^{i-1}}\;(\mathfrak{K});
\qquad\text{aber}\qquad a_i\not\equiv0(\mathfrak{L}_{i-1})
$$ {#f20}

[]{#b34 .cont} wird. Danach wird allgemein $\mathfrak{L}_i\cdot\mathfrak{N}_i\equiv0(\mathfrak{K})$, $\mathfrak{N}_i$ nach (3) ein *echter* Teiler []{.pb n=41}von $\mathfrak{K}$, und $\mathfrak{L}_i$ ein *echter* Teiler von $\mathfrak{L}_{i-1}$. Nach Satz I von der endlichen Kette muß also die *Kette der $\mathfrak{L}$ im Endlichen, etwa mit $\mathfrak{L}_n$, abbrechen*. Für jedes $f\equiv0(\mathfrak{L}_n)$; $f\equiv0(\mathfrak{N}_n)$ wird also $f\equiv l_n\cdot b^{2^n}\;(\mathfrak{K})$ mit $l_n\equiv0(\mathfrak{L}_n)$, und folglich kommt nach dem obigen Schluß: $\mathfrak{K}=[\mathfrak{L}_n,\mathfrak{N}_n]$, *womit $\mathfrak{K}$ als reduzibel nachgewiesen ist*.

[]{#b35} Aus dem eben Bewiesenen ergibt sich die *Eindeutigkeit der zugehörigen Primideale* wie folgt:

[]{#b36} Es seien

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]=[\mathfrak{D}_1\ldots\mathfrak{D}_k]
$$ {#f21}

[]{#b37 .cont} zwei kürzeste, also reduzierte Darstellungen von $\mathfrak{M}$ als kleinstes gemeinsames Vielfaches von irreduziblen Idealen, deren Anzahl nach Satz IV übereinstimmt. Dann sind nach diesem Satz auch die dort auftretenden Zwischendarstellungen (wo, wie dort bemerkt, der Index $j_i=i$ gesetzt werden kann):

$$
\mathfrak{M}=[\mathfrak{D}_1\ldots\mathfrak{D}_{i-1}\mathfrak{B}_i\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]
=[\mathfrak{D}_1\ldots\mathfrak{D}_{i-1}\mathfrak{D}_i\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]
=[\bar{\mathfrak{A}}_i,\mathfrak{B}_i]=[\bar{\mathfrak{A}}_i,\mathfrak{D}_i]
$$ {#f22}

[]{#b38 .cont} kürzeste Darstellungen. Es kommt also:

$$
\bar{\mathfrak{A}}_i\cdot\mathfrak{B}_i\equiv0(\mathfrak{D}_i),\qquad \bar{\mathfrak{A}}_i\not\equiv0(\mathfrak{D}_i);
\qquad
\bar{\mathfrak{A}}_i\cdot\mathfrak{D}_i\equiv0(\mathfrak{B}_i),\qquad \bar{\mathfrak{A}}_i\not\equiv0(\mathfrak{B}_i).
$$ {#f23}

[]{#b39 .cont} Da nun nach Satz VI die irreduziblen Ideale $\mathfrak{B}_i$ und $\mathfrak{D}_i$ primär sind, folgt daraus die Existenz zweier Zahlen $\lambda_i$ und $\mu_i$, derart, daß

$$
\mathfrak{B}_i^{\lambda_i}\equiv0(\mathfrak{D}_i);\qquad
\mathfrak{D}_i^{\mu_i}\equiv0(\mathfrak{B}_i). \tag{5}
$$ {#f24}

[]{#b40 .cont} Bezeichnen nun $\mathfrak{P}_i$ bzw. $\bar{\mathfrak{P}}_i$ die zugehörigen Primideale von $\mathfrak{B}_i$ bzw. $\mathfrak{D}_i$; also $\mathfrak{P}_i^{\varrho_i}\equiv0(\mathfrak{B}_i)$; $\bar{\mathfrak{P}}_i^{\sigma_i}\equiv0(\mathfrak{D}_i)$, so kommt nach (5):

$$
\mathfrak{P}_i^{\lambda_i\varrho_i}\equiv0(\bar{\mathfrak{P}}_i);
\qquad
\bar{\mathfrak{P}}_i^{\mu_i\sigma_i}\equiv0(\mathfrak{P}_i),
$$ {#f25}

[]{#b41 .cont} und daraus nach der Eigenschaft der Primideale:

$$
\mathfrak{P}_i\equiv0(\bar{\mathfrak{P}}_i);
\qquad
\bar{\mathfrak{P}}_i\equiv0(\mathfrak{P}_i);
\qquad
\mathfrak{P}_i=\bar{\mathfrak{P}}_i.
$$ {#f26}

[]{#b42 .cont} Damit ist bewiesen:

[]{#b43} *Satz VII. Bei zwei verschiedenen kürzesten Darstellungen eines Ideals als kleinstes gemeinsames Vielfaches von irreduziblen Idealen stimmen die zugehörigen Primideale, unter denen auch gleiche*[^20] *und zwar bei jeder Zerlegung gleich oft auftreten können, überein. Die Ideale selbst lassen sich folglich auf mindestens eine Art derart paarweise zuordnen, daß jeweils eine Potenz des einen Ideals $\mathfrak{B}_i$ durch das zugeord[]{.pb n=42}nete $\mathfrak{D}_i$ teilbar ist und umgekehrt. Ihre Anzahl stimmt nach Satz IV überein*[^21].

[^16]: Unter dem Produkte $\mathfrak{A}\cdot\mathfrak{B}$ zweier Ideale wird, wie üblich, das aus der Gesamtheit der Größen $a\cdot b$ und ihren endlichen Summen bestehende Ideal verstanden.

[^17]: Daß die Umkehrung nicht gilt, zeigt das Beispiel $\mathfrak{M}=(x^2,xy)$. Das Primideal $(x)$ erfüllt alle Bedingungen, aber $\mathfrak{M}$ ist nicht primär.

[^18]: Daß im allgemeinen nicht, wie im Bereich der ganzen rationalen, bzw. algebraischen Zahlen, $\mathfrak{P}^\varrho=\mathfrak{Q}$ wird, zeigt das Beispiel: $\mathfrak{Q}=(x^2,y)$; $\mathfrak{P}=(x,y)$; $\mathfrak{P}^2=(x^2,xy,y^2)\equiv0(\mathfrak{Q})$; aber $\mathfrak{Q}\not\equiv0(\mathfrak{P}^2)$; also $\mathfrak{Q}$ von $\mathfrak{P}^2$ verschieden.

[^19]: Daß hier die Umkehrung nicht gilt, zeigt etwa das Beispiel: $\mathfrak{Q}=(x^2,xy,y^\lambda)=[(x^2,y),(x,y^\lambda)]$, wo $\lambda\geqq2$. Hier ist $\mathfrak{Q}$ primär, aber reduzibel. (Daß $\mathfrak{Q}$ primär ist, folgt daraus, daß es alle Potenzprodukte $\lambda$-ter Dimension von $x,y$ enthält; für jedes Polynom ohne konstantes Glied ist also eine Potenz durch $\mathfrak{Q}$ teilbar. Enthält aber in $a\cdot b\equiv0(\mathfrak{Q})$ das Polynom $b$ ein konstantes Glied — also $b^\varkappa\not\equiv0(\mathfrak{Q})$ für jedes $\varkappa$ —, so muß, da wegen der Homogenität der Basispolynome von $\mathfrak{Q}$ jeder homogene Bestandteil von $a\cdot b$ durch $\mathfrak{Q}$ teilbar ist, $a$ durch $\mathfrak{Q}$ teilbar sein.)

[^20]: Das zeigt etwa das Beispiel von $^{19)}$: $(x^2,xy,y^\lambda)=[(x^2,y),(x,y^\lambda)]$, wo $\lambda\geqq2$. Die beiden zugehörigen Primideale sind hier: $(x,y)$.

[^21]: Für die Eindeutigkeit der unter den irreduziblen Idealen enthaltenen „isolierten“ Ideale vgl. § 7.
