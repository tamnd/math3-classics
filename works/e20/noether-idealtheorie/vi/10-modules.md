---
work: noether-idealtheorie
section: 10
title: "§ 9. Mở rộng việc nghiên cứu sang môđun. Sự bằng nhau của số thành phần trong các phân tích thành môđun bất khả quy"
lang: vi
translator: Claude Opus 5.6
source_hash: 6f7638008bfdd1af
---

[]{#b1} []{.pb n=54}Bây giờ ta chứng tỏ rằng nội dung của ba mục đầu, vốn nói về các iđêan *bất khả quy* chứ không phải về các iđêan nguyên sơ và nguyên tố, vẫn đúng dưới những giả thiết yếu hơn. Thật vậy, các mục ấy không dùng luật giao hoán của phép nhân và chỉ dựa vào tính chất của iđêan là môđun; do đó chúng vẫn đúng cho môđun đối với các miền không giao hoán, mà bây giờ ta sẽ định nghĩa. Định nghĩa môđun dựa trên một *miền kép $(\Sigma,T)$* có các tính chất sau:

[]{#b2} *$\Sigma$ là một vành không giao hoán được định nghĩa trừu tượng*, tức là $\Sigma$ là một hệ các phần tử $a,b,c,\ldots$, trong đó đã định nghĩa hai phép toán, phép cộng của vành $(\#)$ và phép nhân của vành $(\times)$, thỏa các luật đã nêu ở § 1, trừ luật giao hoán 4. của phép nhân của vành.

[]{#b3} $T$ là một hệ các phần tử $\alpha,\beta,\gamma,\ldots$, trong đó, gắn với $\Sigma$, cũng đã định nghĩa hai phép toán: *phép cộng*, từ hai phần tử $\alpha,\beta$ bất kỳ sinh ra một cách duy nhất một phần tử thứ ba $\alpha+\beta$; và *phép nhân một phần tử $\alpha$ của $T$ với một phần tử $c$ của $\Sigma$*, sinh ra một cách duy nhất một phần tử $c\cdot\alpha$ của $T$[^35].

[]{#b4} Các phép toán này thỏa các luật sau:

[]{#b5} 1. Luật kết hợp của phép cộng: $(\alpha+\beta)+\gamma=\alpha+(\beta+\gamma)$.

[]{#b6} 2. Luật giao hoán của phép cộng: $\alpha+\beta=\beta+\alpha$.

[]{#b7} 3. Luật về phép trừ luôn thực hiện được và duy nhất: trong $T$ có một và chỉ một phần tử $\xi$ thỏa phương trình $\alpha+\xi=\beta$ (ta viết $\xi=\beta-\alpha$).

[]{#b8} 4. Luật kết hợp của phép nhân: $a\cdot(b\cdot\gamma)=(a\times b)\cdot\gamma$.

[]{#b9} 5. Luật phân phối: $(a\# b)\cdot\gamma=a\cdot\gamma+b\cdot\gamma;\qquad c\cdot(\alpha+\beta)=c\cdot\alpha+c\cdot\beta.$

[]{#b10} Như đã biết, từ các điều kiện này suy ra sự tồn tại của phần tử không, và luật phân phối cũng đúng khi kết hợp phép trừ với phép nhân:

$$
(a\mathbin{\dot{-}}b)\cdot\gamma=a\cdot\gamma-b\cdot\gamma;\qquad c\cdot(\alpha-\beta)=c\cdot\alpha-c\cdot\beta;
$$ {#f2}

[]{#b11 .cont} trong đó $(\dot{-})$ là phép trừ trong $\Sigma$. Nếu $\Sigma$ có phần tử đơn vị $\varepsilon$, thì ta đòi hỏi $\varepsilon\cdot\alpha=\alpha$ với mọi phần tử $\alpha$ của $T$.

[]{#b12} []{.pb n=55}Một *môđun $M$* trong $(\Sigma,T)$ được hiểu là một hệ các phần tử của $T$ thỏa hai điều kiện:

[]{#b13} 1. *Cùng với $\alpha$, $M$ cũng chứa $c\cdot\alpha$, trong đó $c$ là một phần tử bất kỳ của $\Sigma$.*

[]{#b14} 2. *Cùng với $\alpha$ và $\beta$, $M$ cũng chứa hiệu $\alpha-\beta$;* do đó cùng với $\alpha$ cũng chứa $n\alpha$ với mọi số nguyên $n$[^36].

[]{#b15} Theo định nghĩa này, *chính $T$ là một môđun trong $(\Sigma,T)$*. Đặc biệt, nếu miền $T$ và các phép toán đã định ở đó trùng với miền $\Sigma$ và các phép toán của nó, thì môđun $M$ trở thành một iđêan (phía phải) $\mathfrak{M}$ trong $\Sigma$. Nếu còn giả thiết $\Sigma$ giao hoán, thì ta được khái niệm iđêan thông thường; vậy khái niệm này là trường hợp riêng của khái niệm môđun[^37].

[]{#b16} Với môđun, mọi định nghĩa của § 1 vẫn giữ nguyên: $\alpha\equiv 0\,(M)$ hay $N\equiv 0\,(M)$ có nghĩa là $\alpha$, hay mỗi phần tử của $N$, là phần tử của $M$; nói cách khác, $\alpha$ hay $N$ chia hết cho $M$. $M$ là một ước thực sự của $N$, nếu $M$ chứa các phần tử khác các phần tử của $N$; từ $N\equiv 0\,(M)$, $M\equiv 0\,(N)$ suy ra $M=N$. Định nghĩa ước chung lớn nhất và bội chung nhỏ nhất cũng giữ nguyên từng chữ. Đặc biệt, nếu môđun $M$ chứa một số hữu hạn phần tử $\alpha_1\ldots\alpha_\varrho$ sao cho $M=(\alpha_1\ldots\alpha_\varrho)$, tức là $\alpha=c_1\alpha_1+\ldots+c_\varrho\alpha_\varrho+n_1\alpha_1+\ldots+n_\varrho\alpha_\varrho$ với mọi $\alpha\equiv 0\,(M)$, trong đó các $c_i$ là phần tử của $\Sigma$, các $n_i$ là số nguyên, thì $M$ gọi là *môđun hữu hạn*, và $\alpha_1\ldots\alpha_\varrho$ gọi là một *cơ sở môđun*.

[]{#b18} Trong phần sau, tương tự như ở § 1, ta chỉ xét *các miền $(\Sigma,T)$ thỏa điều kiện hữu hạn: mọi môđun trong $(\Sigma,T)$ đều là môđun hữu hạn, tức là có một cơ sở môđun.*

[]{#b19} Khi đó với miền $(\Sigma,T)$ này, Định lý I về dây chuyền hữu hạn cũng đúng cho môđun, như phép chứng minh ở đó cho thấy, và như vậy mọi giả thiết của §§ 2 và 3 đều được thỏa. Định nghĩa I và Bổ đề I về biểu diễn ngắn nhất và rút gọn chuyển sang được trực tiếp; cũng vậy đối với []{.pb n=56}Định lý II về khả năng biểu diễn mọi môđun thành bội chung nhỏ nhất của hữu hạn môđun bất khả quy, trong đó Bổ đề II cho thấy mọi biểu diễn ngắn nhất như thế đồng thời rút gọn. Hơn nữa, Định lý III vẫn đúng, định lý này diễn đạt tính khả quy của một môđun qua các tính chất của phần bù của nó; từ đó suy ra Bổ đề III và cuối cùng là Định lý IV, khẳng định *sự bằng nhau của số thành phần trong hai biểu diễn ngắn nhất khác nhau của một môđun thành bội chung nhỏ nhất của các môđun bất khả quy*. Định lý IV còn cho Bổ đề IV, là mệnh đề đảo của Bổ đề I về biểu diễn rút gọn.

[]{#b20} *Bổ sung.* Cùng lập luận ấy cho thấy mọi định lý và định nghĩa này vẫn đúng, nếu với các miền hai phía $T$, tức là các miền vừa phía phải vừa phía trái, ta luôn hiểu môđun là *môđun hai phía*, tức là môđun mà cùng với $\alpha$ cũng chứa $c\cdot\alpha$ và $\alpha\cdot c$; cùng với $\alpha$ và $\beta$ cũng chứa $\alpha-\beta$.

[]{#b21} Trong khi mọi định lý này chỉ dựa vào khái niệm *chia hết* và *bội chung nhỏ nhất*, thì các định lý duy nhất tiếp theo dựa một cách thiết yếu vào *khái niệm tích*, và vì thế không thể chuyển sang trực tiếp. Chẳng hạn, định nghĩa iđêan nguyên sơ và iđêan nguyên tố không chuyển sang môđun được, vì tích của hai phần tử của $T$ không được định nghĩa. Việc chuyển sang vành không giao hoán, tuy về hình thức là có thể, lại mất ý nghĩa, vì ở đây không chứng minh được sự tồn tại của iđêan nguyên tố liên kết[^38], và phép chứng minh rằng một iđêan bất khả quy là nguyên sơ cũng không còn dùng được. Mà hai sự kiện này là cơ sở của các định lý duy nhất tiếp theo. — Ngược lại, nếu vành không giao hoán có phần tử đơn vị, thì có thể định nghĩa các iđêan nguyên tố cùng nhau và các iđêan bất khả quy theo nghĩa nguyên tố cùng nhau, và các lập luận dùng để chứng minh Định lý II cho thấy mọi iđêan đều biểu diễn được thành bội chung nhỏ nhất của *hữu hạn* iđêan đôi một nguyên tố cùng nhau và bất khả quy theo nghĩa nguyên tố cùng nhau[^39].

[]{#b22} Cuối cùng, ta nêu thêm một tiêu chuẩn đủ để điều kiện hữu hạn được thỏa trong $(\Sigma,T)$: *Nếu $\Sigma$ có phần tử đơn vị []{.pb n=57}và thỏa điều kiện hữu hạn, và nếu chính $T$ là một môđun hữu hạn trong $(\Sigma,T)$, thì mọi môđun trong $(\Sigma,T)$ đều hữu hạn.*

[]{#b23} Thật vậy, từ sự tồn tại của phần tử đơn vị trong $\Sigma$ suy ra rằng với

$$
\mathfrak{M}=(f_1
\ldots f_\varrho);\qquad
f=\bar b_1f_1+\ldots+\bar b_\varrho f_\varrho+n_1f_1+\ldots+n_\varrho f_\varrho,
$$ {#f4}

[]{#b24 .cont} trong đó $\bar b_i$ là phần tử của $\Sigma$, $n_i$ là số nguyên, cũng có một biểu diễn: $f=b_1f_1+\ldots+b_\varrho f_\varrho,$ trong đó $b_i$ là phần tử của $\Sigma$. Vì $f_i=\varepsilon f_i$ nên $n_if_i=n_i\varepsilon f_i$, và vì $n_i\varepsilon=(\varepsilon+\ldots+\varepsilon)$ thuộc $\Sigma$, nên $b_i=\bar b_i+n_i\varepsilon$ là một phần tử của $\Sigma$. Giả thiết về $T$ nói rằng mọi phần tử $\alpha$ của $T$ có một biểu diễn:

$$
\alpha=\bar a_1\tau_1+\ldots+\bar a_k\tau_k+n_1\tau_1+\ldots+n_k\tau_k,
$$ {#f6}

[]{#b26 .cont} và do đó:

$$
\alpha=a_1\tau_1+\ldots+a_k\tau_k,
$$ {#f7}

[]{#b27 .cont} trong đó biểu diễn thứ hai thu được từ biểu diễn thứ nhất như trên, vì $\varepsilon\tau_i=\tau_i$.

[]{#b28} Bây giờ nếu $\alpha$ chạy khắp các phần tử của một môđun $M$ của $(\Sigma,T)$, thì các hệ số $a_k$ của $\tau_k$ chạy khắp một iđêan $\mathfrak{M}_k$ của $\Sigma$; vậy theo điều trên, với mọi $a_k\equiv 0\,(\mathfrak{M}_k)$ cũng có $a_k=b_1a_k^{(1)}+\ldots+b_\varrho a_k^{(\varrho)}.$ Nếu $\alpha^{(i)}$ là một phần tử của $M$ có hệ số của $\tau_k$ bằng $a_k^{(i)}$, thì $\alpha-b_1\alpha^{(1)}\ldots-b_\varrho\alpha^{(\varrho)}$ là một phần tử thuộc $M$ và chỉ phụ thuộc vào $\tau_1, \ldots,\tau_{k-1}$. Tập hợp các phần tử này, không còn chứa $\tau_k$, lập thành một môđun $M'$; với nó có thể lặp lại cách làm trên, và như vậy sau hữu hạn lần lặp lại *khẳng định được chứng minh*.

[^35]: Vậy ở đây ta có một phép nhân “phía phải”, một miền $T$ “phía phải” và do đó các môđun và iđêan “phía phải”. Nếu với $T$ ta xuất phát từ một phép nhân phía trái $\alpha\cdot c$, thì ta được một lý thuyết tương ứng về môđun và iđêan phía trái; cùng với $\alpha$, $M$ cũng chứa $\alpha\cdot c$. Luật kết hợp ở đây sẽ có dạng $(\gamma\cdot b)\cdot a=\gamma\cdot(b\times a)$.

[^36]: Các số nguyên lại phải được xem là ký hiệu viết tắt, không phải là phần tử của vành.

[^37]: Ví dụ đơn giản nhất về môđun là môđun gồm các dạng tuyến tính có hệ số nguyên; ở đây $\Sigma$ gồm mọi số nguyên hữu tỷ, $T$ gồm mọi dạng tuyến tính có hệ số nguyên. Ta được một môđun tổng quát hơn một chút, nếu trong $\Sigma$ và $T$ lấy các số nguyên đại số thay cho các số nguyên hữu tỷ, hoặc chẳng hạn lấy mọi số chẵn. Nếu thay cho mỗi dạng tuyến tính, ta xem bộ tất cả các hệ số của nó là *một* phần tử, thì các phép toán trong $\Sigma$ và $T$ quả thật khác nhau. Iđêan trong các vành đa thức không giao hoán là đối tượng của bài viết chung Noether-Schmeidler. Iđêan trong các miền không giao hoán đặc biệt khác được bàn đến trong các bài giảng về lý thuyết số của các quaternion của Hurwitz (Berlin, Springer 1919) và các bài của Du Pasquier được dẫn ở đó.

[^38]: Thật vậy, ở đây từ $p_1^{\lambda_1}\equiv 0\,(\mathfrak{Q})$; $p_2^{\lambda_2}\equiv 0\,(\mathfrak{Q})$ không suy ra được: $(p_1-p_2)^{\lambda_1+\lambda_2}\equiv 0\,(\mathfrak{Q})$, và cũng vậy, từ $(a\cdot b)^\lambda\equiv 0\,(\mathfrak{Q})$ không suy ra được: $a^\lambda\cdot b^\lambda\equiv 0\,(\mathfrak{Q})$. Vì thế bằng cách này không thể chứng tỏ $\mathfrak{P}$ là iđêan, và nó cũng không có tính chất của iđêan nguyên tố. — Với các iđêan hai phía, tuy có thể chứng tỏ $\mathfrak{P}$ là iđêan, nhưng không thể chứng tỏ nó là iđêan nguyên tố.

[^39]: Với các iđêan đặc biệt, “hoàn toàn khả quy”, ở đây cũng có thể lập các định lý duy nhất; xem bài viết chung Noether-Schmeidler.
