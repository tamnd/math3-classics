---
work: noether-idealtheorie
section: 7
title: "§ 6. Biểu diễn duy nhất của một iđêan thành bội chung nhỏ nhất của các iđêan bất khả quy theo nghĩa nguyên tố tương đối"
lang: vi
translator: Claude Opus 5.6
source_hash: b9f0d71cd2b9ec2e
---

[]{#b1} []{.pb n=45}*Định nghĩa V. Một iđêan $\mathfrak{R}$ gọi là nguyên tố tương đối với $\mathfrak{S}$, nếu từ $\mathfrak{T}\cdot\mathfrak{R}\equiv0(\mathfrak{S})$ nhất thiết suy ra: $\mathfrak{T}\equiv0(\mathfrak{S})$. Nếu $\mathfrak{R}$ nguyên tố tương đối với $\mathfrak{S}$ và $\mathfrak{S}$ cũng nguyên tố tương đối với $\mathfrak{R}$, thì $\mathfrak{R}$ và $\mathfrak{S}$ gọi là nguyên tố tương đối lẫn nhau*[^24]. *Một iđêan gọi là bất khả quy theo nghĩa nguyên tố tương đối, nếu không thể biểu diễn nó thành bội chung nhỏ nhất của các ước thực sự nguyên tố tương đối lẫn nhau.*

[]{#b2} Đặc biệt, nếu thay $\mathfrak{T}$ bằng ước chung lớn nhất $\mathfrak{T}_0$ của mọi $\mathfrak{T}$ thỏa $\mathfrak{T}\cdot\mathfrak{R}\equiv0(\mathfrak{S})$, thì cũng có $\mathfrak{T}_0\cdot\mathfrak{R}\equiv0(\mathfrak{S})$ và $\mathfrak{S}\equiv0(\mathfrak{T}_0)$. Vậy $\mathfrak{T}_0=\mathfrak{S}$, nếu $\mathfrak{R}$ nguyên tố tương đối với $\mathfrak{S}$; còn $\mathfrak{T}_0$ là một ước thực sự của $\mathfrak{S}$, nếu $\mathfrak{R}$ không nguyên tố tương đối với $\mathfrak{S}$[^25].

[]{#b3} Cơ sở của phép chứng minh tính duy nhất là

[]{#b4} *Định lý X.* 1. *Nếu $\mathfrak{R}$ nguyên tố tương đối với các iđêan $\mathfrak{S}_1\ldots\mathfrak{S}_\lambda$, thì $\mathfrak{R}$ cũng nguyên tố tương đối với bội chung nhỏ nhất $\mathfrak{S}$ của chúng.*

[]{#b5} 2. *Nếu các iđêan $\mathfrak{S}_1\ldots\mathfrak{S}_\lambda$ nguyên tố tương đối với $\mathfrak{R}$, thì bội chung nhỏ nhất $\mathfrak{S}$ của chúng cũng nguyên tố tương đối với $\mathfrak{R}$.*

[]{#b6} 3. *Nếu $\mathfrak{R}$ nguyên tố tương đối với $\mathfrak{S}$ và $\mathfrak{S}=[\mathfrak{S}_1\ldots\mathfrak{S}_\lambda]$ là một biểu diễn rút gọn của $\mathfrak{S}$, thì $\mathfrak{R}$ cũng nguyên tố tương đối với mỗi $\mathfrak{S}_i$.*

[]{#b7} 4. *Nếu $\mathfrak{S}$ nguyên tố tương đối với $\mathfrak{R}$, thì mỗi ước $\mathfrak{S}_i$ của $\mathfrak{S}$ cũng nguyên tố tương đối với $\mathfrak{R}$.*

[]{#b8} 1. Vì từ $\mathfrak{T}\cdot\mathfrak{R}\equiv0(\mathfrak{S})$ nhất thiết suy ra: $\mathfrak{T}\cdot\mathfrak{R}\equiv0(\mathfrak{S}_i)$, nên theo giả thiết: $\mathfrak{T}\equiv0(\mathfrak{S}_i)$ và do đó $\mathfrak{T}\equiv0(\mathfrak{S})$.

[]{#b9} 2. Đặt $\mathfrak{C}_1=[\mathfrak{S}_2\ldots\mathfrak{S}_\lambda]; \mathfrak{C}_{12}=[\mathfrak{S}_3\ldots\mathfrak{S}_\lambda];\ \ldots; \mathfrak{C}_{12\ldots\lambda-1}=\mathfrak{S}_\lambda$. Khi đó từ $\mathfrak{T}\cdot\mathfrak{S}\equiv0(\mathfrak{R})$ suy ra $\mathfrak{T}\cdot\mathfrak{C}_1\cdot\mathfrak{S}_1\equiv0(\mathfrak{R})$; do đó theo giả thiết: $\mathfrak{T}\cdot\mathfrak{C}_1\equiv0(\mathfrak{R})$. Từ đó lại suy ra: $\mathfrak{T}\cdot\mathfrak{C}_{12}\cdot\mathfrak{S}_2\equiv0(\mathfrak{R})$; do đó theo giả thiết $\mathfrak{T}\cdot\mathfrak{C}_{12}\equiv0(\mathfrak{R})$, và cuối cùng: $\mathfrak{T}\cdot\mathfrak{C}_{12\ldots\lambda-1}=\mathfrak{T}\cdot\mathfrak{S}_\lambda\equiv0(\mathfrak{R})$; do đó $\mathfrak{T}\equiv0(\mathfrak{R})$.

[]{#b11} 3. Gọi $\mathfrak{C}_i$ là phần bù của $\mathfrak{S}_i$; khi đó từ $\mathfrak{T}_0\cdot\mathfrak{R}\equiv0(\mathfrak{S}_i)$, do $\mathfrak{C}_i\cdot\mathfrak{R}\equiv0(\mathfrak{C}_i)$, cũng suy ra $[\mathfrak{T}_0,\mathfrak{C}_i]\cdot\mathfrak{R}\equiv0(\mathfrak{S})$.

[]{#b12} Nếu $\mathfrak{T}_0$ là một ước thực sự của $\mathfrak{S}_i$, thì do biểu diễn $\mathfrak{S}=[\mathfrak{S}_i,\mathfrak{C}_i]$ rút gọn, $[\mathfrak{T}_0, \mathfrak{C}_i]$ cũng là một ước thực sự của $\mathfrak{S}$, trái với giả thiết.

[]{#b13} []{.pb n=46}4. Từ $\mathfrak{T}_0\cdot\mathfrak{S}_i\equiv0(\mathfrak{R})$, trong đó $\mathfrak{T}_0$ là một ước thực sự của $\mathfrak{R}$, cũng suy ra $\mathfrak{T}_0\cdot\mathfrak{S}\equiv0(\mathfrak{R})$; vậy $\mathfrak{T}_0$ sẽ là ước thực sự của $\mathfrak{R}$, trái với giả thiết.

[]{#b14} Định nghĩa V cho thấy đặc biệt là mọi iđêan đều nguyên tố tương đối với *iđêan đơn vị* $\mathfrak{O}$ gồm *tất cả* các phần tử của $\Sigma$[^26]; nhưng các định lý sau chỉ đúng cho các iđêan khác $\mathfrak{O}$.

[]{#b15} Từ Định lý X vừa chứng minh, trước hết ta được

[]{#b16} *Bổ đề V. Mọi biểu diễn của một iđêan thành bội chung nhỏ nhất của các iđêan nguyên tố tương đối lẫn nhau và khác $\mathfrak{O}$ đều rút gọn.*

[]{#b17} Giả sử $\mathfrak{M}=[\mathfrak{R}_1\mathfrak{R}_2\ldots\mathfrak{R}_\sigma]=[\mathfrak{R}_i,\mathfrak{L}_i]$ là một biểu diễn như thế. Theo Định lý X, 2, khi đó $\mathfrak{L}_i$ cũng nguyên tố tương đối với $\mathfrak{R}_i$; vậy $\mathfrak{R}_i$ không thể là ước của $\mathfrak{L}_i$; biểu diễn là ngắn nhất. Thật vậy, từ $\mathfrak{L}_i\equiv0(\mathfrak{R}_i)$, trong đó $\mathfrak{L}_i$ nguyên tố tương đối với $\mathfrak{R}_i$, do $\mathfrak{O}\cdot\mathfrak{L}_i\equiv0(\mathfrak{R}_i)$ sẽ suy ra: $\mathfrak{O}\equiv0(\mathfrak{R}_i)$; do đó $\mathfrak{R}_i=\mathfrak{O}$, điều này bị loại trừ theo giả thiết. Bây giờ giả sử có thể thay $\mathfrak{R}_i$ bằng ước thực sự $\mathfrak{R}_i^*$; khi đó theo Bổ đề II, $\mathfrak{R}_i$ khả quy và ta có: $\mathfrak{R}_i=[\mathfrak{R}_i^*,(\mathfrak{R}_i,\mathfrak{L}_i)].$ Nếu ở đây, khi cần, ta thay $(\mathfrak{R}_i,\mathfrak{L}_i)$ bằng một ước thực sự $(\mathfrak{R}_i,\mathfrak{L}_i)^*$, và cũng thay $\mathfrak{R}_i^*$ bằng một ước thực sự, để được một biểu diễn rút gọn của $\mathfrak{R}_i$, thì Định lý X, 3 cho thấy $\mathfrak{L}_i$ cũng nguyên tố tương đối với $(\mathfrak{R}_i,\mathfrak{L}_i)^*$, và iđêan này khác $\mathfrak{O}$ vì biểu diễn là ngắn nhất. Nhưng vì $(\mathfrak{R}_i,\mathfrak{L}_i)^*$ là ước của $(\mathfrak{R}_i,\mathfrak{L}_i)$, còn $(\mathfrak{R}_i,\mathfrak{L}_i)$ là ước của $\mathfrak{L}_i$, nên ta gặp một mâu thuẫn.

[]{#b21} Từ Định lý X còn suy ra định lý sau, cho mối liên hệ với các iđêan nguyên tố liên kết:

[]{#b22} *Định lý XI. Nếu $\mathfrak{R}$ nguyên tố tương đối với $\mathfrak{S}$ và $\mathfrak{S}$ khác $\mathfrak{O}$, thì không có iđêan nguyên tố liên kết nào của $\mathfrak{R}$[^27] chia hết cho một iđêan nguyên tố liên kết của $\mathfrak{S}$. Ngược lại, nếu không có sự chia hết nào như thế, thì $\mathfrak{R}$ nguyên tố tương đối với $\mathfrak{S}$, và dĩ nhiên $\mathfrak{S}$ khác $\mathfrak{O}$.*

[]{#b23} Giả sử

$$
\mathfrak{R}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_\alpha],\qquad
\mathfrak{S}=[\mathfrak{Q}_1^*\ldots\mathfrak{Q}_\beta^*]
$$ {#f4}

[]{#b24 .cont} là các biểu diễn rút gọn của $\mathfrak{R}$ và $\mathfrak{S}$ bằng các iđêan nguyên sơ lớn nhất; $\mathfrak{P}_1 \ldots\mathfrak{P}_\alpha$, $\mathfrak{P}_1^* \ldots\mathfrak{P}_\beta^*$ là các iđêan nguyên tố liên kết. Ta chứng minh khẳng định dưới dạng: nếu một $\mathfrak{P}$ chia hết cho một $\mathfrak{P}^*$, thì $\mathfrak{R}$ không thể nguyên tố tương đối với $\mathfrak{S}$, và ngược lại.

[]{#b25} Vậy giả sử $\mathfrak{P}_\mu\equiv0(\mathfrak{P}_\nu^*)$ và do đó cũng có: $\mathfrak{Q}_\mu\equiv0(\mathfrak{P}_\nu^*)$; từ đó theo định nghĩa của $\mathfrak{P}_\nu^*$ suy ra: $\mathfrak{Q}_\mu^{\sigma_\nu}\equiv0(\mathfrak{Q}_\nu^*)$, nên cũng có $\mathfrak{R}^{\sigma_\nu}\equiv0(\mathfrak{Q}_\nu^*)$. []{.pb n=47}Gọi $\mathfrak{R}^\tau$ là lũy thừa thấp nhất của $\mathfrak{R}$ chia hết cho $\mathfrak{Q}_\nu^*$. Với $\tau=1$, $\mathfrak{R}$ chia hết cho $\mathfrak{Q}_\nu^*$; nhưng vì theo giả thiết $\mathfrak{S}$ khác $\mathfrak{O}$, nên $\mathfrak{R}$ không nguyên tố tương đối với $\mathfrak{Q}_\nu^*$. Với $\tau\geqq2$, ta có $\mathfrak{R}^{\tau-1}\cdot\mathfrak{R}\equiv0(\mathfrak{Q}_\nu^*)$, $\mathfrak{R}^{\tau-1}\not\equiv0(\mathfrak{Q}_\nu^*)$, nên $\mathfrak{R}$ không nguyên tố tương đối với $\mathfrak{Q}_\nu^*$[^28]; và do đó trong cả hai trường hợp, theo Định lý X, 3, $\mathfrak{R}$ cũng không nguyên tố tương đối với $\mathfrak{S}$.

[]{#b26} Ngược lại, nếu $\mathfrak{R}$ không nguyên tố tương đối với $\mathfrak{S}$, thì theo Định lý X, 1, $\mathfrak{R}$ cũng không nguyên tố tương đối với ít nhất một $\mathfrak{Q}_\nu^*$. Vậy ta có: $\mathfrak{T}_0\cdot\mathfrak{R}\equiv0(\mathfrak{Q}_\nu^*); \mathfrak{T}_0\not\equiv0(\mathfrak{Q}_\nu^*),$ và từ đó, vì $\mathfrak{Q}_\nu^*$ nguyên sơ: $\mathfrak{R}^\tau\equiv0(\mathfrak{Q}_\nu^*)$, do đó cũng có $\mathfrak{Q}_1^\tau\ldots\mathfrak{Q}_\alpha^\tau\equiv0(\mathfrak{Q}_\nu^*).$ Nhưng từ đó, với các iđêan nguyên tố liên kết, suy ra: $\mathfrak{P}_1^{\tau\varrho_1}\ldots\mathfrak{P}_\alpha^{\tau\varrho_\alpha}\equiv0(\mathfrak{P}_\nu^*);$ và do đó theo tính chất của iđêan nguyên tố, $\mathfrak{P}_\nu^*$ là ước của ít nhất một $\mathfrak{P}$; như vậy *Định lý XI được chứng minh*.

[]{#b30} Từ Định lý X và XI bây giờ ta được *sự tồn tại*[^29] *và tính duy nhất của phân tích thành các iđêan bất khả quy theo nghĩa nguyên tố tương đối* như sau:

[]{#b31} Giả sử $\mathfrak{M}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_\alpha]$ là một biểu diễn rút gọn (hoặc ít nhất là ngắn nhất) của $\mathfrak{M}$ bằng các iđêan nguyên sơ lớn nhất; $\mathfrak{P}_1\ldots\mathfrak{P}_\alpha$ là các iđêan nguyên tố liên kết. Ta gộp các $\mathfrak{P}$ thành nhóm sao cho *không có iđêan nào của một nhóm chia hết cho một iđêan của một nhóm khác, trong khi không thể tách từng nhóm thành hai nhóm con đều có tính chất này.* Để lập một cách chia nhóm như thế, cần nhận xét rằng theo định nghĩa, mỗi nhóm $G$ cùng với mỗi iđêan $\mathfrak{P}$ cũng phải chứa mọi ước và mọi bội (tức là các iđêan chia hết cho $\mathfrak{P}$) của nó có mặt trong $\mathfrak{P}_1\ldots\mathfrak{P}_\alpha$. Chẳng hạn, gọi $\mathfrak{P}^{(i_1)}$ là tất cả các bội của $\mathfrak{P}$, $\mathfrak{P}_{j_1}^{(i_1)}$ là tất cả các ước của $\mathfrak{P}^{(i_1)}$, $\mathfrak{P}_{j_1}^{(i_1 i_2)}$ là tất cả các bội của $\mathfrak{P}_{j_1}^{(i_1)}$ v.v.; tổng quát, $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$ là tất cả các bội của $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_{\lambda-1})}$, $\mathfrak{P}_{j_1\ldots j_\lambda}^{(i_1\ldots i_\lambda)}$ là tất cả các ước của $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$. Vì cả thảy chỉ có hữu hạn iđêan $\mathfrak{P}$, nên cách làm này phải dừng sau hữu hạn bước, tức là không cho thêm iđêan nào khác mọi iđêan trước đó. Tập hợp các iđêan $\mathfrak{P}$ thu được như thế quả thật lập thành một nhóm $G$ có các tính chất mong muốn.

[]{#b33} Thật vậy, theo định nghĩa, $G$ cùng với mỗi $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_{\lambda-1})}$ cũng chứa mọi bội $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$, và cùng với mỗi $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$ cũng chứa mọi ước $\mathfrak{P}_{j_1\ldots j_\lambda}^{)i_1\ldots i_\lambda)}$. Nhưng trong số đó cũng có mọi ước của các $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_{\lambda-1})}$, còn []{.pb n=48}bội của các $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$ thì lại chính là các $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$. Vậy các iđêan không thuộc $G$ không thể là ước, cũng không thể là bội của các iđêan thuộc $G$. Nhưng $G$ cũng thỏa điều kiện bất khả quy. Thật vậy, nếu có một cách chia thành hai nhóm con $G^{(1)}$ và $G^{(2)}$, và chẳng hạn $G^{(1)}$ chứa $\mathfrak{P}_{j_1\ldots j_\lambda}^{(i_1\ldots i_\lambda)}$ (hay $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$), thì nó cũng chứa mọi iđêan đi trước, vì các iđêan này luân phiên là bội và ước (hay ước và bội); do đó nó cũng chứa $\mathfrak{P}$ và vì thế chứa cả nhóm $G$. Nếu làm tương tự với các iđêan không thuộc $G$, ta được một cách chia mọi $\mathfrak{P}$ thành các nhóm $G_1 \ldots G_\sigma$ có các tính chất mong muốn. *Cách chia nhóm* như thế *là duy nhất;* thật vậy, giả sử $G'_1 \ldots G'_\tau$ là một cách chia thứ hai và $\mathfrak{P}_{j_1\ldots j_\lambda}^{(i_1\ldots i_\lambda)}$ (hay $\mathfrak{P}_{j_1\ldots j_{\lambda-1}}^{(i_1\ldots i_\lambda)}$) là một phần tử của $G'_i$; khi đó theo điều trên, $G'_i$ chứa cả nhóm $G$ và do đó trùng với $G$ vì tính bất khả quy.

[]{#b35} Bây giờ gọi $\mathfrak{P}_{i\mu}$ (trong đó $\mu$ chạy từ $1$ đến $\lambda_i$) là các iđêan $\mathfrak{P}$ được gộp trong một nhóm $G_i$; vì các $\mathfrak{P}$ đều khác nhau, nên các iđêan nguyên sơ $\mathfrak{Q}_{i\mu}$ ứng với một biểu diễn ngắn nhất được xác định duy nhất. Nếu ta đặt

$$
\mathfrak{R}_i=[\mathfrak{Q}_{i1}\ldots\mathfrak{Q}_{i\lambda_i}],\qquad
\text{thì ta có}\quad
\mathfrak{M}=[\mathfrak{R}_1\ldots\mathfrak{R}_\sigma];
$$ {#f8}

[]{#b36 .cont} ta chứng minh rằng như thế đã đạt được một *phân tích của $\mathfrak{M}$ thành các iđêan bất khả quy theo nghĩa nguyên tố tương đối*. Trước hết cần nhận xét rằng Định lý XI vẫn áp dụng được, ngay cả khi $\mathfrak{R}_i=[\mathfrak{Q}_{i_1}\ldots\mathfrak{Q}_{i\lambda_i}]$ chỉ là một biểu diễn ngắn nhất, vì theo phần bổ sung của Định lý IX, các iđêan nguyên tố liên kết đã được nó xác định duy nhất. Vì không có iđêan nguyên tố liên kết $\mathfrak{P}_{i\mu}$ nào của $\mathfrak{R}_i$ chia hết cho một iđêan nguyên tố liên kết $\mathfrak{P}_{j\nu}$ của $\mathfrak{R}_j$, và ngược lại, nên theo Định lý XI, $\mathfrak{R}_i$ và $\mathfrak{R}_j$ nguyên tố tương đối lẫn nhau; và từng $\mathfrak{R}_i$ là bất khả quy theo nghĩa nguyên tố tương đối, theo Định lý XI, do tính bất khả quy của nhóm $G_i$, vì trong trường hợp khả quy chỉ xét các iđêan khác $\mathfrak{O}$. Hơn nữa, theo Bổ đề V, đây là một biểu diễn rút gọn, ngay cả khi ban đầu ta chỉ xuất phát từ một biểu diễn ngắn nhất bằng các $\mathfrak{Q}$. Ngược lại, theo Định lý XI, mọi phân tích thành các iđêan bất khả quy theo nghĩa nguyên tố tương đối đều dẫn đến cách chia nhóm đã nêu của các $\mathfrak{P}_{i\mu}$.

[]{#b37} Bây giờ giả sử $\mathfrak{M}=[\bar{\mathfrak{R}}_1\ldots\bar{\mathfrak{R}}_\tau]$ là một *biểu diễn thứ hai của $\mathfrak{M}$ bằng các iđêan bất khả quy theo nghĩa nguyên tố tương đối*; theo Bổ đề V, nó rút gọn. Khi đó, như việc phân tích các $\bar{\mathfrak{R}}$ thành các iđêan nguyên sơ lớn nhất cho thấy, các iđêan nguyên tố liên kết trùng nhau, nên các cách chia nhóm của các iđêan nguyên tố này, mà tính duy nhất đã chứng minh ở trên, cũng trùng nhau. Do đó $\tau=\sigma$; và có thể chọn ký hiệu sao cho []{.pb n=49}$\mathfrak{R}_i, \bar{\mathfrak{R}}_i$ thuộc cùng một nhóm. Giả sử

$$
\mathfrak{M}=[\mathfrak{R}_i,
\mathfrak{L}_i]=[\bar{\mathfrak{R}}_i,
\bar{\mathfrak{L}}_i]
$$ {#f10}

[]{#b39 .cont} là biểu diễn bằng iđêan và phần bù. Khi đó, vì $\bar{\mathfrak{R}}_i$ ứng với cùng một nhóm như $\mathfrak{R}_i$, nên theo Định lý XI, $\mathfrak{L}_i$ cũng *nguyên tố tương đối với $\bar{\mathfrak{R}}_i$*, và $\bar{\mathfrak{L}}_i$ *nguyên tố tương đối với $\mathfrak{R}_i$*. Do

$$
\mathfrak{R}_i\cdot\mathfrak{L}_i\equiv0(\bar{\mathfrak{R}}_i),
\qquad
\bar{\mathfrak{R}}_i\cdot\bar{\mathfrak{L}}_i\equiv0(\mathfrak{R}_i)
$$ {#f11}

[]{#b40 .cont} nên ta có

$$
\mathfrak{R}_i\equiv0(\bar{\mathfrak{R}}_i);
\qquad
\bar{\mathfrak{R}}_i\equiv0(\mathfrak{R}_i);
\qquad
\mathfrak{R}_i=\bar{\mathfrak{R}}_i.
$$ {#f12}

[]{#b41 .cont} Như vậy đã chứng minh:

[]{#b42} *Định lý XII. Mọi iđêan đều biểu diễn được một cách duy nhất thành bội chung nhỏ nhất của hữu hạn iđêan nguyên tố tương đối lẫn nhau và bất khả quy theo nghĩa nguyên tố tương đối.*

[^24]: Điều kiện nguyên tố tương đối không đối xứng. Chẳng hạn $\mathfrak{R}=(x^2,y)$ nguyên tố tương đối với $\mathfrak{S}=(x)$; nhưng $\mathfrak{S}$ không nguyên tố tương đối với $\mathfrak{R}$, vì $\mathfrak{S}^2\equiv0(\mathfrak{R})$, nhưng $\mathfrak{T}=\mathfrak{S}\not\equiv0(\mathfrak{R})$.

[^25]: $\mathfrak{T}_0$ định nghĩa như thế trùng với “môđun thặng dư” (Residualmodul) của Lasker; và khi mở rộng sang môđun số thay cho iđêan thì trùng với “thương” (Quotient) của hai môđun ở Dedekind. Lasker, bài đã dẫn, tr. 49, Dedekind (Zahlentheorie), tr. 504.

[^26]: $\mathfrak{O}$ giữ vai trò phần tử đơn vị chỉ đối với tính chia hết và bội chung nhỏ nhất, chứ không phải đối với phép lập tích. Chẳng hạn $\mathfrak{O}=(x)$ với miền mọi đa thức của $x$ có hệ số nguyên và không có hạng tử hằng; $\mathfrak{O}=(2)$ với miền mọi số chẵn.

[^27]: Định nghĩa các iđêan nguyên tố liên kết của $\mathfrak{R}$ ở cuối § 5.

[^28]: $\mathfrak{R}^0$ không được định nghĩa, vì $\Sigma$ không nhất thiết chứa phần tử đơn vị; do đó phải xét trước trường hợp $\tau=1$. Trường hợp $\tau=0$ bị loại trừ do giả thiết về $\mathfrak{S}$, kể cả khi $\Sigma$ có phần tử đơn vị.

[^29]: Sự tồn tại của phân tích này cũng có thể chứng minh trực tiếp, hoàn toàn tương tự sự tồn tại của phân tích thành hữu hạn iđêan bất khả quy đã chứng minh ở § 2.
