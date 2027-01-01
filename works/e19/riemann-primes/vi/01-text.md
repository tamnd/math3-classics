---
work: riemann-primes
section: 1
title: Về số các số nguyên tố dưới một độ lớn cho trước
lang: vi
translator: Claude Opus 5.6
source_hash: 2c65857669d4e9cd
---

[]{.pb n=671}

[]{#b1} Sau đó, ông *Kummer* trình bày thông báo sau đây của ông *Riemann*, viện sĩ thông tấn của Viện Hàn lâm, “*về số các số nguyên tố dưới một độ lớn cho trước*”, do ông Riemann gửi đến kèm một bức thư đề ngày 19 tháng 10 năm nay cho thư ký là ông *Encke*:

[]{#b2} Viện Hàn lâm đã dành cho tôi vinh dự được nhận vào hàng viện sĩ thông tấn. Tôi tin rằng cách tốt nhất để bày tỏ lòng biết ơn là sớm sử dụng quyền mà vinh dự ấy mang lại, bằng cách thông báo một nghiên cứu về tần suất của các số nguyên tố; đề tài này đã được *Gauss* và *Dirichlet* quan tâm trong một thời gian dài, nên có lẽ không phải là hoàn toàn không xứng đáng với một thông báo như vậy.

[]{#b3} Trong nghiên cứu này, tôi xuất phát từ nhận xét của *Euler* rằng tích

$$
\prod \frac{1}{1-\frac{1}{p^s}} = \sum \frac{1}{n^s},
$$ {#f1}

[]{#b4 .cont} []{.pb n=672} nếu thay $p$ bằng mọi số nguyên tố và thay $n$ bằng mọi số nguyên. Hàm của biến phức $s$ mà hai biểu thức này biểu diễn, chừng nào chúng còn hội tụ, tôi ký hiệu là $\zeta(s)$. Cả hai chỉ hội tụ khi phần thực của $s$ lớn hơn 1; tuy vậy, dễ dàng tìm được một biểu thức của hàm này mà luôn luôn đúng. Áp dụng đẳng thức

$$
\int_0^\infty e^{-nx} x^{s-1}\,dx = \frac{\Pi(s-1)}{n^s}
$$ {#f2}

[]{#b5 .cont} trước hết ta được

$$
\Pi(s-1)\,\zeta(s) = \int_0^\infty \frac{x^{s-1}\,dx}{e^x-1}.
$$ {#f3}

[]{#b6} Bây giờ nếu ta xét tích phân

$$
\int \frac{(-x)^{s-1}\,dx}{e^x-1},
$$ {#f4}

[]{#b7 .cont} lấy từ $+\infty$ đến $+\infty$ theo chiều dương quanh một miền mà bên trong chứa giá trị 0 nhưng không chứa giá trị gián đoạn nào khác của hàm dưới dấu tích phân, thì dễ thấy nó bằng

$$
(e^{-\pi s i}-e^{\pi s i}) \int_0^\infty \frac{x^{s-1}\,dx}{e^x-1},
$$ {#f5}

[]{#b8 .cont} với điều kiện là trong hàm đa trị $(-x)^{s-1} = e^{(s-1)\log(-x)}$, lôgarit của $-x$ được xác định sao cho nó là số thực khi $x$ âm. Do đó ta có

$$
2\sin \pi s\,\Pi(s-1)\,\zeta(s) = i\int_\infty^\infty \frac{(-x)^{s-1}\,dx}{e^x-1},
$$ {#f6}

[]{#b9 .cont} trong đó tích phân được hiểu theo nghĩa vừa nêu.

[]{#b10} Đẳng thức này cho giá trị của hàm $\zeta(s)$ với mọi số phức $s$, và cho thấy rằng hàm này đơn trị và hữu hạn với mọi giá trị hữu hạn của $s$, trừ 1, đồng thời nó triệt tiêu khi $s$ bằng một số chẵn âm.

[]{#b11} Nếu phần thực của $s$ là âm thì, thay vì lấy theo chiều dương quanh miền nêu trên, ta cũng có thể lấy tích phân theo chiều âm quanh miền chứa tất cả các đại lượng phức []{.pb n=673} còn lại, vì khi đó tích phân qua các giá trị có môđun lớn vô hạn là nhỏ vô hạn. Nhưng ở bên trong miền này, hàm dưới dấu tích phân chỉ gián đoạn khi $x$ bằng một bội nguyên của $\pm 2\pi i$, và vì vậy tích phân bằng tổng các tích phân lấy theo chiều âm quanh các giá trị ấy. Mà tích phân quanh giá trị $n2\pi i$ thì $=(-n2\pi i)^{s-1}(-2\pi i)$; do đó ta được

$$
2\sin \pi s\,\Pi(s-1)\,\zeta(s) = (2\pi)^s \sum n^{s-1}\bigl((-i)^{s-1}+i^{s-1}\bigr),
$$ {#f7}

[]{#b12 .cont} tức là một hệ thức giữa $\zeta(s)$ và $\zeta(1-s)$, mà nhờ các tính chất đã biết của hàm $\Pi$ cũng có thể phát biểu như sau:

$$
\Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}}\,\zeta(s)
$$ {#f8}

[]{#b13 .cont} không thay đổi khi đổi $s$ thành $1-s$.

[]{#b14} Tính chất này của hàm số đã khiến tôi đưa tích phân $\Pi\bigl(\frac{s}{2}-1\bigr)$, thay cho $\Pi(s-1)$, vào số hạng tổng quát của chuỗi $\sum\frac{1}{n^s}$, nhờ đó ta được một biểu thức rất thuận tiện của hàm $\zeta(s)$. Thật vậy, ta có

$$
\frac{1}{n^s}\,\Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}} = \int_0^\infty e^{-nn\pi x}\,x^{\frac{s}{2}-1}\,dx,
$$ {#f9}

[]{#b15 .cont} vậy nếu đặt

$$
\sum_1^\infty e^{-nn\pi x} = \psi(x)
$$ {#f10}

[]{#b16 .cont} thì

$$
\Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}}\,\zeta(s) = \int_0^\infty \psi(x)\,x^{\frac{s}{2}-1}\,dx,
$$ {#f11}

[]{#b17 .cont} hay, vì $2\psi(x)+1 = x^{-\frac{1}{2}}\bigl(2\psi\bigl(\frac{1}{x}\bigr)+1\bigr)$, (Jacobi, Fund. tr. 184)

$$
\begin{aligned} \Pi\Bigl(\frac{s}{2}-1\Bigr)\,\pi^{-\frac{s}{2}}\,\zeta(s) &= \int_1^\infty (x)\psi\,x^{\frac{s}{2}-1}\,dx + \int_0^1 \psi\Bigl(\frac{1}{x}\Bigr)\,x^{\frac{s}{2}-\frac{3}{2}}\,dx \\
&\quad + \frac{1}{2}\int_0^1 \Bigl(x^{\frac{s}{2}-\frac{3}{2}}-x^{\frac{s}{2}-1}\Bigr)\,dx \\
&= \frac{1}{s(s-1)} + \int_1^\infty \psi(x)\,\Bigl(x^{\frac{s}{2}-1}+x^{-\frac{1}{2}-\frac{s}{2}}\Bigr)\,dx. \end{aligned}
$$ {#f12}

[]{#b18} []{.pb n=674} Bây giờ tôi đặt $s=\frac{1}{2}+ti$ và

$$
\Pi\Bigl(\frac{s}{2}\Bigr)\,(s-1)\,\pi^{-\frac{s}{2}}\,\zeta(s) = \xi(t),
$$ {#f13}

[]{#b19 .cont} khi đó

$$
\xi(t) = \frac{1}{2} - \Bigl(tt+\frac{1}{4}\Bigr) \int_1^\infty \psi(x)\,x^{-\frac{3}{4}} \cos\Bigl(\frac{1}{2}t\log x\Bigr)\,dx
$$ {#f14}

[]{#b20 .cont} hay cũng là

$$
\xi(t) = 4\int_1^\infty \frac{d\bigl(x^{\frac{3}{2}}\,\psi'(x)\bigr)}{dx}\,x^{-\frac{1}{4}} \cos\Bigl(\frac{1}{2}t\log x\Bigr)\,dx.
$$ {#f15}

[]{#b21} Hàm này hữu hạn với mọi giá trị hữu hạn của $t$, và có thể khai triển theo các lũy thừa của $tt$ thành một chuỗi hội tụ rất nhanh. Vì với một giá trị của $s$ có phần thực lớn hơn 1, $\log\zeta(s) = -\sum\log(1-p^{-s})$ vẫn hữu hạn, và lôgarit của các thừa số còn lại của $\xi(t)$ cũng vậy, nên hàm $\xi(t)$ chỉ có thể triệt tiêu khi phần ảo của $t$ nằm giữa $\frac{1}{2}i$ và $-\frac{1}{2}i$. Số nghiệm của $\xi(t)=0$ có phần thực nằm giữa 0 và $T$ vào khoảng

$$
= \frac{T}{2\pi}\log\frac{T}{2\pi} - \frac{T}{2\pi};
$$ {#f16}

[]{#b22 .cont} vì tích phân $\int d\log\xi(t)$, lấy theo chiều dương quanh tập hợp các giá trị của $t$ có phần ảo nằm giữa $\frac{1}{2}i$ và $-\frac{1}{2}i$ và phần thực nằm giữa 0 và $T$, thì bằng (với sai số tương đối cỡ $\frac{1}{T}$) $\bigl(T\log\frac{T}{2\pi}-T\bigr)i$; mà tích phân này bằng số nghiệm của $\xi(t)=0$ nằm trong miền ấy nhân với $2\pi i$. Quả thực, trong giới hạn này ta tìm thấy khoảng chừng ấy nghiệm thực, và rất có khả năng là mọi nghiệm đều thực. Dĩ nhiên, rất mong có một chứng minh chặt chẽ cho điều này; nhưng sau vài lần thử vội vàng mà không thành, tôi đã tạm gác việc tìm chứng minh ấy lại, vì nó có vẻ không cần cho mục đích trước mắt của nghiên cứu này.

[]{#b23} []{.pb n=675} Nếu ký hiệu mỗi nghiệm của phương trình $\xi(\alpha)=0$ là $\alpha$, thì có thể biểu diễn $\log\xi(t)$ bằng

$$
\sum \log\Bigl(1-\frac{tt}{\alpha\alpha}\Bigr) + \log\xi(0)
$$ {#f17}

[]{#b24 .cont} thật vậy, vì mật độ của các nghiệm có độ lớn $t$ chỉ tăng theo $t$ như $\log\frac{t}{2\pi}$, nên biểu thức này hội tụ, và khi $t$ vô hạn thì nó chỉ vô hạn như $t\log t$; vậy nó khác $\log\xi(t)$ một hàm của $tt$, hàm này liên tục và hữu hạn khi $t$ hữu hạn, và khi chia cho $tt$ thì trở nên nhỏ vô hạn khi $t$ vô hạn. Do đó hiệu này là một hằng số, mà giá trị có thể xác định bằng cách đặt $t=0$.

[]{#b25} Nhờ các công cụ này, bây giờ ta có thể xác định số các số nguyên tố nhỏ hơn $x$.

[]{#b26} Cho $F(x)$ bằng số ấy nếu $x$ không đúng bằng một số nguyên tố, và lớn hơn số ấy $\frac{1}{2}$ nếu $x$ là một số nguyên tố, do đó với một giá trị $x$ mà tại đó $F(x)$ có bước nhảy,

$$
F(x) = \frac{F(x+0)+F(x-0)}{2}.
$$ {#f18}

[]{#b27} Bây giờ, nếu ta thay thế trong

$$
\log\zeta(s) = -\sum\log(1-p^{-s}) = \sum p^{-s} + \frac{1}{2}\sum p^{-2s} + \frac{1}{3}\sum p^{-3s} + \dots
$$ {#f19}

$$
p^{-s}\ \text{bằng}\ s\int_p^\infty x^{-s-1}\,dx,\quad p^{-2s}\ \text{bằng}\ s\int_{p^2}^\infty x^{-s-1}\,dx,\ \dots,
$$ {#f20}

[]{#b28 .cont} thì ta được

$$
\frac{\log\zeta(s)}{s} = \int_1^\infty f(x)\,x^{-s-1}\,dx,
$$ {#f21}

[]{#b29 .cont} nếu ta ký hiệu

$$
F(x) + \frac{1}{2}F\bigl(x^{\frac{1}{2}}\bigr) + \frac{1}{3}F\bigl(x^{\frac{1}{3}}\bigr) + \dots
$$ {#f22}

[]{#b30 .cont} là $f(x)$.

[]{#b31} Đẳng thức này đúng với mọi giá trị phức $a+bi$ của $s$ nếu $a>1$. Nhưng nếu trong phạm vi ấy đẳng thức

$$
g(s) = \int_0^\infty h(x)\,x^{-s}\,d\log x
$$ {#f23}

[]{#b32 .cont} []{.pb n=676} đúng, thì nhờ định lý Fourier ta có thể biểu diễn hàm $h$ qua hàm $g$. Nếu $h(x)$ thực và

$$
g(a+bi) = g_1(b) + ig_2(b),
$$ {#f24}

[]{#b33 .cont} thì đẳng thức ấy tách thành hai đẳng thức sau

$$
\begin{aligned} g_1(b) &= \int_0^\infty h(x)\,x^{-a} \cos(b\log x)\,d\log x, \\
ig_2(b) &= -i\int_0^\infty h(x)\,x^{-a} \sin(b\log x)\,d\log x. \end{aligned}
$$ {#f25}

[]{#b34} Nếu nhân cả hai đẳng thức với $\bigl(\cos(b\log y)+i\sin(b\log y)\bigr)\,db$ rồi lấy tích phân từ $-\infty$ đến $\infty$, thì theo định lý Fourier, vế phải của cả hai đều là $\pi h(y)y^{-a}$, vậy nếu cộng hai đẳng thức lại rồi nhân với $iy^a$ thì ta được

$$
2\pi i h(y) = \int_{a-\infty i}^{a+\infty i} g(s)\,y^s\,ds,
$$ {#f26}

[]{#b35 .cont} trong đó phải lấy tích phân sao cho phần thực của $s$ không đổi.

[]{#b36} Với một giá trị của $y$ mà tại đó hàm $h(y)$ có bước nhảy, tích phân này biểu diễn trung bình cộng của các giá trị của hàm $h$ ở hai phía của bước nhảy. Với cách xác định hàm $f(x)$ đã giả thiết ở đây, hàm này cũng có tính chất ấy, và vì vậy hoàn toàn tổng quát ta có

$$
f(y) = \frac{1}{2\pi i}\int_{a-\infty i}^{a+\infty i} \frac{\log\zeta(s)}{s}\,y^s\,ds.
$$ {#f27}

[]{#b37} Bây giờ, ta có thể thay $\log\zeta$ bằng biểu thức đã tìm được ở trên

$$
\frac{s}{2}\log\pi - \log(s-1) - \log\Pi\,\frac{s}{2} + \log\Bigl(1+\frac{(s-\frac{1}{2})^2}{\alpha\alpha}\Bigr) + \log\xi(0)
$$ {#f28}

[]{#b38 .cont} nhưng khi đó, tích phân của từng số hạng của biểu thức này, khi kéo ra vô hạn, sẽ không hội tụ, vì vậy nên biến đổi trước đẳng thức thành

[]{.pb n=677}

$$
f(x) = -\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{d\frac{\log\zeta(s)}{s}}{ds}\,x^s\,ds
$$ {#f29}

[]{#b39 .cont} bằng tích phân từng phần.

[]{#b40} Vì

$$
-\log\Pi\,\frac{s}{2} = \lim\Bigl(\sum_{n=1}^{n=m}\log\Bigl(1+\frac{s}{2n}\Bigr) - \frac{s}{2}\log m\Bigr),\ \text{với}\ m=\infty,
$$ {#f30}

[]{#b41 .cont} do đó

$$
-\frac{d\frac{1}{s}\log\Pi\,\frac{s}{2}}{ds} = \sum_1^\infty \frac{d\frac{1}{s}\log\bigl(1+\frac{s}{2n}\bigr)}{ds},
$$ {#f31}

[]{#b42 .cont} nên khi đó mọi số hạng của biểu thức của $f(x)$, trừ

$$
\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{1}{ss}\log\xi(0)\,x^s\,ds = \log\xi(0)
$$ {#f32}

[]{#b43 .cont} đều có dạng

$$
\pm\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{d\bigl(\frac{1}{s}\log\bigl(1-\frac{s}{\beta}\bigr)\bigr)}{ds}\,x^s\,ds.
$$ {#f33}

[]{#b44} Nhưng

$$
\frac{d\bigl(\frac{1}{s}\log\bigl(1-\frac{s}{\beta}\bigr)\bigr)}{d\beta} = \frac{1}{(\beta-s)\beta}
$$ {#f34}

[]{#b45 .cont} và, nếu phần thực của $s$ lớn hơn phần thực của $\beta$,

$$
\begin{aligned} \frac{1}{2\pi i}\int_{a-\infty i}^{a+\infty i} \frac{x^s\,ds}{(\beta-s)\beta} = \frac{x^\beta}{\beta} &= \int_\infty^x x^{\beta-1}\,dx, \\
\text{hoặc}\ &= \int_0^x x^{\beta-1}\,dx, \end{aligned}
$$ {#f35}

[]{#b46 .cont} tùy theo phần thực của $\beta$ là âm hay dương. Do đó ta có

$$
\frac{1}{2\pi i}\,\frac{1}{\log x}\int_{a-\infty i}^{a+\infty i} \frac{d\bigl(\frac{1}{s}\log\bigl(1-\frac{s}{\beta}\bigr)\bigr)}{ds}\,x^s\,ds
$$ {#f36}

[]{.pb n=678}

$$
\begin{aligned} &= -\frac{1}{2\pi i}\int_{a-\infty i}^{a+\infty i} \frac{1}{s}\log\Bigl(1-\frac{s}{\beta}\Bigr)\,x^s\,ds \\
&= \int_\infty^x \frac{x^{\beta-1}}{\log x}\,dx + \text{const. trong trường hợp thứ nhất} \\
&\text{và}\ = \int_0^x \frac{x^{\beta-1}}{\log x}\,dx + \text{const. trong trường hợp thứ hai.} \end{aligned}
$$ {#f36a}

[]{#b47} Trong trường hợp thứ nhất, hằng số tích phân được xác định bằng cách cho phần thực của $\beta$ tiến ra âm vô hạn; trong trường hợp thứ hai, tích phân từ 0 đến $x$ nhận các giá trị khác nhau $2\pi i$, tùy theo ta lấy tích phân qua các giá trị phức có argument dương hay âm, và nếu lấy theo đường thứ nhất thì nó trở nên nhỏ vô hạn khi hệ số của $i$ trong giá trị của $\beta$ tiến ra dương vô hạn, còn theo đường thứ hai thì khi hệ số này tiến ra âm vô hạn. Từ đó suy ra phải xác định $\log\bigl(1-\frac{s}{\beta}\bigr)$ ở vế trái như thế nào để hằng số tích phân mất đi.

[]{#b48} Thay các giá trị này vào biểu thức của $f(x)$, ta được

$$
\begin{aligned} f(x) = Li(x) &- \sum\nolimits^{\alpha}\Bigl(Li\bigl(x^{\frac{1}{2}+\alpha i}\bigr)+Li\bigl(x^{\frac{1}{2}-\alpha i}\bigr)\Bigr) \\
&+ \int_x^\infty \frac{1}{x^2-1}\,\frac{dx}{x\log x} + \log\xi(0), \end{aligned}
$$ {#f37}

[]{#b49 .cont} nếu trong $\sum\nolimits^{\alpha}$ ta thay $\alpha$ bằng tất cả các nghiệm dương (hoặc có phần thực dương) của phương trình $\xi(\alpha)=0$, xếp theo độ lớn. Nhờ một khảo sát kỹ hơn về hàm $\xi$, có thể dễ dàng chứng tỏ rằng với cách sắp xếp này, giá trị của chuỗi

$$
\sum\Bigl(Li\bigl(x^{\frac{1}{2}+\alpha i}\bigr)+Li\bigl(x^{\frac{1}{2}-\alpha i}\bigr)\Bigr)\log x
$$ {#f38}

[]{#b50 .cont} trùng với giới hạn mà

$$
\frac{1}{2\pi i}\int_{a-bi}^{a+bi} \frac{d\frac{1}{s}\sum\log\Bigl(1+\frac{(s-\frac{1}{2})^2}{\alpha\alpha}\Bigr)}{ds}\,x^s\,ds
$$ {#f39}

[]{#b51 .cont} []{.pb n=679} hội tụ đến khi đại lượng $b$ tăng mãi không ngừng; nhưng nếu đổi cách sắp xếp thì chuỗi có thể nhận bất kỳ giá trị thực nào.

[]{#b52} Từ $f(x)$ ta tìm được $F(x)$ nhờ đẳng thức có được khi đảo ngược hệ thức

$$
f(x) = \sum\frac{1}{n}\,F\bigl(x^{\frac{1}{n}}\bigr)
$$ {#f40}

[]{#b53 .cont} tức là đẳng thức

$$
F(x) = \sum(-1)^\mu\,\frac{1}{m}\,f\bigl(x^{\frac{1}{m}}\bigr),
$$ {#f41}

[]{#b54 .cont} trong đó phải lần lượt thay $m$ bằng các số không chia hết cho số chính phương nào ngoài 1, và $\mu$ ký hiệu số thừa số nguyên tố của $m$.

[]{#b55} Nếu giới hạn $\sum\nolimits^{\alpha}$ ở một số hữu hạn số hạng, thì đạo hàm của biểu thức của $f(x)$, hay, nếu bỏ qua một phần giảm rất nhanh khi $x$ tăng,

$$
\frac{1}{\log x} - 2\sum\nolimits^{\alpha}\frac{\cos(\alpha\log x)\,x^{-\frac{1}{2}}}{\log x}
$$ {#f42}

[]{#b56 .cont} cho một biểu thức gần đúng của mật độ các số nguyên tố $+$ một nửa mật độ của bình phương các số nguyên tố $+\frac{1}{3}$ mật độ của lập phương các số nguyên tố v.v. có độ lớn $x$.

[]{#b57} Vậy công thức gần đúng đã biết $F(x)=Li(x)$ chỉ đúng với sai số cỡ $x^{\frac{1}{2}}$, và cho một giá trị hơi quá lớn; vì các số hạng không tuần hoàn trong biểu thức của $F(x)$, nếu bỏ qua các đại lượng không tăng đến vô hạn cùng với $x$, là:

$$
Li(x) - \frac{1}{2}Li\bigl(x^{\frac{1}{2}}\bigr) - \frac{1}{3}Li\bigl(x^{\frac{1}{3}}\bigr) - \frac{1}{5}Li\bigl(x^{\frac{1}{5}}\bigr) + \frac{1}{6}Li\bigl(x^{\frac{1}{6}}\bigr) - \frac{1}{7}Li\bigl(x^{\frac{1}{7}}\bigr) + \dots
$$ {#f43}

[]{#b58} Quả thực, trong phép so sánh $Li(x)$ với số các số nguyên tố nhỏ hơn $x$ do *Gauss* và *Goldschmidt* thực hiện và tiếp tục đến $x=$ ba triệu, ngay từ một trăm nghìn đầu tiên trở đi, số này luôn luôn []{.pb n=680} nhỏ hơn $Li(x)$, và hiệu số tăng dần theo $x$ với nhiều dao động. Nhưng sự dày lên và thưa đi ở từng chỗ của các số nguyên tố, vốn phụ thuộc vào các số hạng tuần hoàn, cũng đã được chú ý trong các lần đếm, dù chưa ai nhận ra một quy luật nào ở đó. Nếu có một lần đếm mới, sẽ thú vị nếu theo dõi ảnh hưởng của từng số hạng tuần hoàn trong biểu thức của mật độ các số nguyên tố. Hàm $f(x)$ sẽ diễn biến đều đặn hơn $F(x)$; ngay trong một trăm đầu tiên đã có thể thấy rất rõ rằng hàm này trung bình phù hợp với $Li(x)+\log\xi(0)$.
