---
work: noether-idealtheorie
section: 6
title: "§ 5. Biểu diễn một iđêan thành bội chung nhỏ nhất của các iđêan nguyên sơ lớn nhất. Tính duy nhất của các iđêan nguyên tố liên kết"
lang: vi
translator: Claude Opus 5.6
source_hash: f2e2a009da635684
---

[]{#b1} *Định nghĩa IV. Một biểu diễn ngắn nhất $\mathfrak{M}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_\alpha]$ được gọi là bội chung nhỏ nhất của các iđêan nguyên sơ lớn nhất, nếu mọi $\mathfrak{Q}$ đều nguyên sơ, nhưng bội chung nhỏ nhất của hai $\mathfrak{Q}$ thì không còn nguyên sơ nữa.*

[]{#b2} Luôn tồn tại ít nhất một biểu diễn như thế; điều này suy ra từ biểu diễn của $\mathfrak{M}$ thành bội chung nhỏ nhất của các iđêan bất khả quy. Thật vậy, các iđêan này đều nguyên sơ; khi đó hoặc ta đã có một biểu diễn bằng các iđêan nguyên sơ lớn nhất, hoặc bội chung nhỏ nhất của hai iđêan nào đó lại nguyên sơ. Vì ở đây số iđêan đã giảm đi một, nên lặp lại cách làm này, sau hữu hạn bước ta đến biểu diễn mong muốn.

[]{#b3} Biểu diễn này rút gọn theo Bổ đề IV. Ngược lại, mọi biểu diễn rút gọn bằng các iđêan nguyên sơ lớn nhất đều thu được theo cách này, như việc phân tích các $\mathfrak{Q}$ thành iđêan bất khả quy cho thấy.

[]{#b4} Để từ Định lý VII suy ra ở đây một định lý duy nhất tương ứng, cần xét mối liên hệ với các iđêan nguyên tố liên kết, theo

[]{#b5} *Định lý VIII. Nếu các iđêan nguyên sơ $\mathfrak{N}_1,\mathfrak{N}_2,\ldots,\mathfrak{N}_\lambda$ đều có cùng một iđêan nguyên tố liên kết $\mathfrak{P}$, thì bội chung nhỏ nhất $\mathfrak{Q}=[\mathfrak{N}_1,\mathfrak{N}_2,\ldots,\mathfrak{N}_\lambda]$ của chúng cũng nguyên sơ và có $\mathfrak{P}$ là iđêan nguyên tố liên kết. Ngược lại, nếu $\mathfrak{Q}=[\mathfrak{N}_1\ldots\mathfrak{N}_\lambda]$ là một biểu diễn rút gọn của iđêan nguyên sơ $\mathfrak{Q}$, thì mọi $\mathfrak{N}_i$ đều nguyên sơ và có iđêan nguyên tố liên kết là iđêan nguyên tố liên kết $\mathfrak{P}$ của $\mathfrak{Q}$.*

[]{#b6} Để chứng minh phần thứ nhất của khẳng định, trước hết nhận xét rằng từ $\mathfrak{P}^{\varrho_i}\equiv0(\mathfrak{N}_i)$ với mọi $i$ cũng suy ra: $\mathfrak{P}^\tau\equiv0(\mathfrak{Q})$, trong đó $\tau$ là số lớn nhất trong các chỉ số $\varrho_i$. Vì $\mathfrak{P}$ cũng là ước của $\mathfrak{Q}$, nên $\mathfrak{P}$ nhất thiết là iđêan nguyên tố liên kết, nếu $\mathfrak{Q}$ nguyên sơ. Từ

$$
\mathfrak{A}\cdot\mathfrak{B}\equiv0(\mathfrak{Q});\qquad
\mathfrak{B}^k\not\equiv0(\mathfrak{Q})\quad\text{(với mọi }k)
$$ {#f1}

[]{#b7 .cont} do đó suy ra

$$
\mathfrak{B}\not\equiv0(\mathfrak{P});
\quad\text{do đó}\quad
\mathfrak{B}^k\not\equiv(\mathfrak{N}_i)\quad\text{(với mọi }k);
$$ {#f2}

[]{#b8 .cont} và vì thế $\mathfrak{A}\equiv0(\mathfrak{N}_i)$; do đó $\mathfrak{A}\equiv0(\mathfrak{Q})$; như vậy đã chứng tỏ $\mathfrak{Q}$ nguyên sơ và $\mathfrak{P}$ là iđêan nguyên tố liên kết.

[]{#b9} []{.pb n=43}Ngược lại, trước hết giả sử

$$
\mathfrak{Q}=[\mathfrak{N}_1\ldots\mathfrak{N}_\lambda]=[\mathfrak{N}_i,\mathfrak{L}_i]
$$ {#f3}

[]{#b10 .cont} là một biểu diễn ngắn nhất của $\mathfrak{Q}$ bằng các iđêan *nguyên sơ* $\mathfrak{N}_i$, và $\mathfrak{P}_i$ lần lượt là các iđêan nguyên tố liên kết. Từ

$$
\mathfrak{L}_i\cdot\mathfrak{N}_i\equiv0(\mathfrak{Q});\qquad
\mathfrak{L}_i\not\equiv0(\mathfrak{Q})
$$ {#f4}

[]{#b11 .cont} (vì biểu diễn là ngắn nhất), khi đó ta có:

$$
\mathfrak{N}_i^{\sigma_i}\equiv0(\mathfrak{Q});\qquad
\text{hay}\qquad
\mathfrak{P}_i^{\varrho_i\sigma_i}\equiv0(\mathfrak{Q}).
$$ {#f5}

[]{#b12} Vì $\mathfrak{P}_i$ đồng thời là ước của $\mathfrak{Q}$, nên với mọi $i$, $\mathfrak{P}_i$ trùng với iđêan nguyên tố liên kết $\mathfrak{P}$ của $\mathfrak{Q}$.

[]{#b13} Còn phải chứng tỏ rằng trong *mọi* biểu diễn *rút gọn* $\mathfrak{Q}=[\mathfrak{N}_1\ldots\mathfrak{N}_\lambda]$ các $\mathfrak{N}_i$ đều nguyên sơ[^22]. Muốn vậy, ta phân tích các $\mathfrak{N}_i$ thành các iđêan bất khả quy $\mathfrak{B}$ của chúng; trong biểu diễn *ngắn nhất* $\mathfrak{Q}=[\mathfrak{B}_1\ldots\mathfrak{B}_\mu]$ thu được như thế, mỗi iđêan đều nguyên sơ và, theo điều vừa chứng minh, có $\mathfrak{P}$ là iđêan nguyên tố liên kết. Nhưng khi đó, theo phần thứ nhất của định lý đã chứng minh ở trên, điều tương tự đúng cho mỗi $\mathfrak{N}_i$; như vậy *Định lý* VIII *được chứng minh đầy đủ*.

[]{#b14} *Bổ sung.* Từ đó còn suy ra rằng một *iđêan nguyên tố nhất thiết bất khả quy*. Thật vậy, từ biểu diễn rút gọn $\mathfrak{P}=[\mathfrak{N},\mathfrak{L}]$, theo Định lý VIII ta được: $\mathfrak{N}\equiv0(\mathfrak{P})$; vì $\mathfrak{P}\equiv0(\mathfrak{N})$ nên $\mathfrak{P}=\mathfrak{N}$, và tương tự $\mathfrak{P}=\mathfrak{L}$. Tính bất khả quy của $\mathfrak{P}$ cũng thu được trực tiếp: từ $\mathfrak{P}=[\mathfrak{N},\mathfrak{L}]$ suy ra: $\mathfrak{N}\cdot\mathfrak{L}\equiv0(\mathfrak{P})$; $\mathfrak{N}\not\equiv(\mathfrak{P})$; $\mathfrak{L}\not\equiv0(\mathfrak{P})$, mâu thuẫn với tính chất định nghĩa của iđêan nguyên tố.

[]{#b15} Bây giờ giả sử

$$
\mathfrak{M}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_\alpha]=[\bar{\mathfrak{Q}}_1\ldots\bar{\mathfrak{Q}}_\beta]
$$ {#f6}

[]{#b16 .cont} là hai biểu diễn rút gọn của $\mathfrak{M}$ thành bội chung nhỏ nhất của các iđêan nguyên sơ lớn nhất. Khi phân tích các $\mathfrak{Q}$ thành các iđêan bất khả quy $\mathfrak{B}$ của chúng, và tương ứng, các $\bar{\mathfrak{Q}}$ thành các iđêan bất khả quy $\mathfrak{D}$, ta được hai biểu diễn rút gọn của $\mathfrak{M}$ thành bội chung nhỏ nhất của các iđêan bất khả quy, trong đó theo Định lý VII cả số thành phần lẫn các iđêan nguyên tố liên kết đều trùng nhau. Theo Định lý VIII, mọi iđêan bất khả quy $\mathfrak{B}$ xuất hiện ở một $\mathfrak{Q}_i$ cố định đều có *cùng một iđêan nguyên tố liên kết* $\mathfrak{P}_i$; còn $\mathfrak{P}_k$ liên kết với $\mathfrak{Q}_k$ thì nhất thiết khác nó, vì nếu không thì theo Định lý VIII ta không có một biểu diễn []{.pb n=44}bằng các iđêan nguyên sơ lớn nhất. Vậy số $\alpha$ các $\mathfrak{Q}$ bằng số các iđêan nguyên tố liên kết $\mathfrak{P}$ khác nhau của các $\mathfrak{B}$; các $\mathfrak{P}$ khác nhau này chính là các iđêan nguyên tố liên kết của các $\mathfrak{Q}$. Điều tương tự đúng cho các $\bar{\mathfrak{Q}}$ đối với việc phân tích chúng thành các $\mathfrak{D}$. Vậy từ Định lý VII suy ra *số các $\mathfrak{Q}$ và số các $\bar{\mathfrak{Q}}$ bằng nhau*, và *các iđêan nguyên tố liên kết của chúng trùng nhau*. Đồng thời ta thấy rằng việc gộp các iđêan bất khả quy thành các iđêan nguyên sơ lớn nhất, nêu ở đầu mục này, là gộp tất cả các iđêan có cùng iđêan nguyên tố liên kết, và chỉ những iđêan ấy. Định lý VIII còn cho thấy tính bất khả quy của các iđêan nguyên sơ lớn nhất: chúng không có biểu diễn rút gọn nào thành bội chung nhỏ nhất của các iđêan nguyên sơ lớn nhất.

[]{#b17} Tóm lại, đã chứng minh:

[]{#b18} *Định lý IX. Trong hai biểu diễn rút gọn của một iđêan thành bội chung nhỏ nhất của các iđêan nguyên sơ lớn nhất, số thành phần là như nhau, và các iđêan nguyên tố liên kết, vốn đôi một khác nhau, cũng trùng nhau.* Nói cách khác: *Có thể cho mỗi $\mathfrak{Q}$ ứng một đối một với một $\bar{\mathfrak{Q}}$ sao cho một lũy thừa của $\mathfrak{Q}$ chia hết cho $\bar{\mathfrak{Q}}$, và ngược lại*[^23]. — *Các $\mathfrak{Q}$ và $\bar{\mathfrak{Q}}$ có tính bất khả quy đối với phân tích thành các iđêan nguyên sơ lớn nhất.*

[]{#b19} *Bổ sung.* Cần nhận xét rằng Định lý IX về căn bản vẫn đúng, nếu thay vì biểu diễn rút gọn ta chỉ giả thiết biểu diễn *ngắn nhất*. Khi đó nếu chẳng hạn $\mathfrak{M}=[\mathfrak{Q}_1\ldots\mathfrak{Q}_i^*\ldots\mathfrak{Q}_\alpha]$ rút gọn đối với $\mathfrak{Q}_i^*$, và $\mathfrak{Q}_i^*$ là một ước thực sự của $\mathfrak{Q}_i$, $\mathfrak{L}_i$ là phần bù của $\mathfrak{Q}_i$, thì theo Bổ đề IV: $\mathfrak{Q}_i=[\mathfrak{Q}_i^*,(\mathfrak{L}_i,\mathfrak{Q}_i)]$; và biểu diễn này rút gọn đối với $\mathfrak{Q}_i^*$. Vậy theo Định lý VIII, mà khi áp dụng nếu cần phải thay $(\mathfrak{L}_i,\mathfrak{Q}_i)$ bằng một ước thực sự, $\mathfrak{Q}_i^*$ nguyên sơ và có cùng iđêan nguyên tố liên kết $\mathfrak{P}_i$ như $\mathfrak{Q}_i$. Tiếp tục cách làm này ta thấy mỗi biểu diễn như thế có thể được cho ứng với một biểu diễn rút gọn bằng các iđêan nguyên sơ lớn nhất, sao cho số thành phần và các iđêan nguyên tố liên kết trùng nhau. *Vậy với biểu diễn ngắn nhất cũng đúng rằng: trong hai biểu diễn khác nhau, số thành phần và các iđêan nguyên tố liên kết trùng nhau.*

[]{#b20} Các iđêan nguyên tố liên kết, đôi một khác nhau, được xác định *duy nhất* như thế sẽ được gọi ngắn gọn là “*các iđêan nguyên tố liên kết của $\mathfrak{M}$*”.

[^22]: Ở đây điều kiện biểu diễn rút gọn là thiết yếu, như ví dụ sau về một biểu diễn không rút gọn cho thấy: $\mathfrak{Q}=[x^2,xy,y^\lambda]=[(x^2,xy,y^2,yz),(x,y^\lambda)]$, trong đó $\lambda\geqq2$. Ở đây $(x^2,xy,y^2,yz)=[(x^2,y),(x,y^2,z)]$ không nguyên sơ theo điều đã chứng minh ở trên; vì biểu diễn sau là một biểu diễn ngắn nhất bằng các iđêan nguyên sơ, nhưng các iđêan nguyên tố liên kết $(x,y)$ và $(x,y,z)$ khác nhau. ($\mathfrak{Q}$ nguyên sơ theo $^{19)}$.)

[^23]: Một ví dụ về các biểu diễn khác nhau là ví dụ đã cho ở $^{12)}$ về Định lý II: $(x^2,xy)=[(x),(x^2,\mu x+y)]$ với $\mu$ tùy ý. Vì các iđêan nguyên tố liên kết $\mathfrak{P}_1=(x)$; $\mathfrak{P}_2=(x,y)$ khác nhau, nên đây là các iđêan nguyên sơ lớn nhất. — Về tính duy nhất của các iđêan nguyên sơ lớn nhất “cô lập”, xem § 7.
