---
work: noether-idealtheorie
section: 2
title: "§ 1. Vành, iđêan, điều kiện hữu hạn"
lang: vi
translator: Claude Opus 5.6
source_hash: 7c41660dc036f808
---

[]{#b1} *1.* Giả sử miền $\Sigma$ lấy làm nền là một *vành* (giao hoán) theo định nghĩa trừu tượng[^7]; nghĩa là $\Sigma$ gồm một hệ các phần tử $a,b,c,\ldots,f,g,h,\ldots$, trong đó một quan hệ thỏa các điều kiện thông thường được định nghĩa là *sự bằng nhau*; và trong đó, nhờ hai phép toán (cách kết hợp) là *phép cộng* và *phép nhân*, từ hai phần tử bất kỳ $a$ và $b$ của vành ta luôn được một cách duy nhất một phần tử thứ ba là tổng $a+b$ và một phần tử thứ ba là tích $a\cdot b$. Vành và các phép toán, ngoài ra hoàn toàn tùy ý, phải thỏa các luật sau:

[]{#b2} 1. *Luật kết hợp của phép cộng: $(a+b)+c=a+(b+c)$.*

[]{#b3} 2. *Luật giao hoán của phép cộng: $a+b=b+a$.*

[]{#b4} 3. *Luật kết hợp của phép nhân: $(a\cdot b)\cdot c=a\cdot(b\cdot c)$.*

[]{#b5} 4. *Luật giao hoán của phép nhân: $a\cdot b=b\cdot a$.*

[]{#b6} 5. *Luật phân phối: $a\cdot(b+c)=a\cdot b+a\cdot c$.*

[]{#b7} 6. *Luật trừ không hạn chế và duy nhất.* Trong $\Sigma$ có đúng một phần tử $x$ thỏa phương trình $a+x=b$. (Ta viết $x=b-a$.)

[]{#b8} Từ các tính chất này suy ra sự tồn tại của phần tử không; nhưng một vành không nhất thiết có phần tử đơn vị; và tích của hai phần tử có thể bằng không mà không nhân tử nào bằng không. Những vành trong đó hễ một tích bằng không thì luôn có một nhân tử bằng không, và ngoài ra có phần tử đơn vị, được gọi là *miền nguyên thực sự*. Với tổng hữu hạn $a+a\ldots+a$, ta dùng cách viết tắt thông thường $na$; ở đây các số nguyên $n$ chỉ được coi là ký hiệu viết tắt, không phải là phần tử của vành, và được định nghĩa bằng truy hồi qua $a=1\cdot a$, $na+a=(n+1)a$.

[]{#b9} []{.pb n=30}*2.* Một *iđêan* $\mathfrak{M}$[^8] trong $\Sigma$ là một hệ các phần tử của $\Sigma$ thỏa hai điều kiện:

[]{#b10} 1. *Cùng với $f$, $\mathfrak{M}$ cũng chứa $a\cdot f$, trong đó $a$ là một phần tử bất kỳ của $\Sigma$.*

[]{#b11} 2. *Cùng với $f$ và $g$, $\mathfrak{M}$ cũng chứa hiệu $f-g$*; do đó cùng với $f$, nó cũng chứa $nf$ với mọi số nguyên $n$.

[]{#b12} Nếu $f$ là phần tử của $\mathfrak{M}$ thì, như thường lệ, ta viết $f\equiv0(\mathfrak{M})$; và nói *$f$ chia hết cho $\mathfrak{M}$*. Nếu mọi phần tử của $\mathfrak{N}$ đồng thời là phần tử của $\mathfrak{M}$, tức là chia hết cho $\mathfrak{M}$, thì ta nói: *$\mathfrak{N}$ chia hết cho $\mathfrak{M}$*; ký hiệu: $\mathfrak{N}\equiv0(\mathfrak{M})$. $\mathfrak{M}$ được gọi là *ước thực sự* của $\mathfrak{N}$ nếu nó chứa những phần tử khác với các phần tử của $\mathfrak{N}$, tức là ngược lại nó không chia hết cho $\mathfrak{N}$. Từ $\mathfrak{N}\equiv0(\mathfrak{M})$; $\mathfrak{M}\equiv0(\mathfrak{N})$ suy ra $\mathfrak{N}=\mathfrak{M}$.

[]{#b13} Các khái niệm quen biết khác cũng giữ nguyên từng chữ. *Ước chung lớn nhất* của hai iđêan $\mathfrak{A}$ và $\mathfrak{B}$ — $\mathfrak{D}=(\mathfrak{A},\mathfrak{B})$ — là tập hợp tất cả các phần tử biểu diễn được dưới dạng $a+b$, trong đó $a$ chạy qua mọi phần tử của $\mathfrak{A}$ và $b$ chạy qua mọi phần tử của $\mathfrak{B}$; $\mathfrak{D}$ lại là một iđêan. Cũng vậy, ước chung lớn nhất của vô hạn iđêan — $\mathfrak{D}=(\mathfrak{A}_1,\mathfrak{A}_2,\ldots,\mathfrak{A}_\nu,\ldots)$ — được định nghĩa là tập hợp tất cả các phần tử $d$ biểu diễn được thành tổng của các phần tử lấy từ hữu hạn iđêan trong số đó: $d=a_{i_1}+a_{i_2}+\ldots+a_{i_n}$; ở đây $\mathfrak{D}$ cũng lại là một iđêan.

[]{#b14} Đặc biệt, nếu iđêan $\mathfrak{M}$ chứa một số hữu hạn phần tử $f_1,f_2,\ldots,f_\varrho$ sao cho

$$
\mathfrak{M}=(f_1\ldots f_\varrho);\qquad \text{tức là}\qquad
f=a_1f_1+\ldots+a_\varrho f_\varrho+n_1f_1+\ldots+n_\varrho f_\varrho
$$ {#f1}

[]{#b15 .cont} với mọi $f\equiv0(\mathfrak{M})$, trong đó các $a_i$ là phần tử của *vành*, các $n_i$ là số nguyên, thì $\mathfrak{M}$ được gọi là một *iđêan hữu hạn*, còn $f_1,\ldots,f_\varrho$ là một *cơ sở iđêan*.

[]{#b16} Từ đây về sau ta chỉ lấy làm nền *những vành $\Sigma$ thỏa điều kiện hữu hạn: Mọi iđêan trong $\Sigma$ đều hữu hạn, tức là có một cơ sở iđêan.*

[]{#b17} *3.* Từ điều kiện hữu hạn suy ra trực tiếp định lý sau, nền tảng của mọi lập luận tiếp theo:

[]{#b18} *Định lý I* (*định lý về dây chuyền hữu hạn*)[^9]: *Nếu $\mathfrak{M},\mathfrak{M}_1,\mathfrak{M}_2,\ldots,\mathfrak{M}_\nu,\ldots$ []{.pb n=31}là một hệ vô hạn đếm được các iđêan trong $\Sigma$, mỗi iđêan chia hết cho iđêan đứng sau, thì từ một chỉ số hữu hạn $n$ trở đi mọi iđêan đều bằng nhau, $\mathfrak{M}_n=\mathfrak{M}_{n+1}=\ldots$.* Nói cách khác: *Nếu $\mathfrak{M},\mathfrak{M}_1,\mathfrak{M}_2,\ldots,\mathfrak{M}_\nu,\ldots$ lập thành một dây chuyền iđêan được sắp thứ tự đơn sao cho mỗi iđêan là ước thực sự của iđêan đứng ngay trước, thì dây chuyền dừng sau hữu hạn bước.*

[]{#b19} Thật vậy, gọi $\mathfrak{D}=(\mathfrak{M}_1,\mathfrak{M}_2,\ldots,\mathfrak{M}_\nu,\ldots)$ là ước chung lớn nhất của hệ và $f_1\ldots f_k$ là một cơ sở của $\mathfrak{D}$, luôn tồn tại theo điều kiện hữu hạn. Khi đó từ giả thiết về tính chia hết suy ra rằng mọi phần tử của $\mathfrak{D}$ đồng thời là phần tử của một iđêan trong dây chuyền; vì từ

$$
f=g+h,\qquad g\equiv0(\mathfrak{M}_r),\qquad h\equiv0(\mathfrak{M}_s),\qquad (r\leqq s)
$$ {#f2}

[]{#b20 .cont} suy ra $g\equiv0(\mathfrak{M}_s)$ và do đó $f\equiv0(\mathfrak{M}_s)$. Điều tương tự đúng khi $f$ là tổng của nhiều hạng tử. Vậy cũng có một chỉ số hữu hạn $n$ sao cho

$$
f_1\equiv0(\mathfrak{M}_n);\quad\ldots;\quad f_k\equiv0(\mathfrak{M}_n);\quad
\mathfrak{D}=(f_1\ldots f_k)\equiv0(\mathfrak{M}_n).
$$ {#f3}

[]{#b21 .cont} Vì ngược lại $\mathfrak{M}_n\equiv0(\mathfrak{D})$ nên $\mathfrak{M}_n=\mathfrak{D}$; và vì hơn nữa

$$
\mathfrak{M}_{n+i}\equiv0(\mathfrak{D});\qquad
\mathfrak{D}=\mathfrak{M}_n\equiv0(\mathfrak{M}_{n+i}),
$$ {#f4}

[]{#b22 .cont} nên cũng có $\mathfrak{M}_{n+i}=\mathfrak{D}=\mathfrak{M}_n$ với mọi $i$; định lý được chứng minh.

[]{#b23} Cần lưu ý rằng ngược lại, từ định lý này lại suy ra sự tồn tại của cơ sở iđêan, vì vậy *điều kiện hữu hạn cũng có thể phát biểu dưới dạng không dùng cơ sở này*.

[^7]: Định nghĩa lấy từ luận án Habilitation của Fraenkel, bỏ đi các điều kiện hạn chế 6, I và II của ông; bù lại, phải đưa thêm luật giao hoán của phép cộng vào. Vậy đây là các luật định nghĩa trường, bỏ đi tính khả nghịch của phép nhân.

[^8]: Các iđêan được ký hiệu bằng chữ hoa Đức. $\mathfrak{M}$ nhằm gợi lại ví dụ về iđêan gồm các đa thức, thường được gọi là “môđun” hay môđun các dạng. Nhân tiện, các §§ 1–3 chỉ dùng tính chất môđun chứ không dùng tính chất iđêan; về điều này xem § 9.

[^9]: Dedekind là người đầu tiên phát biểu, cho các môđun số: Zahlentheorie, Suppl. XI, § 172, Định lý VIII (ấn bản thứ 4); chứng minh của chúng tôi và tên gọi “dây chuyền” lấy từ đó. Cho các iđêan gồm các đa thức: Lasker, bài đã dẫn, tr. 56 (bổ đề). Nhưng trong cả hai trường hợp định lý chỉ được áp dụng lẻ tẻ. Các áp dụng của chúng tôi đều dựa vào *tiên đề chọn*.
