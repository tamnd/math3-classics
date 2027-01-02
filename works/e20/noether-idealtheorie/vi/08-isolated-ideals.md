---
work: noether-idealtheorie
section: 8
title: "§ 7. Tính duy nhất của các iđêan cô lập"
lang: vi
translator: Claude Opus 5.6
source_hash: 7034fc4818682fb5
---

[]{#b1} *Định nghĩa VI. Nếu biểu diễn ngắn nhất $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]$ rút gọn đối với $\mathfrak{L}$, thì $\mathfrak{R}$ gọi là iđêan cô lập, nếu không có iđêan nguyên tố liên kết nào của $\mathfrak{R}$ là ước của một iđêan nguyên tố liên kết của $\mathfrak{L}$*, nói cách khác, *nếu $\mathfrak{L}$ nguyên tố tương đối với $\mathfrak{R}$.*

[]{#b2} Theo đó, biểu diễn $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]$ thỏa các điều kiện của biểu diễn $\mathfrak{M}=[\mathfrak{R}_i,\mathfrak{L}_i]$ trong Bổ đề V, và với Bổ đề V ta đã chứng minh:

[]{#b3} *Bổ đề VI. Nếu $\mathfrak{R}$ là iđêan cô lập của biểu diễn ngắn nhất $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]$, rút gọn đối với $\mathfrak{L}$, thì biểu diễn cũng rút gọn đối với $\mathfrak{R}$.*

[]{#b4} Vậy với iđêan cô lập ta có biểu diễn rút gọn; do đó các iđêan nguyên tố liên kết xuất hiện khi phân tích $\mathfrak{R}$ và $\mathfrak{L}$ thành các iđêan *bất khả quy* hợp lại thành các iđêan nguyên tố liên kết, xác định duy nhất, xuất hiện trong phân tích tương ứng của $\mathfrak{M}$.

[]{#b4a} Vì thế không có iđêan nguyên tố nào của $\mathfrak{R}$ ứng với phân tích thành iđêan bất khả quy là ước của các iđêan nguyên tố còn lại ứng với phân tích tương ứng của $\mathfrak{M}$. Ngược lại, nếu điều kiện này được thỏa, và nếu $\mathfrak{R}$ xuất hiện trong ít nhất một biểu diễn $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]$ rút gọn đối với $\mathfrak{R}$, do đó cũng xuất hiện trong một biểu diễn rút gọn $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}^*]$, thì $\mathfrak{R}$ là cô lập theo Định nghĩa VI. Từ đó ta được định nghĩa sau, không phụ thuộc vào phần bù $\mathfrak{L}$ cụ thể:

[]{#b5} *Định nghĩa VIa. $\mathfrak{R}$ gọi là iđêan cô lập, nếu các iđêan nguyên tố của $\mathfrak{R}$ ứng với phân tích thành iđêan bất khả quy không là ước của các []{.pb n=50}iđêan nguyên tố còn lại ứng với phân tích tương ứng của $\mathfrak{M}$, và nếu $\mathfrak{R}$ xuất hiện trong ít nhất một biểu diễn $\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]$ rút gọn đối với $\mathfrak{R}$*[^30].

[]{#b6} Bây giờ giả sử

$$
\mathfrak{M}=[\mathfrak{R},\mathfrak{L}]=[\bar{\mathfrak{R}},\bar{\mathfrak{L}}]
$$ {#f1}

[]{#b7 .cont} là hai biểu diễn của $\mathfrak{M}$ bằng các iđêan cô lập $\mathfrak{R}$ và $\bar{\mathfrak{R}}$ và các phần bù $\mathfrak{L}$ và $\bar{\mathfrak{L}}$, sao cho các iđêan nguyên tố liên kết của $\mathfrak{R}$ và $\bar{\mathfrak{R}}$ trùng nhau. Nếu thay $\mathfrak{L}$ và $\bar{\mathfrak{L}}$ bằng các ước $\mathfrak{L}^*$ và $\bar{\mathfrak{L}}^{*}$ sao cho các biểu diễn trở thành rút gọn, thì các iđêan nguyên tố liên kết của $\mathfrak{L}^*$ và $\bar{\mathfrak{L}}^{*}$ cũng trùng nhau; vậy theo Định lý XI, $\mathfrak{L}^*$ nguyên tố tương đối với $\bar{\mathfrak{R}}$, $\bar{\mathfrak{L}}^{*}$ nguyên tố tương đối với $\mathfrak{R}$. Do

$$
\mathfrak{R}\cdot\mathfrak{L}^*\equiv0(\bar{\mathfrak{R}});
\qquad
\bar{\mathfrak{R}}\bar{\mathfrak{L}}^{*}\equiv0(\mathfrak{R})
$$ {#f2}

[]{#b8 .cont} nên ta có

$$
\mathfrak{R}\equiv0(\bar{\mathfrak{R}});
\qquad
\bar{\mathfrak{R}}\equiv0(\mathfrak{R});
\qquad
\mathfrak{R}=\bar{\mathfrak{R}};
$$ {#f3}

[]{#b9 .cont} vậy các iđêan cô lập được xác định *duy nhất* bởi các iđêan nguyên tố liên kết. Đặc biệt, điều này cho một dạng mạnh hơn của các Định lý VII và IX về phân tích thành iđêan bất khả quy hay thành iđêan nguyên sơ lớn nhất, trong đó theo phần bổ sung của Định lý IX chỉ cần giả thiết biểu diễn là ngắn nhất. Tóm lại:

[]{#b10} *Định lý XIII. Trong mọi biểu diễn ngắn nhất của một iđêan thành bội chung nhỏ nhất của các iđêan bất khả quy (hay nguyên sơ lớn nhất), các iđêan bất khả quy (hay nguyên sơ lớn nhất) cô lập được xác định duy nhất; sự không duy nhất chỉ liên quan đến các iđêan bất khả quy (hay nguyên sơ lớn nhất) không cô lập*[^31]. *Tổng quát, các iđêan cô lập được xác định duy nhất bởi các iđêan nguyên tố liên kết.*

[]{#b11} Nếu trong một biểu diễn ngắn nhất như thế bằng các iđêan bất khả quy (hay nguyên sơ lớn nhất), các iđêan $\mathfrak{B}_i$ (hay $\mathfrak{Q}_j$) không cô lập, thì theo định nghĩa các phần bù $\mathfrak{A}_i$ (hay $\mathfrak{L}_j$) chia hết cho $\mathfrak{P}_i$ (hay $\mathfrak{P}_j$). Do đó ta có

$$
\mathfrak{A}_i^{\varrho_i}\equiv0(\mathfrak{B}_i)
\qquad \text{hay} \qquad
\mathfrak{L}_j^{\sigma_j}\equiv0(\mathfrak{Q}_j).
$$ {#f4}

[]{#b12} Ngược lại, từ việc các hệ thức này được thỏa suy ra rằng $\mathfrak{P}_i$ (hay $\mathfrak{P}_j$) là ước của ít nhất một iđêan nguyên tố liên kết của phần bù, do đó, theo []{.pb n=51}phần bổ sung của Định lý IX, cũng là ước của một iđêan nguyên tố liên kết của ước $\mathfrak{L}_j^*$ của $\mathfrak{L}_j$, ước cho một biểu diễn rút gọn đối với $\mathfrak{L}_j^*$; vậy $\mathfrak{B}_i$ (hay $\mathfrak{Q}_j$) không cô lập. Đặc biệt, các iđêan bất khả quy $\mathfrak{B}_i$ mà iđêan nguyên tố liên kết của chúng xuất hiện hơn một lần trong phân tích của $\mathfrak{M}$ thì luôn không cô lập. *Vậy các iđêan nguyên sơ không cô lập cũng được đặc trưng bởi tính chất là một lũy thừa của mỗi phần bù chia hết cho chúng; các iđêan nguyên sơ cô lập được đặc trưng bởi tính chất là điều này không thể được thỏa.*

[^30]: Nếu đưa vào các iđêan nguyên tố liên kết thông thường (cuối § 5), thì phải thêm điều kiện riêng là các iđêan nguyên tố liên kết của $\mathfrak{L}$ đều khác các iđêan nguyên tố liên kết của $\mathfrak{R}$. Vậy theo Định nghĩa VIa, không cần giả thiết biểu diễn là rút gọn đối với phần bù nữa.

[^31]: Với các iđêan đa thức, trong trường hợp phân tích thành các iđêan nguyên sơ lớn nhất, định lý này đã được Macaulay nêu ra mà không chứng minh; định nghĩa của ông về các iđêan nguyên sơ cô lập và không cô lập (imbedded) có thể xem là một dạng vô tỷ của định nghĩa nêu dưới đây.
