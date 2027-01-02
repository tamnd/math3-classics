---
work: noether-idealtheorie
section: 5
title: "§ 4. Iđêan nguyên sơ. Tính duy nhất của các iđêan nguyên tố liên kết trong hai phân tích khác nhau thành iđêan bất khả quy"
lang: vi
translator: Claude Opus 5.6
source_hash: acd98f8858c17458
---

[]{#b1} Phần sau đây bàn về mối liên hệ giữa iđêan nguyên sơ và iđêan bất khả quy.

[]{#b2} *Định nghĩa III. Một iđêan $\mathfrak{Q}$ gọi là nguyên sơ, nếu từ $a\cdot b\equiv0(\mathfrak{Q})$; $a\not\equiv0(\mathfrak{Q})$ nhất thiết suy ra: $b^\varkappa\equiv0(\mathfrak{Q})$, trong đó số mũ $\varkappa$ là một số hữu hạn.*

[]{#b3} Cũng có thể phát biểu định nghĩa này như sau: nếu một tích $a\cdot b$ chia hết cho $\mathfrak{Q}$, thì hoặc một nhân tử cũng chia hết, hoặc một lũy thừa của mỗi nhân tử chia hết. *Đặc biệt, nếu $\varkappa$ luôn bằng 1, thì iđêan gọi là iđêan nguyên tố.*

[]{#b4} []{.pb n=38}Từ định nghĩa của iđêan nguyên sơ (hay nguyên tố), nhờ sự tồn tại của cơ sở, suy ra định nghĩa sau đây, chỉ nói về tích của các iđêan[^16]:

[]{#b5} *Định nghĩa IIIa. Một iđêan $\mathfrak{Q}$ gọi là nguyên sơ, nếu từ $\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{Q})$; $\mathfrak{A}\not\equiv0(\mathfrak{Q})$ nhất thiết suy ra: $\mathfrak{B}^\lambda\equiv0(\mathfrak{Q})$. Nếu $\lambda$ luôn bằng 1, thì iđêan gọi là iđêan nguyên tố. Vậy với một iđêan nguyên tố $\mathfrak{P}$, từ $\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{P})$, $\mathfrak{A}\not\equiv0(\mathfrak{P})$ luôn suy ra $\mathfrak{B}\equiv0(\mathfrak{P})$.*

[]{#b6} Thật vậy, vì IIIa chứa định nghĩa III như trường hợp riêng $\mathfrak{A}=(a)$, $\mathfrak{B}=(b)$, nên mọi iđêan nguyên sơ theo IIIa cũng nguyên sơ theo III. Ngược lại, giả sử $\mathfrak{Q}$ nguyên sơ theo III, và giả thiết của IIIa được thỏa: $\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{Q})$; khi đó hoặc $\mathfrak{A}\equiv0(\mathfrak{Q})$, hoặc có ít nhất một phần tử $a\equiv0(\mathfrak{A})$ sao cho $a\cdot\mathfrak{B}\equiv0(\mathfrak{Q})$, $a\not\equiv0(\mathfrak{Q})$. Nếu $b_1\ldots b_r$ là một cơ sở iđêan của $\mathfrak{B}$, thì vì $a\cdot b_i\equiv0(\mathfrak{Q})$, theo Định nghĩa III ta có:

$$
b_1^{\varkappa_1}\equiv0(\mathfrak{Q});\quad\ldots;\quad
b_r^{\varkappa_r}\equiv0(\mathfrak{Q}).
$$ {#f1}

[]{#b7} Do $b=f_1b_1+\ldots+f_r b_r+n_1b_1+\ldots+n_r b_r$, nên với $\lambda=\varkappa_1+\ldots+\varkappa_r$, tích của $\lambda$ phần tử $b$ bất kỳ chia hết cho $\mathfrak{Q}$; như vậy đã chứng minh rằng các iđêan nguyên sơ theo III thỏa Định nghĩa IIIa. Riêng với iđêan nguyên tố $\mathfrak{P}$, từ $a\cdot\mathfrak{B}\equiv0(\mathfrak{P})$, tức là $a\cdot b\equiv0(\mathfrak{P})$ với mọi $b\equiv0(\mathfrak{B})$, và từ $a\not\equiv0(\mathfrak{P})$, suy ra $b\equiv0(\mathfrak{P})$ và do đó $\mathfrak{B}\equiv0(\mathfrak{P})$. Vậy hai định nghĩa là tương đương.

[]{#b8} Mối liên hệ giữa iđêan nguyên sơ và iđêan nguyên tố được thiết lập nhờ nhận xét rằng tập hợp $\mathfrak{P}$ gồm mọi phần tử $p$ có tính chất là một lũy thừa của $p$ chia hết cho $\mathfrak{Q}$ lập thành một *iđêan nguyên tố*. Trước hết, rõ ràng $\mathfrak{P}$ là một iđêan, vì cùng với $p_1$ và $p_2$ thì $a p_1$ và $(p_1-p_2)$ cũng có tính chất ấy. Theo lập luận về cơ sở đã dùng cho định nghĩa IIIa, ta còn được sự tồn tại của một số $\lambda$ sao cho $\mathfrak{P}^\lambda\equiv0(\mathfrak{Q})$.

[]{#b9} Bây giờ giả sử

$$
a\cdot b\equiv0(\mathfrak{P});\qquad a\not\equiv0(\mathfrak{P}),
$$ {#f2}

[]{#b10 .cont} khi đó theo định nghĩa của $\mathfrak{P}$, ta có:

$$
a^\lambda\cdot b^\lambda\equiv0(\mathfrak{Q});\qquad a^\lambda\not\equiv0(\mathfrak{Q});
$$ {#f3}

[]{#b11 .cont} do đó theo định nghĩa của $\mathfrak{Q}$:

$$
b^{\lambda\varkappa}\equiv0(\mathfrak{Q})\qquad\text{và do đó}\qquad b\equiv0(\mathfrak{P}),
$$ {#f4}

[]{#b12 .cont} và như vậy $\mathfrak{P}$ *được chứng tỏ là iđêan nguyên tố*. $\mathfrak{P}$ cũng được định nghĩa là ước chung lớn nhất của mọi iđêan $\mathfrak{B}$ có tính chất là một lũy thừa của $\mathfrak{B}$ chia hết cho $\mathfrak{Q}$. Thật vậy, theo định nghĩa, mỗi $\mathfrak{B}$ như thế []{.pb n=39}đều chia hết cho $\mathfrak{P}$; do đó ước chung lớn nhất $\mathfrak{D}$ của các $\mathfrak{B}$ này cũng vậy. Ngược lại, chính $\mathfrak{P}$ là một iđêan $\mathfrak{B}$, nên chia hết cho $\mathfrak{D}$; vậy $\mathfrak{P}=\mathfrak{D}$. Do đó $\mathfrak{P}$ là một iđêan nguyên tố, là ước của $\mathfrak{Q}$ và có một lũy thừa chia hết cho $\mathfrak{Q}$; tính chất này xác định nó một cách duy nhất. Thật vậy, từ:

$$
\mathfrak{Q}\equiv0(\mathfrak{P});\qquad \mathfrak{P}^\lambda\equiv0(\mathfrak{Q});
\qquad
\mathfrak{Q}\equiv0(\bar{\mathfrak{P}});\qquad \bar{\mathfrak{P}}^{\mu}\equiv0(\mathfrak{Q})
$$ {#f5}

[]{#b13 .cont} suy ra:

$$
\mathfrak{P}^\lambda\equiv0(\bar{\mathfrak{P}});\qquad
\bar{\mathfrak{P}}^{\mu}\equiv0(\mathfrak{P});
$$ {#f6}

[]{#b14 .cont} do đó theo tính chất của iđêan nguyên tố:

$$
\mathfrak{P}\equiv0(\bar{\mathfrak{P}});\qquad
\bar{\mathfrak{P}}\equiv0(\mathfrak{P});\qquad
\mathfrak{P}=\bar{\mathfrak{P}}.
$$ {#f7}

[]{#b15 .cont} Tóm lại, ta có

[]{#b16} *Định lý V. Với mỗi iđêan nguyên sơ $\mathfrak{Q}$ tồn tại một và chỉ một iđêan nguyên tố $\mathfrak{P}$ là ước của $\mathfrak{Q}$ và có một lũy thừa chia hết cho $\mathfrak{Q}$; $\mathfrak{P}$ sẽ được gọi là “iđêan nguyên tố liên kết”*[^17]. *$\mathfrak{P}$ được định nghĩa là ước chung lớn nhất của mọi iđêan $\mathfrak{B}$ có tính chất là một lũy thừa của $\mathfrak{B}$ chia hết cho $\mathfrak{Q}$. Nếu $\varrho$ là số nhỏ nhất sao cho $\mathfrak{P}^\varrho\equiv0(\mathfrak{Q})$, thì $\varrho$ sẽ được gọi là số mũ của $\mathfrak{Q}$*[^18].

[]{#b17} Bây giờ ta chứng minh mối liên hệ giữa nguyên sơ và bất khả quy:

[]{#b18} *Định lý VI. Mọi iđêan không nguyên sơ đều khả quy; nói cách khác: mọi iđêan bất khả quy đều nguyên sơ*[^19].

[]{#b19} Giả sử $\mathfrak{K}$ là một iđêan *không nguyên sơ*; theo Định nghĩa III khi đó tồn tại ít nhất một cặp phần tử $a,b$ sao cho

$$
a\cdot b\equiv0(\mathfrak{K});\qquad
a\not\equiv0(\mathfrak{K});\qquad
b^\varkappa\not\equiv0(\mathfrak{K})\quad\text{với mọi }\varkappa. \tag{3}
$$ {#f8}

[]{#b20 .cont} []{.pb n=40}Bây giờ ta lập hai iđêan:

$$
\mathfrak{L}_0=(\mathfrak{K},a);\qquad \mathfrak{N}_0=(\mathfrak{K},b),
$$ {#f9}

[]{#b21 .cont} theo (3) chúng là ước thực sự của $\mathfrak{K}$, và cũng theo (3) ta có:

$$
\mathfrak{L}_0\cdot\mathfrak{N}_0\equiv0(\mathfrak{K}). \tag{4}
$$ {#f10}

[]{#b22 .cont} Với các phần tử $f$ của bội chung nhỏ nhất $\mathfrak{K}_0=[\mathfrak{L}_0,\mathfrak{N}_0]$, có hai khả năng sau:

[]{#b23} *Hoặc* từ

$$
f\equiv0(\mathfrak{L}_0);\qquad f\equiv0(\mathfrak{N}_0),
\qquad\text{tức là}\qquad f\equiv a_1\cdot b\;(\mathfrak{K})
$$ {#f11}

[]{#b24 .cont} luôn suy ra một biểu diễn:

$$
f\equiv l_0\cdot b\;(\mathfrak{K});\qquad l_0\equiv0(\mathfrak{L}_0);
$$ {#f12}

[]{#b25 .cont} do đó theo (4): $f\equiv0(\mathfrak{K})$, tức là $\mathfrak{K}_0\equiv0(\mathfrak{K})$, và vì $\mathfrak{K}\equiv0(\mathfrak{K}_0)$ nên $\mathfrak{K}=\mathfrak{K}_0$; như vậy $\mathfrak{K}$ được chứng tỏ là *khả quy*.

[]{#b26} *Hoặc* có ít nhất một $f\equiv0(\mathfrak{K}_0)$ mà không tồn tại $l_0$ nào như thế. Khi đó, với $a_1$ ứng với $f$ này, ta lập:

$$
\mathfrak{L}_1=(\mathfrak{L}_0,a_1)=(\mathfrak{K},a,a_1);\qquad
\mathfrak{N}_1=(\mathfrak{K},b^2).
$$ {#f13}

[]{#b27 .cont} Khi đó, vì $a_1\cdot b\equiv0(\mathfrak{L}_0)$, theo (4) ta cũng có:

$$
\mathfrak{L}_1\cdot\mathfrak{N}_1\equiv0(\mathfrak{K}); \tag{4'}
$$ {#f14}

[]{#b28 .cont} và $\mathfrak{L}_1$ là một ước *thực sự* của $\mathfrak{L}_0$.

[]{#b29} Với các phần tử $f$ của $\mathfrak{K}_1=[\mathfrak{L}_1,\mathfrak{N}_1]$ cũng có hai khả năng như vậy:

[]{#b30} *Hoặc* từ

$$
f\equiv0(\mathfrak{L}_1);\qquad f\equiv0(\mathfrak{N}_1);
$$ {#f15}

[]{#b30a .cont} tức là: $f\equiv a_2\cdot b^2\;(\mathfrak{K})$, luôn suy ra:

$$
f\equiv l_1\cdot b^2;\qquad l_1\equiv0(\mathfrak{L}_1);
$$ {#f16}

[]{#b31 .cont} và do đó theo (4'):

$$
\mathfrak{K}=\mathfrak{K}_1.
$$ {#f16a}

[]{#b32} *Hoặc* với ít nhất một $f$ không có $l_1$ nào như thế; điều này dẫn đến việc lập $\mathfrak{L}_2=(\mathfrak{L}_1,a_2)$, $\mathfrak{N}_2=(\mathfrak{K},b^{2^2})$; với $\mathfrak{L}_2\cdot\mathfrak{N}_2\equiv0(\mathfrak{K})$, trong đó $\mathfrak{L}_2$ là một ước *thực sự* của $\mathfrak{L}_1$. — Tiếp tục như vậy, ta định nghĩa tổng quát:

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

[]{#b33 .cont} trong đó các $a_i$ được xác định bởi điều kiện là có một $f$ sao cho

$$
f\equiv0(\mathfrak{L}_{i-1});\qquad f\equiv0(\mathfrak{N}_{i-1}),
$$ {#f19}

[]{#b33a .cont} tức là

$$
f\equiv a_i\cdot b^{2^{i-1}}\;(\mathfrak{K});
\qquad\text{nhưng}\qquad a_i\not\equiv0(\mathfrak{L}_{i-1})
$$ {#f20}

[]{#b34 .cont} Theo đó, nói chung $\mathfrak{L}_i\cdot\mathfrak{N}_i\equiv0(\mathfrak{K})$, $\mathfrak{N}_i$ theo (3) là một ước *thực sự* []{.pb n=41}của $\mathfrak{K}$, và $\mathfrak{L}_i$ là một ước *thực sự* của $\mathfrak{L}_{i-1}$. Vậy theo Định lý I về dây chuyền hữu hạn, *dây chuyền các $\mathfrak{L}$ phải dừng sau hữu hạn bước, chẳng hạn ở $\mathfrak{L}_n$*. Do đó với mọi $f\equiv0(\mathfrak{L}_n)$; $f\equiv0(\mathfrak{N}_n)$, ta có $f\equiv l_n\cdot b^{2^n}\;(\mathfrak{K})$ với $l_n\equiv0(\mathfrak{L}_n)$, và vì thế theo lập luận trên: $\mathfrak{K}=[\mathfrak{L}_n,\mathfrak{N}_n]$, *như vậy $\mathfrak{K}$ được chứng tỏ là khả quy*.

[]{#b35} Từ điều vừa chứng minh ta được *tính duy nhất của các iđêan nguyên tố liên kết* như sau:

[]{#b36} Giả sử

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]=[\mathfrak{D}_1\ldots\mathfrak{D}_k]
$$ {#f21}

[]{#b37 .cont} là hai biểu diễn ngắn nhất, do đó rút gọn, của $\mathfrak{M}$ thành bội chung nhỏ nhất của các iđêan bất khả quy; số của chúng bằng nhau theo Định lý IV. Khi đó theo định lý này, các biểu diễn trung gian xuất hiện ở đó (trong đó, như đã nhận xét, có thể đặt chỉ số $j_i=i$) cũng là biểu diễn ngắn nhất:

$$
\mathfrak{M}=[\mathfrak{D}_1\ldots\mathfrak{D}_{i-1}\mathfrak{B}_i\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]
=[\mathfrak{D}_1\ldots\mathfrak{D}_{i-1}\mathfrak{D}_i\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]
=[\bar{\mathfrak{A}}_i,\mathfrak{B}_i]=[\bar{\mathfrak{A}}_i,\mathfrak{D}_i]
$$ {#f22}

[]{#b38 .cont} Do đó ta có:

$$
\bar{\mathfrak{A}}_i\cdot\mathfrak{B}_i\equiv0(\mathfrak{D}_i),\qquad \bar{\mathfrak{A}}_i\not\equiv0(\mathfrak{D}_i);
\qquad
\bar{\mathfrak{A}}_i\cdot\mathfrak{D}_i\equiv0(\mathfrak{B}_i),\qquad \bar{\mathfrak{A}}_i\not\equiv0(\mathfrak{B}_i).
$$ {#f23}

[]{#b39 .cont} Vì theo Định lý VI các iđêan bất khả quy $\mathfrak{B}_i$ và $\mathfrak{D}_i$ là nguyên sơ, nên từ đó suy ra sự tồn tại của hai số $\lambda_i$ và $\mu_i$ sao cho

$$
\mathfrak{B}_i^{\lambda_i}\equiv0(\mathfrak{D}_i);\qquad
\mathfrak{D}_i^{\mu_i}\equiv0(\mathfrak{B}_i). \tag{5}
$$ {#f24}

[]{#b40 .cont} Nếu $\mathfrak{P}_i$ và $\bar{\mathfrak{P}}_i$ lần lượt là iđêan nguyên tố liên kết của $\mathfrak{B}_i$ và $\mathfrak{D}_i$, tức là $\mathfrak{P}_i^{\varrho_i}\equiv0(\mathfrak{B}_i)$; $\bar{\mathfrak{P}}_i^{\sigma_i}\equiv0(\mathfrak{D}_i)$, thì theo (5):

$$
\mathfrak{P}_i^{\lambda_i\varrho_i}\equiv0(\bar{\mathfrak{P}}_i);
\qquad
\bar{\mathfrak{P}}_i^{\mu_i\sigma_i}\equiv0(\mathfrak{P}_i),
$$ {#f25}

[]{#b41 .cont} và từ đó, theo tính chất của iđêan nguyên tố:

$$
\mathfrak{P}_i\equiv0(\bar{\mathfrak{P}}_i);
\qquad
\bar{\mathfrak{P}}_i\equiv0(\mathfrak{P}_i);
\qquad
\mathfrak{P}_i=\bar{\mathfrak{P}}_i.
$$ {#f26}

[]{#b42 .cont} Như vậy đã chứng minh:

[]{#b43} *Định lý VII. Trong hai biểu diễn ngắn nhất khác nhau của một iđêan thành bội chung nhỏ nhất của các iđêan bất khả quy, các iđêan nguyên tố liên kết trùng nhau; trong số đó cũng có thể có những iđêan bằng nhau*[^20], *và khi ấy chúng xuất hiện cùng một số lần trong mỗi phân tích. Do đó có thể ghép đôi bản thân các iđêan ấy theo ít nhất một cách sao cho trong mỗi cặp, một lũy thừa của iđêan này $\mathfrak{B}_i$ chia hết cho iđêan []{.pb n=42}tương ứng $\mathfrak{D}_i$, và ngược lại. Số của chúng bằng nhau theo Định lý IV*[^21].

[^16]: Như thường lệ, tích $\mathfrak{A}\cdot\mathfrak{B}$ của hai iđêan được hiểu là iđêan gồm mọi phần tử $a\cdot b$ và các tổng hữu hạn của chúng.

[^17]: Ví dụ $\mathfrak{M}=(x^2,xy)$ cho thấy điều ngược lại không đúng. Iđêan nguyên tố $(x)$ thỏa mọi điều kiện, nhưng $\mathfrak{M}$ không nguyên sơ.

[^18]: Nói chung không có $\mathfrak{P}^\varrho=\mathfrak{Q}$ như trong miền các số nguyên hữu tỷ hay miền các số nguyên đại số; ví dụ sau cho thấy điều đó: $\mathfrak{Q}=(x^2,y)$; $\mathfrak{P}=(x,y)$; $\mathfrak{P}^2=(x^2,xy,y^2)\equiv0(\mathfrak{Q})$; nhưng $\mathfrak{Q}\not\equiv0(\mathfrak{P}^2)$; vậy $\mathfrak{Q}$ khác $\mathfrak{P}^2$.

[^19]: Ở đây điều ngược lại không đúng, chẳng hạn theo ví dụ: $\mathfrak{Q}=(x^2,xy,y^\lambda)=[(x^2,y),(x,y^\lambda)]$, trong đó $\lambda\geqq2$. Ở đây $\mathfrak{Q}$ nguyên sơ nhưng khả quy. ($\mathfrak{Q}$ nguyên sơ vì nó chứa mọi tích lũy thừa bậc $\lambda$ của $x,y$; vậy với mọi đa thức không có hạng tử hằng, một lũy thừa của nó chia hết cho $\mathfrak{Q}$. Còn nếu trong $a\cdot b\equiv0(\mathfrak{Q})$ đa thức $b$ có hạng tử hằng — tức là $b^\varkappa\not\equiv0(\mathfrak{Q})$ với mọi $\varkappa$ —, thì $a$ phải chia hết cho $\mathfrak{Q}$, vì các đa thức cơ sở của $\mathfrak{Q}$ là thuần nhất nên mọi thành phần thuần nhất của $a\cdot b$ đều chia hết cho $\mathfrak{Q}$.)

[^20]: Chẳng hạn ví dụ ở $^{19)}$ cho thấy điều đó: $(x^2,xy,y^\lambda)=[(x^2,y),(x,y^\lambda)]$, trong đó $\lambda\geqq2$. Hai iđêan nguyên tố liên kết ở đây là: $(x,y)$.

[^21]: Về tính duy nhất của các iđêan “cô lập” nằm trong số các iđêan bất khả quy, xem § 7.
