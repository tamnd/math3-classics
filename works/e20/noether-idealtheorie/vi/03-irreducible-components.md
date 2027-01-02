---
work: noether-idealtheorie
section: 3
title: "§ 2. Biểu diễn một iđêan thành bội chung nhỏ nhất của hữu hạn iđêan bất khả quy"
lang: vi
translator: Claude Opus 5.6
source_hash: e44d7356d3a3aaf8
---

[]{#b1} *Bội chung nhỏ nhất* $[\mathfrak{B}_1,\mathfrak{B}_2,\ldots,\mathfrak{B}_k]$ của các iđêan $\mathfrak{B}_1,\mathfrak{B}_2,\ldots,\mathfrak{B}_k$ được định nghĩa như thường lệ là tập hợp tất cả các phần tử chia hết cho $\mathfrak{B}_1$, cho $\mathfrak{B}_2$, $\ldots$ và cho $\mathfrak{B}_k$; ký hiệu:

$$
\text{từ } f\equiv0(\mathfrak{B}_i),\quad (i=1,2,\ldots,k),
\quad\text{suy ra: }\quad
f\equiv0([\mathfrak{B}_1,\mathfrak{B}_2,\ldots,\mathfrak{B}_k])
$$ {#f1}

[]{#b2 .cont} và ngược lại. Bội chung nhỏ nhất lại là một iđêan; các iđêan $\mathfrak{B}_i$ cũng được gọi là *các thành phần của phân tích*.

[]{#b3} *Định nghĩa I. Một biểu diễn $\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]$ được gọi là biểu diễn rút gọn nếu không $\mathfrak{B}_i$ nào là ước của bội chung nhỏ nhất $\mathfrak{A}_i$ của các iđêan còn lại, và nếu không $\mathfrak{B}_i$ nào có thể thay được bằng một ước thực sự[^10]. Nếu các điều kiện chỉ được thỏa cho iđêan $\mathfrak{B}_i$ thì []{.pb n=32}biểu diễn được gọi là rút gọn đối với $\mathfrak{B}_i$. Bội chung nhỏ nhất $\mathfrak{A}_i=[\mathfrak{B}_1,\ldots,\mathfrak{B}_{i-1},\mathfrak{B}_{i+1},\ldots,\mathfrak{B}_k]$ được gọi là phần bù của $\mathfrak{B}_i$. Những biểu diễn chỉ thỏa điều kiện thứ nhất được gọi là biểu diễn ngắn nhất.*

[]{#b4} Khi biểu diễn một iđêan thành bội chung nhỏ nhất, chỉ cần xét các biểu diễn rút gọn, theo

[]{#b5} *Bổ đề I. Mọi biểu diễn của một iđêan thành bội chung nhỏ nhất của hữu hạn iđêan đều có thể thay, theo ít nhất một cách, bằng một biểu diễn rút gọn; nói riêng, có thể đạt được một biểu diễn như thế bằng cách phân tích liên tiếp.*

[]{#b6} Thật vậy, gọi $\mathfrak{M}=[\mathfrak{B}_1^*\ldots\mathfrak{B}_l^*]$ là một biểu diễn bất kỳ của $\mathfrak{M}$; ta lần lượt bỏ đi những $\mathfrak{B}_i^*$ là ước của bội chung nhỏ nhất của các iđêan được giữ lại. Vì các iđêan còn lại vẫn cho $\mathfrak{M}$, nên trong biểu diễn thu được như vậy:

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_k]=[\mathfrak{A}_i,\mathfrak{B}_i]
$$ {#f2}

[]{#b7 .cont} điều kiện thứ nhất được thỏa, tức là nó là một biểu diễn ngắn nhất; và điều kiện này vẫn được thỏa nếu ta thay một $\mathfrak{B}_i$ bất kỳ bằng một ước thực sự. Còn điều kiện thứ hai thì theo định lý về dây chuyền hữu hạn (Định lý I) luôn có thể làm cho thỏa được. Thật vậy, đặt:

$$
\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{B}_i]=[\mathfrak{A}_i,\mathfrak{B}_i^{(1)}]
=\ldots=[\mathfrak{A}_i,\mathfrak{B}_i^{(\nu)}],\ldots,
$$ {#f3}

[]{#b8 .cont} trong đó mỗi $\mathfrak{B}_i^{(\nu)}$ là ước thực sự của iđêan đứng ngay trước, thì theo định lý này dây chuyền $\mathfrak{B}_i,\mathfrak{B}_i^{(1)},\ldots,\mathfrak{B}_i^{(\nu)},\ldots$ phải dừng sau hữu hạn bước; vậy trong biểu diễn: $\mathfrak{M}=[\mathfrak{A}_i,\mathfrak{B}_i^{(n)}]$, không thể thay $\mathfrak{B}_i^{(n)}$ bằng một ước thực sự nào; và điều này càng đúng khi thay $\mathfrak{A}_i$ bằng một ước thực sự. Vậy nếu lần lượt áp dụng cách làm này cho từng $\mathfrak{B}_i$, mỗi lần lập phần bù với các $\mathfrak{B}$ đã rút gọn, thì ta được một biểu diễn rút gọn[^11].

[]{#b9} Để thu được một biểu diễn như thế bằng cách liên tiếp, cần chứng minh rằng từ các biểu diễn rút gọn riêng lẻ:

$$
\mathfrak{M}=[\mathfrak{B}_1,\mathfrak{C}_1],\quad
\mathfrak{C}_1=[\mathfrak{B}_2,\mathfrak{C}_2],\quad\ldots,\quad
\mathfrak{C}_{l-1}=[\mathfrak{B}_l,\mathfrak{C}_l]
$$ {#f4}

[]{#b10 .cont} suy ra biểu diễn sinh ra từ chúng: $\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_l\mathfrak{C}_l]$ []{.pb n=33}cũng rút gọn. Muốn vậy chỉ cần chứng minh rằng cùng với các biểu diễn rút gọn:

$$
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_\varrho\mathfrak{C}];\qquad
\mathfrak{C}=[\mathfrak{C}_1,\mathfrak{C}_2]\quad\text{thì}\quad
\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_\varrho\mathfrak{C}_1\mathfrak{C}_2]
$$ {#f5}

[]{#b11 .cont} rút gọn. Thật vậy, ở đây theo giả thiết không $\mathfrak{B}$ nào là ước của phần bù của nó; nếu điều đó xảy ra với một $\mathfrak{C}_i$, thì trái với giả thiết, trong biểu diễn thứ nhất có thể thay $\mathfrak{C}$ bằng một ước thực sự, vì theo biểu diễn rút gọn thứ hai, $\mathfrak{C}_1$ và $\mathfrak{C}_2$ là ước thực sự của $\mathfrak{C}$; vậy biểu diễn là ngắn nhất. Hơn nữa, theo giả thiết không thể thay $\mathfrak{B}$ nào bằng một ước thực sự; nếu làm được điều đó với một $\mathfrak{C}_i$, thì trái với giả thiết, điều đó ứng với việc thay $\mathfrak{C}$ bằng một ước thực sự, vì biểu diễn của $\mathfrak{C}$ là rút gọn. Vậy *bổ đề được chứng minh*.

[]{#b12} *Định nghĩa II. Một iđêan $\mathfrak{M}$ được gọi là khả quy nếu nó biểu diễn được thành bội chung nhỏ nhất của hai ước thực sự; trong trường hợp ngược lại, $\mathfrak{M}$ được gọi là bất khả quy.*

[]{#b13} Nhờ Định lý I về dây chuyền hữu hạn và dùng biểu diễn rút gọn, bây giờ ta chứng minh

[]{#b14} *Định lý II. Mọi iđêan đều biểu diễn được thành bội chung nhỏ nhất của hữu hạn iđêan bất khả quy*[^12].

[]{#b15} Thật vậy, một iđêan $\mathfrak{M}$ bất kỳ hoặc là bất khả quy; khi đó $\mathfrak{M}=[\mathfrak{M}]$ là một biểu diễn như Định lý II đòi hỏi; hoặc là ta có $\mathfrak{M}=[\mathfrak{B}_1,\mathfrak{C}_1]$, trong đó $\mathfrak{B}_1,\mathfrak{C}_1$ là ước thực sự của $\mathfrak{M}$, và theo Bổ đề I có thể giả sử biểu diễn là rút gọn. Với $\mathfrak{C}_1$ cũng có hai khả năng như thế; hoặc nó bất khả quy, hoặc có một biểu diễn rút gọn: $\mathfrak{C}_1=[\mathfrak{B}_2,\mathfrak{C}_2]$.

[]{#b16} Tiếp tục như vậy, ta được dãy các biểu diễn rút gọn:

$$
\begin{aligned}
\mathfrak{M}&=[\mathfrak{B}_1,\mathfrak{C}_1];\qquad
\mathfrak{C}_1=[\mathfrak{B}_2,\mathfrak{C}_2];\quad\ldots,\\
\mathfrak{C}_{\nu-1}&=[\mathfrak{B}_\nu,\mathfrak{C}_\nu];\quad\ldots.
\end{aligned} \tag{1}
$$ {#f6}

[]{#b17} Vậy trong dây chuyền $\mathfrak{C}_1,\mathfrak{C}_2,\ldots,\mathfrak{C}_\nu,\ldots$, mỗi $\mathfrak{C}_i$ là ước thực sự của iđêan đứng ngay trước, và do đó dây chuyền dừng sau hữu hạn bước; có một chỉ số $n$ sao cho $\mathfrak{C}_n$ bất khả quy. Hơn nữa, theo Bổ đề I, biểu diễn: $\mathfrak{M}=[\mathfrak{B}_1\ldots\mathfrak{B}_n\mathfrak{C}_n]$ là rút gọn; vậy $\mathfrak{C}_n$ không thể là ước của phần bù $\mathfrak{A}_n$ của nó, và trong biểu diễn: $\mathfrak{M}=[\mathfrak{A}_n,\mathfrak{C}_n]$ không thể thay $\mathfrak{C}_n$ bằng một ước thực sự nào. Nếu cần, ta thay []{.pb n=34}$\mathfrak{A}_n$ bằng một ước thực sự[^13] để biểu diễn trở thành rút gọn; như vậy đã chứng minh rằng mọi *iđêan khả quy đều có một biểu diễn rút gọn thành bội chung nhỏ nhất của một iđêan bất khả quy và một iđêan bù với nó*. Vậy trong dãy (1), không mất tính tổng quát, có thể giả sử mọi $\mathfrak{B}_i$ đều bất khả quy; lặp lại lập luận trên ta được sự tồn tại của một $\mathfrak{C}_n$ bất khả quy, và *Định lý* II *được chứng minh*.

[^10]: Một ví dụ về biểu diễn không rút gọn là: $(x^2,xy)=[(x),(x^2,xy,y^\lambda)]$ với mọi số mũ $\lambda\geqq2$; biểu diễn $[(x),(x^2,y)]$ ứng với $\lambda=1$ là một biểu diễn rút gọn tương ứng. (K. Hentzelt, người đã ngã xuống trong chiến tranh, cho tôi biết biểu diễn này như là ví dụ đơn giản nhất về một phân tích không duy nhất thành iđêan nguyên sơ.)

[^11]: Ví dụ trên cho thấy một biểu diễn như thế không được xác định duy nhất bởi biểu diễn đã cho. Với $(x^2,xy)=[(x),(x^2,xy,y^\lambda)]$, trong đó $\lambda\geqq2$, ngoài $[(x),(x^2,y)]$ thì $[(x),(x^2,\mu x+y)]$ với $\mu$ bất kỳ cũng là một biểu diễn rút gọn.

[^12]: Ví dụ trên cho thấy một biểu diễn như thế nói chung không duy nhất: $(x^2,xy)=[(x),(x^2,\mu x+y)]$. Hai thành phần đều bất khả quy với $\mu$ bất kỳ. Thật vậy, mọi ước của $(x)$ đều có dạng $(x,g(y))$, trong đó $g(y)$ là một đa thức theo $y$; vậy bội chung nhỏ nhất của hai ước như thế cũng có dạng này, tức là một ước thực sự của $(x)$; $(x^2,\mu x+y)$ chỉ có *một* ước là $(x,y)$, nên nhất thiết cũng bất khả quy.

[^13]: Thật ra biểu diễn cũng rút gọn đối với $\mathfrak{A}_n$, như sẽ được chứng minh ở § 3 (Bổ đề IV) dưới dạng mệnh đề đảo của Bổ đề I.
