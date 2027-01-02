---
work: noether-idealtheorie
section: 13
title: "§ 12. Ví dụ từ lý thuyết ước sơ cấp"
lang: vi
translator: Claude Opus 5.6
source_hash: 89099e66e92ca54a
---

[]{#b1} Ở đây ta bàn về một cách nhìn lý thuyết ước sơ cấp do lý thuyết tổng quát ở trên gợi ra; còn bản thân lý thuyết này được giả thiết là *đã biết*.

[]{#b2} Giả sử $\Sigma$ là miền mọi ma trận gồm $n^2$ phần tử nguyên, với phép cộng và phép nhân được định nghĩa theo nghĩa thông thường của ma trận. Vậy $\Sigma$ là một *vành không giao hoán*; do đó các iđêan nói chung là một phía, các iđêan hai phía chỉ là trường hợp riêng[^48].

[]{#b3} Trước hết ta chứng tỏ rằng *mọi iđêan* đều là *iđêan chính*. Muốn vậy (với iđêan phía phải) []{.pb n=64}ta cho mỗi ma trận $A=(a_{ik})$ ứng với một môđun

$$
\mathsf{A}=(a_{11}\xi_1+\ldots+a_{1n}\xi_n,\ldots,
a_{n1}\xi_1+\ldots+a_{nn}\xi_n)
$$ {#f1}

[]{#b4 .cont} gồm các dạng tuyến tính có hệ số nguyên. Ngược lại, môđun này ứng với mọi ma trận cho một cơ sở của $\mathsf{A}$, tức là cùng với $A$ cũng ứng với $UA$, trong đó $U$ là unimodula. Tổng quát hơn, tích $PA$ ứng với một môđun $\mathsf{B}$ là bội của $\mathsf{A}$. Một dạng tuyến tính riêng lẻ của $\mathsf{A}$ được cho bởi những $P$ chỉ có một hàng khác không.

[]{#b5} Bây giờ gọi $A_1,A_2,\ldots,A_\nu,\ldots$ là tất cả các phần tử của một iđêan $\mathfrak{M}$; $\mathsf{A}_1,\mathsf{A}_2,\ldots,\mathsf{A}_\nu,\ldots$ là các môđun ứng với chúng, $\mathsf{A}$ là ước chung lớn nhất của các môđun này và $UA$ là ma trận tổng quát nhất ứng với môđun $\mathsf{A}$ ấy. Khi đó theo định nghĩa ước chung lớn nhất, mỗi dạng tuyến tính riêng lẻ của $\mathsf{A}$ ứng với một ma trận $P_1A_{i_1}+\ldots+P_\sigma A_{i_\sigma}$, trong đó theo điều trên các $P$ chỉ có một hàng khác không. Từ đó suy ra rằng ma trận $A$ ứng với một cơ sở của $\mathsf{A}$ cũng có một biểu diễn như thế, bây giờ với $P$ tổng quát, và do đó là một phần tử của $\mathfrak{M}$. Vì mỗi môđun $\mathsf{A}_i$ chia hết cho $\mathsf{A}$, nên mỗi ma trận $A_i$ chia hết cho $A$; *$A$, và tổng quát $UA$, lập thành một cơ sở của $\mathfrak{M}$.* Với iđêan phía trái, tương ứng ta phải xem các cột của mỗi ma trận là cơ sở của một môđun; mọi iđêan đều là iđêan chính; cùng với $A$ thì $AV$ cũng là một cơ sở của nó, trong đó $V$ là một ma trận unimodula bất kỳ.

[]{#b6} Để thiết lập mối liên hệ với lý thuyết ước sơ cấp, từ đây ta xét các *iđêan hai phía*; đặc biệt, với chúng, cùng với $A$ thì $PAQ$ cũng thuộc iđêan. Khi đó theo điều trên, cơ sở tổng quát nhất của một iđêan như thế là $UAV$, trong đó $U$ và $V$ là unimodula. Vậy các phần tử cơ sở lập thành trọn một *lớp các ma trận tương đương*[^49], và có quan hệ một đối một giữa iđêan và lớp, do đó cũng giữa iđêan và hệ ước sơ cấp $(a_1\mid a_2\mid\ldots\mid a_n)$ của lớp, trong đó như đã biết, các $a_i$ là số nguyên không âm, mỗi số là ước của số tiếp theo. Vậy ma trận của lớp có mặt trong dạng chuẩn tắc do các ước sơ cấp xác định có thể được xem là một cơ sở đặc biệt của iđêan; từ tính chia hết của các iđêan, hay của các lớp, suy ra tính chia hết của các ước sơ cấp, và ngược lại.

[]{#b7} Nhưng Du Pasquier, bài đã dẫn § 11, đã chứng tỏ rằng với mọi iđêan hai phía, hạng bằng $n$ và mọi ước sơ cấp đều trùng nhau. Vì thế, để có thể xét trường hợp ước sơ cấp tổng quát, ta phải xuất phát không phải từ các iđêan, mà trực tiếp từ các lớp hai phía (cũng được ký hiệu bằng chữ Đức hoa). []{.pb n=65}Ở đây một lớp $\mathfrak{A}=UAV$ chia hết cho một lớp khác $\mathfrak{B}$, nếu $A=PBQ$.

[]{#b8} Tổng quát ta có: *Bội chung nhỏ nhất (ước chung lớn nhất) của hai lớp thu được bằng cách lập bội chung nhỏ nhất (ước chung lớn nhất) của các hệ ước sơ cấp tương ứng*[^50]. Thật vậy, giả sử $(a_1\mid a_2\mid\ldots a_n)$; $(b_1\mid b_2\mid\ldots b_n)$; $(c_1\mid c_2\mid\ldots c_n)$, trong đó $c_i=[a_i,b_i]$, lần lượt là các hệ ước sơ cấp của $\mathfrak{A}$, $\mathfrak{B}$, $\mathfrak{C}^*$, và $\mathfrak{C}=[\mathfrak{A},\mathfrak{B}]$. Khi đó $\mathfrak{C}^*$ chia hết cho $\mathfrak{A}$ và $\mathfrak{B}$, do đó chia hết cho $\mathfrak{C}$; ngược lại các ước sơ cấp của $\mathfrak{C}$ chia hết cho các ước sơ cấp của $\mathfrak{C}^*$, vậy $\mathfrak{C}$ chia hết cho $\mathfrak{C}^*$ và do đó $\mathfrak{C}=\mathfrak{C}^*$. Chứng minh cho ước chung lớn nhất cũng tương tự.

[]{#b9} Vậy biểu diễn duy nhất của các ước sơ cấp $a_i$ thành bội chung nhỏ nhất của các lũy thừa nguyên tố ứng với một biểu diễn của $\mathfrak{A}$ thành bội chung nhỏ nhất của các lớp $\mathfrak{Q}$ có các ước sơ cấp là lũy thừa của *một* số nguyên tố, viết bằng ký hiệu

$$
\mathfrak{Q}\sim(p^{r_1}\mid p^{r_2}\mid\ldots p^{r_\varrho}\mid0\mid\ldots\mid0);
\qquad r_1\leqq r_2\leqq\ldots\leqq r_\varrho.
$$ {#f2}

[]{#b10 .cont} Đặc biệt, nếu hạng $\varrho$ bằng $n$, thì ở đây ta có một phân tích thành các lớp nguyên tố cùng nhau và bất khả quy theo nghĩa nguyên tố cùng nhau; phân tích này là duy nhất, mặc dù miền không giao hoán.

[]{#b11} Các lớp $\mathfrak{Q}$ lại có thể phân tích tiếp thành các lớp ứng với hệ ước sơ cấp:

$$
\begin{gathered}
\mathfrak{B}_1\sim(p^{r_1}\mid\ldots p^{r_1});\quad
\mathfrak{B}_2\sim(1\mid p^{r_2}\mid\ldots p^{r_2});\quad \ldots;\\
\mathfrak{B}_\varrho\sim(1\mid\ldots 1\mid p^{r_\varrho}\mid\ldots p^{r_\varrho});\quad
\mathfrak{B}_{\varrho+1}\sim(1\mid\ldots 1\mid0\mid\ldots 0),
\end{gathered}
$$ {#f3}

[]{#b12 .cont} trong đó ở mỗi $\mathfrak{B}_\nu$, số $1$ xuất hiện $(\nu-1)$ lần. Nếu chẳng hạn $r_1=r_2=\ldots=r_\mu=0$, thì $\mathfrak{B}_1\ldots \mathfrak{B}_\mu$ bằng lớp đơn vị và do đó phải bỏ đi trong phân tích; điều tương tự đúng cho $\mathfrak{B}_{\varrho+1}$, nếu $\varrho=n$. Hơn nữa, nếu chẳng hạn $r_\nu=r_{\nu+1}=\ldots=r_{\nu+\lambda}$, thì $\mathfrak{B}_{\nu+1},\ldots \mathfrak{B}_{\nu+\lambda}$ là các ước thực sự của $\mathfrak{B}_\nu$, do đó cũng phải loại đi. Gọi $\mathfrak{B}_{i_1}\ldots \mathfrak{B}_{i_k}$ là các lớp còn lại; bây giờ chúng cho một biểu diễn ngắn nhất, và $\mathfrak{Q}=[\mathfrak{B}_{i_1}\ldots \mathfrak{B}_{i_k}]$ là *phân tích duy nhất của $\mathfrak{Q}$ thành các lớp bất khả quy.* Thật vậy, giả sử $\mathfrak{B}_\nu\sim(1\mid\ldots 1\mid p^{r_\nu}\mid\ldots p^{r_\nu})$ biểu diễn được thành bội chung nhỏ nhất của $\mathfrak{C}\sim(1\mid\ldots 1\mid p^{s_1}\mid\ldots p^{s_\lambda})$ và $\mathfrak{D}\sim(1\mid\ldots 1\mid p^{t_1}\mid\ldots p^{t_\mu})$: khi đó trong hệ ước sơ cấp của $\mathfrak{C}$ []{.pb n=66}và của $\mathfrak{D}$, ở $(\nu-1)$ vị trí đầu phải là số $1$; ở vị trí thứ $\nu$, số mũ $s_1$ hoặc $t_1$, chẳng hạn $s_1$, phải bằng $r_\nu$. Nhưng vì $r_\nu=s_1\leqq s_2\leqq s_\lambda\leqq r_\nu$, nên $\mathfrak{C}=\mathfrak{B}_\nu$; vậy $\mathfrak{B}_\nu$ *bất khả quy*[^51]. Điều tương tự đúng cho $\mathfrak{B}_{\varrho+1}$, ở đó phải thay $p$ bằng $0$. Mỗi lớp bất khả quy này, như việc lập bội chung nhỏ nhất cho thấy, cho một số mũ nhất định và vị trí mà số mũ ấy xuất hiện lần đầu trong hệ ước sơ cấp của $\mathfrak{Q}$, hay của $\mathfrak{A}$, còn $\mathfrak{B}_{\varrho+1}$ cho hạng. Vì các số này được hệ ước sơ cấp của $\mathfrak{Q}$, hay của $\mathfrak{A}$, xác định duy nhất, và vì quan hệ giữa các ước sơ cấp và lớp là một đối một, nên phân tích của $\mathfrak{Q}$, cũng như của một lớp bất kỳ, thành các lớp bất khả quy là *duy nhất*. Tóm lại có thể nói: *Mọi lớp hai phía $\mathfrak{A}$ gồm các ma trận nguyên có số phần tử bị chặn đều biểu diễn được một cách duy nhất thành bội chung nhỏ nhất của hữu hạn lớp hai phía bất khả quy. Ở đây mỗi lớp bất khả quy đại diện cho một ước nguyên tố cố định của hệ ước sơ cấp của $\mathfrak{A}$, một số mũ tương ứng và vị trí mà số mũ này xuất hiện lần đầu. Lớp bất khả quy ứng với ước $0$ cho hạng của $\mathfrak{A}$.*

[]{#b14} *Erlangen*, tháng 10 năm 1920.

[]{#b15 .center} (Nhận ngày 16. 10. 1920.)

[^48]: Lý thuyết iđêan của các miền này là đối tượng của các bài của Du Pasquier: Zahlentheorie der Tettarionen, Dissertation Zürich, Vierteljahrsschr. d. Naturf. Ges. Zürich, 51 (1906). Zur Theorie der Tettarionenideale, ibid., 52 (1907). Nội dung của bài thứ hai là chứng minh rằng mọi iđêan đều là iđêan chính.

[^49]: Các phần tử cơ sở của các iđêan một phía ứng với các lớp phải, và tương ứng, các lớp trái.

[^50]: Trong bài: Zur Theorie der Moduln, Math. Ann. 52 (1899), tr. 1, E. Steinitz định nghĩa bội chung nhỏ nhất (ước chung lớn nhất) của các lớp qua bội chung nhỏ nhất và ước chung lớn nhất của các hệ sơ cấp. Độc lập với ông, bội chung nhỏ nhất của các lớp có mặt dưới tên “phép hợp thành đồng dư” (Kongruenzkomposition) ở H. Brandt, Komposition der binären quadratischen Formen relativ einer Grundform, J. f. M. 150 (1919), tr. 1.

[^51]: Trái lại, các $\mathfrak{B}$ vẫn còn khả quy thành các lớp một phía; ở đây không còn quan hệ xác định duy nhất giữa các ước sơ cấp và lớp, và do đó cũng không có phân tích duy nhất thành các lớp một phía bất khả quy. Chẳng hạn, ví dụ sau đây do H. Brandt cho tôi biết, về phân tích thành các lớp phía phải, cho thấy điều đó (ở đây các lớp được biểu diễn bằng một ma trận cơ sở, hay bằng môđun tương ứng): $\mathfrak{B}=[\mathfrak{C}_1,\mathfrak{C}_2]=[\mathfrak{D}_1,\mathfrak{D}_2]$; $\mathfrak{B}\sim\begin{pmatrix}p&0\\0&p\end{pmatrix}$; $\mathfrak{C}_1\sim\begin{pmatrix}1&0\\0&p\end{pmatrix}$; $\mathfrak{C}_2\sim\begin{pmatrix}p&0\\0&1\end{pmatrix}$; $\mathfrak{D}_1\sim\begin{pmatrix}1&0\\0&p\end{pmatrix}$; $\mathfrak{D}_2\sim\begin{pmatrix}p&0\\(p-1)&1\end{pmatrix}$. Quả thật mỗi môđun $(\xi,p\eta)$; $(p\xi,\eta)$; $(p\xi,(p-1)\xi+\eta)$ chỉ có một ước thực sự là môđun $(\xi,\eta)$; do đó chúng bất khả quy, và chúng cũng khác nhau.
