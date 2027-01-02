---
work: noether-idealtheorie
section: 1
title: "Mở đầu"
lang: vi
translator: Claude Opus 5.6
source_hash: b0ff824fbab05af3
---

[]{#b1 .center} []{.pb n=24}Emmy Noether, Göttingen.

## Mục lục. {#h1}

[]{#v1}
Mở đầu.
§ 1. Vành, iđêan, điều kiện hữu hạn.
§ 2. Biểu diễn một iđêan thành bội chung nhỏ nhất của hữu hạn iđêan bất khả quy.
§ 3. Sự bằng nhau của số thành phần trong hai phân tích khác nhau thành iđêan bất khả quy.
§ 4. Iđêan nguyên sơ. Tính duy nhất của các iđêan nguyên tố liên kết trong hai phân tích khác nhau thành iđêan bất khả quy.
§ 5. Biểu diễn một iđêan thành bội chung nhỏ nhất của các iđêan nguyên sơ lớn nhất. Tính duy nhất của các iđêan nguyên tố liên kết.
§ 6. Biểu diễn duy nhất của một iđêan thành bội chung nhỏ nhất của các iđêan bất khả quy theo nghĩa nguyên tố tương đối.
§ 7. Tính duy nhất của các iđêan cô lập.
§ 8. Biểu diễn duy nhất của một iđêan thành tích các iđêan bất khả quy theo nghĩa nguyên tố cùng nhau.
§ 9. Mở rộng việc nghiên cứu sang môđun. Sự bằng nhau của số thành phần trong các phân tích thành môđun bất khả quy.
§ 10. Trường hợp riêng của miền đa thức.
§ 11. Các ví dụ từ lý thuyết số và lý thuyết biểu thức vi phân.
§ 12. Ví dụ từ lý thuyết ước sơ cấp.

[]{.pb n=25}

## Mở đầu. {#h2}

[]{#b2} Nội dung của bài này là *chuyển các định lý phân tích của số nguyên, cũng như của các iđêan trong trường số đại số, sang các iđêan trong miền nguyên bất kỳ và tổng quát hơn là trong vành bất kỳ*. Để dễ hiểu việc chuyển này, trước hết tôi phát biểu các định lý phân tích cho số nguyên dưới một dạng hơi khác với cách thường dùng.

[]{#b3} Trong đẳng thức

$$
a=p_1^{\varrho_1}p_2^{\varrho_2}\ldots p_\sigma^{\varrho_\sigma}=q_1q_2\ldots q_\sigma
$$ {#f1}

[]{#b4 .cont} nếu ta coi các lũy thừa nguyên tố $q_i$ là các thành phần của phân tích, thì các thành phần ấy có những tính chất đặc trưng sau:

[]{#b5} 1. Chúng *đôi một nguyên tố cùng nhau*; nhưng không $q$ nào biểu diễn được thành tích của những số đôi một nguyên tố cùng nhau, vậy theo nghĩa này chúng là bất khả quy. Vì chúng đôi một nguyên tố cùng nhau nên tích $q_1\ldots q_\sigma$ bằng bội chung nhỏ nhất $[q_1\ldots q_\sigma]$.

[]{#b6} 2. Hai thành phần bất kỳ $q_i$ và $q_k$ là *nguyên tố tương đối*; nghĩa là nếu $b\cdot q_i$ chia hết cho $q_k$ thì $b$ chia hết cho $q_k$. Theo nghĩa này chúng cũng bất khả quy.

[]{#b7} 3. Mỗi $q$ là *nguyên sơ*; nghĩa là nếu một tích $b\cdot c$ chia hết cho $q$ mà $b$ không chia hết, thì một lũy thừa[^1] của $c$ chia hết. Hơn nữa, biểu diễn này là biểu diễn bằng *các thành phần nguyên sơ lớn nhất*, vì tích của hai $q$ khác nhau không còn nguyên sơ. Đối với phân tích thành các thành phần nguyên sơ lớn nhất, các $q$ cũng bất khả quy.

[]{#b8} 4. Mỗi $q$ là *bất khả quy* theo nghĩa nó không biểu diễn được thành bội chung nhỏ nhất của hai ước thực sự.

[]{#b9} Quan hệ giữa các số nguyên sơ $q$ này và các số nguyên tố $p$ là: với mỗi $q$ có một và (không kể dấu) chỉ một $p$ là ước của $q$ và có một lũy thừa chia hết cho $q$; đó là số nguyên tố liên kết. Nếu $p^\varrho$ là lũy thừa thấp nhất như thế — $\varrho$ là số mũ của $q$ —, thì riêng ở đây $p^\varrho$ bằng $q$. Bây giờ *định lý duy nhất* có thể phát biểu như sau:

[]{#b10} *Trong hai phân tích khác nhau của một số nguyên thành các thành phần $q$ bất khả quy, nguyên sơ lớn nhất, thì số thành phần, các số nguyên tố liên kết (sai khác dấu) và các số mũ trùng nhau. Vì $p^\varrho=q$ nên chính các $q$ cũng trùng nhau (sai khác dấu).*

[]{#b11} []{.pb n=26}Như đã biết, sự bất định do dấu sẽ mất đi nếu thay cho các số ta xét các iđêan sinh ra từ chúng (tất cả các số chia hết cho $a$); khi đó cách phát biểu trên đúng y như vậy cho phân tích duy nhất của các iđêan trong trường số đại số (hữu hạn) thành lũy thừa của iđêan nguyên tố.

[]{#b12} Trong phần sau (§ 1), ta lấy làm nền một vành tổng quát, chỉ cần thỏa *điều kiện hữu hạn*: mọi iđêan của miền đều có một cơ sở iđêan hữu hạn. Nếu không có một điều kiện hữu hạn như thế thì các iđêan bất khả quy và iđêan nguyên tố không nhất thiết tồn tại, như ta thấy ở miền *tất cả* các số nguyên đại số, trong đó không có phân tích thành iđêan nguyên tố.

[]{#b13} Ta sẽ thấy rằng — ứng với bốn tính chất đặc trưng của các thành phần $q$ — nói chung *có bốn phân tích riêng biệt, cái sau sinh ra từ cái trước bằng cách chia nhỏ thêm*. Trong đó phân tích thành các iđêan bất khả quy theo nghĩa nguyên tố cùng nhau là một biểu diễn thành tích, còn ba phân tích kia là những biểu diễn rút gọn (§ 2) thành bội chung nhỏ nhất. Mối quan hệ giữa iđêan nguyên sơ — các iđêan bất khả quy cũng là nguyên sơ — và iđêan nguyên tố liên kết vẫn được giữ: với mỗi iđêan nguyên sơ $\mathfrak{Q}$ có một iđêan nguyên tố liên kết $\mathfrak{P}$ được xác định duy nhất, là ước của $\mathfrak{Q}$ và có một lũy thừa chia hết cho $\mathfrak{Q}$. Nếu $\mathfrak{P}^\varrho$ là lũy thừa thấp nhất như thế — $\varrho$ là số mũ của $\mathfrak{Q}$ —, thì ở đây $\mathfrak{P}^\varrho$ không nhất thiết trùng với $\mathfrak{Q}$. Bây giờ *định lý duy nhất* được phát biểu như sau:

[]{#b14} *Các phân tích 1 và 2 là duy nhất; trong hai phân tích 3 khác nhau, hoặc hai phân tích 4 khác nhau, số thành phần và các iđêan nguyên tố liên kết trùng nhau*[^2]*; các iđêan cô lập (§ 7) có mặt trong các thành phần được xác định duy nhất.*

[]{#b15} Để chứng minh các định lý phân tích, từ điều kiện hữu hạn ta suy ra “định lý về dây chuyền hữu hạn”, mà Dedekind là người đầu tiên phát biểu cho các môđun số hữu hạn; từ đó ta suy ra biểu diễn 4 của mọi iđêan thành bội chung nhỏ nhất của hữu hạn iđêan bất khả quy. Bằng cách biến đổi khái niệm khả quy của một thành phần, ta được *định lý duy nhất cho phân tích 4 thành iđêan bất khả quy*, là định lý nền tảng. Bằng cách gộp mỗi lần hữu hạn thành phần lại, ta đi lên các phân tích còn lại; các định lý duy nhất của chúng là hệ quả của định lý duy nhất 4.

[]{#b16} []{.pb n=27}Cuối cùng (§ 9) tôi chỉ ra rằng biểu diễn bằng hữu hạn thành phần *bất khả quy* cũng có được dưới những giả thiết yếu hơn; vành không cần giao hoán, và thay cho một iđêan chỉ cần xét một môđun đối với miền ấy. Trong trường hợp tổng quát hơn này vẫn có *sự bằng nhau của số thành phần* trong hai phân tích khác nhau, còn các khái niệm nguyên tố và nguyên sơ thì gắn với tính giao hoán và với khái niệm iđêan; trái lại, khái niệm nguyên tố cùng nhau vẫn giữ được cho các iđêan trong miền không giao hoán.

[]{#b17} Vành đơn giản nhất mà trong đó bốn phân tích riêng biệt thật sự xuất hiện là miền mọi đa thức $n$ biến với hệ số phức bất kỳ. Ở đây từng phân tích có thể được giải thích một cách vô tỷ qua dáng điệu của các hình đại số, và định lý duy nhất cho các iđêan nguyên tố liên kết ứng với định lý cơ bản của lý thuyết khử về khả năng phân tích duy nhất các hình đại số thành những hình bất khả quy. Mọi miền nguyên hữu hạn gồm các đa thức cho thêm những ví dụ khác (§ 10). Nhưng ngay cả miền đơn giản gồm mọi số chẵn, tổng quát hơn là mọi số chia hết cho một số cố định, cũng đã cho một ví dụ về các phân tích riêng biệt một phần (§ 11). Lý thuyết ước sơ cấp (§ 12) cho một ví dụ về lý thuyết iđêan trong miền không giao hoán; ở đó có phân tích duy nhất thành các iđêan, hay các lớp, bất khả quy. Các lớp bất khả quy này đặc trưng hoàn toàn cho những bộ phận bất khả quy của các ước sơ cấp, và có lẽ có thể coi là tương đương của chúng đối với những miền mà lý thuyết ước sơ cấp thông thường không dùng được.

[]{#b18} Về các tài liệu đã có, cần nhận xét như sau: Phân tích thành *các iđêan nguyên sơ lớn nhất* đã được Lasker đưa ra cho miền đa thức với hệ số phức bất kỳ hoặc hệ số nguyên, và được Macaulay phát triển thêm ở một số điểm[^3]. Cả hai đều dựa vào lý thuyết khử, tức là dùng sự kiện rằng một đa thức biểu diễn được một cách duy nhất thành tích các đa thức bất khả quy. Thật ra các định lý phân tích cho iđêan không phụ thuộc vào giả thiết này, như lý thuyết iđêan trong trường số đại số khiến ta phỏng đoán và như bài này chỉ ra. Ngay iđêan nguyên sơ cũng được Lasker và Macaulay định nghĩa dựa trên các khái niệm của lý thuyết khử.

[]{#b19} Phân tích thành các iđêan *bất khả quy* và phân tích thành các iđêan *bất khả quy theo nghĩa nguyên tố tương đối* []{.pb n=28}dường như chưa được nhận thấy trong tài liệu, kể cả cho miền đa thức; chỉ ở Macaulay có một nhận xét về tính duy nhất của các iđêan nguyên sơ cô lập.

[]{#b20} Phân tích thành các iđêan *bất khả quy theo nghĩa nguyên tố cùng nhau* đã được Schmeidler[^4] đưa ra cho miền đa thức, trong đó lý thuyết khử được dùng để chứng minh tính hữu hạn. Nhưng ở đó định lý duy nhất chỉ được phát biểu cho các lớp iđêan, không phải cho chính các iđêan. Định lý duy nhất cho chính các iđêan có trong một bài viết chung[^5], nói về các iđêan trong miền đa thức không giao hoán. Ở đó chỉ dùng đến cơ sở iđêan hữu hạn, vì vậy các định lý và phương pháp vẫn đúng cho vành tổng quát; nhờ bài này, chúng có thể được làm mạnh thêm về mặt số thành phần bằng nhau (§ 11). Các nghiên cứu ở đây là một sự tổng quát hóa mạnh và phát triển tiếp các khái niệm làm nền cho hai bài ấy. Điều cốt yếu của hai bài ấy là bước chuyển từ biểu diễn thành bội chung nhỏ nhất sang một phân tích cộng tính của hệ các lớp thặng dư. Ở đây, để trình bày đơn giản hơn, ta trở lại với bội chung nhỏ nhất; khi đó ứng với phân tích cộng tính là việc biến đổi khái niệm khả quy thành một tính chất của phần bù (§ 3). Tuy vậy, bằng những lập luận về cơ bản giống như trong bài viết chung, mọi định lý nêu ở đây cũng có thể hiểu là các định lý phân tích cộng tính cho hệ các lớp thặng dư và một số hệ con của nó. Hệ các lớp thặng dư này là một vành có cùng mức tổng quát như vành lấy làm nền lúc đầu; vì mỗi vành đều có thể coi là hệ các lớp thặng dư của iđêan ứng với tập hợp tất cả các hệ thức đồng nhất giữa các phần tử của vành; hoặc ứng với một hệ con của các hệ thức ấy, nếu ta giả sử các hệ thức còn lại cũng được thỏa mãn trong miền.

[]{#b21} Nhận xét này cũng cho thấy vị trí của các bài của Fraenkel[^6]. Fraenkel xét các phân tích cộng tính của những vành chịu các điều kiện hạn chế (có phần tử chính quy, chia được cho các phần tử ấy, điều kiện phân tích được) đến mức đối với iđêan tương []{.pb n=29}ứng, bốn phân tích trùng nhau. Vì sự trùng nhau này, điều kiện hữu hạn của ông, rằng iđêan chỉ có hữu hạn ước thực sự — nhân tiện nói thêm, ông cũng bỏ điều kiện này ở một phần —, không phải là một hạn chế mạnh hơn điều kiện của chúng tôi. Điểm xuất phát của Fraenkel là do những mục đích khác, chủ yếu mang tính đại số, của các bài ấy quy định; bằng mở rộng đại số, ông đi đến những vành tổng quát hơn với các điều kiện ít hạn chế hơn.

[^1]: Nếu lũy thừa này luôn là lũy thừa bậc nhất thì, như đã biết, đó là các số nguyên tố.

[^2]: Có lẽ hơn thế nữa các số mũ cũng trùng nhau, và tổng quát hơn nữa các thành phần tương ứng đẳng cấu với nhau.

[^3]: E. Lasker, Zur Theorie der Moduln und Ideale. Math. Ann. 60 (1905), tr. 20, Định lý VII và XIII. — F. S. Macaulay, On the Resolution of a given Modular System into Primary Systems including some Properties of Hilbert Numbers. Math. Ann. 74 (1913), tr. 66.

[^4]: W. Schmeidler, Über Moduln und Gruppen hyperkomplexer Größen. Math. Zeitschr. 3 (1919), tr. 29.

[^5]: E. Noether-W. Schmeidler, Moduln in nichtkommutativen Bereichen, insbesondere aus Differential- und Differenzenausdrücken. Math. Zeitschr. 8 (1920), tr. 1.

[^6]: A. Fraenkel, Über die Teiler der Null und die Zerlegung von Ringen. J. f. M. 145 (1914), tr. 139. Über gewisse Teilbereiche und Erweiterungen von Ringen. Habilitationsschrift, Leipzig, Teubner, 1916. Über einfache Erweiterungen zerlegbarer Ringe. J. f. M. 151 (1920), tr. 121.
