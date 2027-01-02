---
work: noether-idealtheorie
section: 4
title: "§ 3. Sự bằng nhau của số thành phần trong hai phân tích khác nhau thành iđêan bất khả quy"
lang: vi
translator: Claude Opus 5.6
source_hash: 75996feb38fb70e9
---

[]{#b1} Để chứng minh số thành phần bằng nhau, trước hết cần diễn đạt tính khả quy hay bất khả quy của một iđêan qua các tính chất của phần bù của nó, theo

[]{#b2} *Định lý III*[^14]. *Giả sử biểu diễn ngắn nhất $\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]$ là rút gọn đối với $\mathfrak{C}$. Khi đó điều kiện cần và đủ để $\mathfrak{C}$ khả quy là tồn tại hai iđêan $\mathfrak{N}_1$ và $\mathfrak{N}_2$, đều là ước thực sự của $\mathfrak{M}$, sao cho*

$$
\mathfrak{N}_1\equiv0(\mathfrak{A});\qquad
\mathfrak{N}_2\equiv0(\mathfrak{A});\qquad
[\mathfrak{N}_1,\mathfrak{N}_2]=\mathfrak{M}. \tag{2}
$$ {#f1}

[]{#b3 .cont} Từ đó còn suy ra: *Nếu các điều kiện (2) được thỏa và $\mathfrak{C}$ bất khả quy, thì ít nhất một $\mathfrak{N}_i$ không phải là ước thực sự của $\mathfrak{M}$; $\mathfrak{N}_i=\mathfrak{M}$.*

[]{#b4} Giả sử $\mathfrak{C}=[\mathfrak{C}_1,\mathfrak{C}_2]$, trong đó $\mathfrak{C}_1,\mathfrak{C}_2$ là ước thực sự của $\mathfrak{C}$. Khi đó:

$$
\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]=[\mathfrak{A},\mathfrak{C}_1,\mathfrak{C}_2]
=[[\mathfrak{A},\mathfrak{C}_1],[\mathfrak{A},\mathfrak{C}_2]].
$$ {#f2}

[]{#b5 .cont} Ở đây các iđêan $[\mathfrak{A},\mathfrak{C}_i]$ là ước thực sự của $\mathfrak{M}$, vì nếu không thì $[\mathfrak{A},\mathfrak{C}]$ không rút gọn đối với $\mathfrak{C}$. Vì chúng cũng chia hết cho $\mathfrak{A}$, nên *điều kiện* (2) *được chứng tỏ là cần*. (Biểu diễn (2) không rút gọn, vì có thể thay một $[\mathfrak{A},\mathfrak{C}_i]$ bằng $\mathfrak{C}_i$.)

[]{#b6} Ngược lại, bây giờ giả sử (2) được thỏa. Ta lập các iđêan:

$$
\mathfrak{C}_1=(\mathfrak{C},\mathfrak{N}_1);\qquad
\mathfrak{C}_2=(\mathfrak{C},\mathfrak{N}_2);\qquad
\mathfrak{C}^*=[\mathfrak{C}_1,\mathfrak{C}_2].
$$ {#f3}

[]{#b7 .cont} Khi đó $\mathfrak{C}$ chia hết cho cả $\mathfrak{C}_1$ lẫn $\mathfrak{C}_2$, do đó cũng chia hết cho bội chung nhỏ nhất $\mathfrak{C}^*$. Để chứng minh $\mathfrak{C}^*$ chia hết cho $\mathfrak{C}$, giả sử[]{.pb n=35}

$$
f\equiv0(\mathfrak{C}^*);\ \text{do đó}\ f\equiv0(\mathfrak{C}_1);\quad f\equiv0(\mathfrak{C}_2)
\quad\text{hay}\quad f=c+n_1;\quad f=\bar c+n_2,
$$ {#f4}

[]{#b8 .cont} trong đó $c,\bar c,n_1,n_2$ là các phần tử của $\mathfrak{C},\mathfrak{N}_1,\mathfrak{N}_2$, và nói riêng $n_i$ chia hết cho $\mathfrak{A}$. Vậy hiệu

$$
g=c-\bar c=n_2-n_1
$$ {#f5}

[]{#b9 .cont} chia hết cho cả $\mathfrak{C}$ lẫn $\mathfrak{A}$, tức là cho $\mathfrak{M}$. Hơn nữa, vì $n_1=n_2+m$ nên $n_1$ (cũng như $n_2$) chia hết cho cả $\mathfrak{N}_1$ lẫn $\mathfrak{N}_2$, tức là cho $\mathfrak{M}$. Vậy

$$
f=c+m;\qquad f\equiv0(\mathfrak{C});\qquad \mathfrak{C}^*=\mathfrak{C}.
$$ {#f6}

[]{#b10 .cont} Ở đây $\mathfrak{C}_1$ và $\mathfrak{C}_2$ là ước thực sự của $\mathfrak{C}$; vì nếu $\mathfrak{C}_i=(\mathfrak{C},\mathfrak{N}_i)=\mathfrak{C}$ thì $\mathfrak{N}_i$ chia hết cho $\mathfrak{C}$, và do nó chia hết cho $\mathfrak{A}$, ta sẽ có $\mathfrak{N}_i$ bằng $\mathfrak{M}$, trái với giả thiết. Vậy $\mathfrak{C}=[\mathfrak{C}_1,\mathfrak{C}_2]$ được nhận ra là khả quy; *Định lý* III *được chứng minh*.

[]{#b11} Cần lưu ý rằng lập luận gần như thế còn cho điều sau đây:

[]{#b12} *Bổ đề II. Nếu trong một biểu diễn ngắn nhất $\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]$ có thể thay iđêan $\mathfrak{C}$ bằng một ước thực sự, thì $\mathfrak{C}$ khả quy.*

[]{#b13} Vậy giả sử:

$$
\mathfrak{M}=[\mathfrak{A},\mathfrak{C}]=[\mathfrak{A},\mathfrak{C}_1],
$$ {#f7}

[]{#b14 .cont} và đặt:

$$
\mathfrak{C}^*=[\mathfrak{C}_1,(\mathfrak{A},\mathfrak{C})],
$$ {#f8}

[]{#b15 .cont} khi đó $\mathfrak{C}$ lại chia hết cho $\mathfrak{C}^*$. Từ $f\equiv0(\mathfrak{C}^*)$ còn suy ra:

$$
f=c_1=a+c.
$$ {#f9}

[]{#b16 .cont} Vậy hiệu $a=c_1-c$ chia hết cho cả $\mathfrak{A}$ lẫn $\mathfrak{C}_1$, do đó chia hết cho $\mathfrak{M}$; vậy $c_1=c+m$; $f\equiv0(\mathfrak{C})$; $\mathfrak{C}^*=\mathfrak{C}$.

[]{#b17} Vì theo giả thiết cả $\mathfrak{C}_1$ lẫn $(\mathfrak{A},\mathfrak{C})$ đều là ước thực sự của $\mathfrak{C}$, nên $\mathfrak{C}=\mathfrak{C}^*$ được nhận ra là khả quy.

[]{#b18} Vậy một $\mathfrak{C}$ *bất khả quy* không thể thay được bằng một ước thực sự.

[]{#b19} Bây giờ giả sử cho *hai biểu diễn ngắn nhất khác nhau của $\mathfrak{M}$ thành bội chung nhỏ nhất của* (*hữu hạn*) *iđêan bất khả quy*:

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]=[\mathfrak{D}_1\ldots\mathfrak{D}_l].
$$ {#f10}

[]{#b20 .cont} Theo nhận xét ở Bổ đề II, các biểu diễn này đồng thời là *rút gọn*. Trước hết ta chứng minh

[]{#b21} *Bổ đề III. Với mỗi phần bù $\mathfrak{A}_i=[\mathfrak{B}_1\ldots\mathfrak{B}_{i-1}\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]$ có một iđêan $\mathfrak{D}_j$ sao cho $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{D}_j]$.*

[]{#b22} Thật vậy, nếu đặt: $\mathfrak{M}=[\mathfrak{D}_1,\mathfrak{C}_1]$, $\mathfrak{C}_1=[\mathfrak{D}_2,\mathfrak{C}_{12}]$ v.v., thì:

$$
\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{M}]=[\mathfrak{A}_i,\mathfrak{D}_1,\mathfrak{C}_1]
=[[\mathfrak{A}_i\mathfrak{D}_1],[\mathfrak{A}_i\mathfrak{C}_1]].
$$ {#f11}

[]{#b23 .cont} []{.pb n=36}Ở đây các điều kiện (2) của Định lý II được thỏa cho $\mathfrak{N}_1=[\mathfrak{A}_i,\mathfrak{D}_1]$, $\mathfrak{N}_2=[\mathfrak{A}_i,\mathfrak{C}_1]$, vì $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{B}_i]$ rút gọn đối với $\mathfrak{B}_i$ và biểu diễn là ngắn nhất. Vì $\mathfrak{B}_i$ đã được giả thiết là *bất khả quy*, nên nhất thiết một $\mathfrak{N}_i$ phải bằng $\mathfrak{M}$.

[]{#b24} Nếu $\mathfrak{N}_1=\mathfrak{M}$ thì bổ đề được chứng minh; nếu $\mathfrak{N}_2=\mathfrak{M}$ thì tương tự: $\mathfrak{M}=[[\mathfrak{A}_i\mathfrak{D}_2],[\mathfrak{A}_i\mathfrak{C}_{12}]]$, trong đó theo cùng lập luận, lại phải có một thành phần bằng $\mathfrak{M}$. Tiếp tục như vậy, hoặc ta có: $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{D}_j]$, trong đó $j<l$; hoặc ta được $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{C}_{1\ldots l-1}]$; vì $\mathfrak{C}_{1\ldots l-1}=\mathfrak{D}_l$ nên *bổ đề được chứng minh*.

[]{#b25} Từ đó ta được

[]{#b26} *Định lý IV. Trong hai biểu diễn ngắn nhất khác nhau của một iđêan thành bội chung nhỏ nhất của các iđêan bất khả quy, số thành phần là như nhau.*

[]{#b27} Thật vậy, từ bổ đề, với $i=1$, ta được:

$$
\mathfrak{M}=[\mathfrak{A}_1,\mathfrak{B}_1]=[\mathfrak{A}_1,\mathfrak{D}_{j_1}]
=[\mathfrak{D}_{j_1},\mathfrak{B}_2,\ldots,\mathfrak{B}_k].
$$ {#f12}

[]{#b28 .cont} Bây giờ nếu xét hai phân tích:

$$
\mathfrak{M}=[\mathfrak{D}_{j_1},\mathfrak{B}_2,\ldots,\mathfrak{B}_k]
=[\mathfrak{D}_1,\mathfrak{D}_2,\ldots,\mathfrak{D}_l],
$$ {#f13}

[]{#b29 .cont} và lặp lại lập luận trên đối với phần bù $\bar{\mathfrak{A}}_2=[\mathfrak{D}_{j_1},\mathfrak{B}_3,\ldots,\mathfrak{B}_k]$ của $\mathfrak{B}_2$, thì:

$$
\mathfrak{M}=[\bar{\mathfrak{A}}_2,\mathfrak{B}_2]=[\bar{\mathfrak{A}}_2,\mathfrak{D}_{j_2}]
=[\mathfrak{D}_{j_1},\mathfrak{D}_{j_2}\mathfrak{B}_3,\ldots,\mathfrak{B}_k];
$$ {#f14}

[]{#b30 .cont} và tiếp tục cách làm này:

$$
\mathfrak{M}=[\mathfrak{D}_{j_1},\mathfrak{D}_{j_2},\ldots,\mathfrak{D}_{j_k}].
$$ {#f15}

[]{#b31 .cont} Vì theo giả thiết biểu diễn $\mathfrak{M}=[\mathfrak{D}_1\ldots\mathfrak{D}_l]$ là ngắn nhất, tức là không thể bỏ đi $\mathfrak{D}$ nào, nên những iđêan *khác nhau* trong các $\mathfrak{D}_{j_i}$ phải vét hết mọi $\mathfrak{D}$; do đó: $k\geqq l$. Nếu trong bổ đề và các lập luận tiếp theo ta đổi chỗ các $\mathfrak{B}$ với các $\mathfrak{D}$ ở khắp nơi, thì tương tự: $l\geqq k$, và do đó $k=l$; như vậy *số thành phần bằng nhau* được chứng minh. — Từ đó còn suy ra các iđêan $\mathfrak{D}_{j_i}$ đều khác nhau, vì nếu không thì trong một biểu diễn ngắn nhất bằng các $\mathfrak{D}_{j_i}$ sẽ có ít hơn $k$ thành phần; vậy có thể chọn ký hiệu sao cho $\mathfrak{D}_{j_i}=\mathfrak{D}_i$. Cũng vì lý do ấy, mọi biểu diễn trung gian $\mathfrak{M}=[\mathfrak{D}_{j_1}\ldots\mathfrak{D}_{j_i},\mathfrak{B}_{i+1}\ldots\mathfrak{B}_k]$ đều ngắn nhất, và theo nhận xét ở Bổ đề II, đều rút gọn.

[]{#b32} Sự bằng nhau của số thành phần dẫn đến một mệnh đề đảo của Bổ đề I, là

[]{#b33} *Bổ đề IV. Nếu trong một biểu diễn rút gọn ta gộp các thành phần thành nhóm và lập bội chung nhỏ nhất của từng nhóm, thì biểu diễn thu được là rút gọn.* Nói cách khác: *Từ một biểu diễn rút gọn*[]{.pb n=37}

$$
\mathfrak{M}=[\mathfrak{C}_{11}\ldots\mathfrak{C}_{1\mu_1};\;\ldots;\;
\mathfrak{C}_{\sigma1}\ldots\mathfrak{C}_{\sigma\mu_\sigma}]
$$ {#f16}

[]{#b34 .cont} *suy ra $\mathfrak{M}=[\mathfrak{N}_1\ldots\mathfrak{N}_\sigma]=[\mathfrak{N}_i,\mathfrak{L}_i]$ cũng rút gọn, nếu đặt $\mathfrak{N}_i=[\mathfrak{C}_{i1}\ldots\mathfrak{C}_{i\mu_i}]$.*

[]{#b35} Trước hết cần nhận xét rằng $\mathfrak{N}_i$ không thể là ước của phần bù $\mathfrak{L}_i$ của nó, vì điều đó không xảy ra với ước $\mathfrak{C}_{ij}$ nào của nó; vậy biểu diễn là ngắn nhất. Để chứng minh không thể thay $\mathfrak{N}_i$ bằng một ước thực sự nào, ta phân tích các $\mathfrak{C}$ thành các iđêan bất khả quy $\mathfrak{B}$ của chúng[^15], để được các biểu diễn (rút gọn theo Bổ đề I):

$$
\mathfrak{M}=[\mathfrak{B}_{11}\ldots\mathfrak{B}_{1\lambda_1};\;\ldots;\;
\mathfrak{B}_{\sigma1}\ldots\mathfrak{B}_{\sigma\lambda_\sigma}];
\qquad
\mathfrak{N}_i=[\mathfrak{B}_{i1}\ldots\mathfrak{B}_{i\lambda_i}].
$$ {#f17}

[]{#b36} Bây giờ giả sử $\mathfrak{M}=[\mathfrak{N}_i^*,\mathfrak{L}_i]$ rút gọn đối với $\mathfrak{N}_i^*$, và $\mathfrak{N}_i^*$ là một ước *thực sự* của $\mathfrak{N}_i$. Theo Bổ đề II:

$$
\mathfrak{N}_i=[\mathfrak{N}_i^*,(\mathfrak{N}_i,\mathfrak{L}_i)];
$$ {#f18}

[]{#b37 .cont} và biểu diễn này nhất thiết rút gọn đối với $\mathfrak{N}_i^*$, vì nếu không thì trong $\mathfrak{M}$ cũng có thể thay $\mathfrak{N}_i^*$ bằng một ước thực sự. Nếu cần, ta cũng thay $(\mathfrak{N}_i,\mathfrak{L}_i)$ bằng một ước thực sự, để được một biểu diễn rút gọn của $\mathfrak{N}_i$. Bây giờ nếu phân tích hai thành phần của $\mathfrak{N}_i$ thành các iđêan bất khả quy, thì số $\lambda_i$ các iđêan bất khả quy của $\mathfrak{N}_i$ bằng tổng các số ứng với từng thành phần; vậy số iđêan bất khả quy ứng với ước thực sự $\mathfrak{N}_i^*$ nhất thiết nhỏ hơn $\lambda_i$. Nhưng khi đó việc phân tích $\mathfrak{M}=[\mathfrak{N}_i^*,\mathfrak{L}]$ thành các iđêan bất khả quy cũng dẫn đến ít hơn $\sum_i\lambda_i$ iđêan, *mâu thuẫn với sự bằng nhau của số thành phần*. Với trường hợp riêng $\sigma=2$ còn suy ra rằng biểu diễn $\mathfrak{M}=[\mathfrak{N}_i,\mathfrak{L}_i]$ cũng rút gọn đối với phần bù $\mathfrak{L}_i$.

[^14]: Định lý III ứng với bước chuyển từ các môđun sang các nhóm thặng dư trong các bài của Schmeidler và Noether-Schmeidler (xem phần Mở đầu). $\mathfrak{A}$ ứng với nhóm thặng dư, $\mathfrak{N}_1$ và $\mathfrak{N}_2$ ứng với các nhóm con mà nhóm thặng dư được phân tích thành.

[^15]: Ở đây luôn hiểu là một biểu diễn ngắn nhất, tức là rút gọn, bằng các $\mathfrak{B}$.
