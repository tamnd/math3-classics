---
work: euler-e053-koenigsberg
section: 1
title: Lời giải một bài toán thuộc về hình học vị trí
lang: vi
translator: Claude Opus 5.6
source_hash: eb6f2580e5e8a49d
---

[]{.pb n=128}

[]{#b1 .center} TÁC GIẢ *Leonh. Euler.*

[]{#b2} § 1. Ngoài phần hình học bàn về các đại lượng, phần mà thời nào người ta cũng nghiên cứu hết sức chăm chú, còn có một phần khác đến nay vẫn còn rất xa lạ. *Leibniz* là người đầu tiên nhắc đến phần này và gọi nó là hình học vị trí. Theo ông, phần này chỉ lo việc xác định vị trí và tìm ra các tính chất của vị trí; trong việc ấy không cần xét đến đại lượng, cũng không cần dùng phép tính với đại lượng. Nhưng những bài toán nào thuộc về hình học vị trí này, và phải dùng phương pháp nào để giải chúng, thì vẫn chưa được xác định rõ. Mới đây có người nhắc đến một bài toán. Bài toán ấy trông có vẻ thuộc về hình học, nhưng nó không đòi hỏi xác định đại lượng nào, cũng không thể giải được nhờ phép tính với đại lượng. Vì vậy tôi không ngần ngại xếp nó vào hình học vị trí, nhất là vì trong lời giải chỉ có vị trí được xét đến, còn phép tính thì hoàn toàn không có ích gì. Do đó tôi quyết định trình bày ở đây, như một mẫu của hình học vị trí, phương pháp mà tôi đã tìm ra để giải các bài []{.pb n=129} toán loại này.

[]{#b3} § 2. Bài toán ấy, mà người ta nói với tôi là khá quen thuộc, như sau. Ở Königsberg nước Phổ có một hòn đảo A, gọi là [der Kneiphof]{lang=deu}, và con sông bao quanh đảo chia thành hai nhánh, như có thể thấy trên hình. Trên các nhánh của con sông này có bảy cây cầu *a*, *b*, *c*, *d*, *e*, *f* và *g*. Về những cây cầu ấy, người ta đặt ra câu hỏi: liệu có ai sắp đặt được một hành trình sao cho mình đi qua mỗi cây cầu một lần và không quá một lần hay không? Tôi được nghe rằng có người bảo là không thể, có người thì nghi ngờ, nhưng không ai khẳng định là có thể. Từ đó tôi tự đặt ra bài toán rất tổng quát sau đây: dù hình dạng con sông và cách nó chia nhánh ra sao, và dù số cầu là bao nhiêu, hãy tìm xem có thể đi qua mỗi cây cầu chỉ một lần hay không.

[]{#g1}
![Hình 1. Con sông, tô màu xám, chảy quanh đảo A. Vùng đất C ở phía trên, vùng đất B ở phía dưới, vùng đất D ở bên phải, giữa hai nhánh sông. Cầu a và b nối A với B, cầu c và d nối A với C, cầu e nối A với D, cầu f nối B với D, cầu g nối C với D.](figures/g1.svg)

[]{#b4} § 3. Riêng bài toán Königsberg về bảy cây cầu thì có thể giải bằng cách liệt kê đầy đủ mọi hành trình có thể có; từ đó sẽ biết có hành trình nào thỏa mãn hay không. Nhưng vì số tổ hợp quá lớn nên cách giải này sẽ quá khó và quá nhọc công, còn trong những câu hỏi khác với nhiều cầu hơn hẳn thì thậm chí không thể áp dụng được. Hơn nữa, nếu làm theo cách này cho đến cùng thì sẽ tìm ra nhiều điều không có trong câu hỏi; chắc chắn nguyên nhân của khó khăn lớn đến thế nằm ở đây. Vì vậy tôi bỏ phương pháp này và tìm một phương pháp khác, một phương pháp không cho gì []{.pb n=130} hơn ngoài việc chỉ ra có thể sắp đặt một hành trình như thế hay không; bởi tôi đoán rằng phương pháp như vậy sẽ đơn giản hơn nhiều.

[]{#b5} § 4. Toàn bộ phương pháp của tôi dựa trên một cách ký hiệu thích hợp cho từng lượt qua cầu. Trong cách này tôi dùng các chữ hoa A, B, C, D, ghi vào từng vùng đất bị sông ngăn cách. Vậy nếu ai đó đi từ vùng A sang vùng B qua cầu *a* hoặc *b*, tôi ký hiệu lượt qua cầu này bằng hai chữ AB. Chữ thứ nhất cho biết vùng mà người bộ hành đã rời khỏi, chữ thứ hai cho biết vùng mà người ấy tới sau khi qua cầu. Nếu sau đó người bộ hành rời vùng B sang vùng D qua cầu *f*, lượt qua cầu này được biểu diễn bằng hai chữ BD. Còn hai lượt qua cầu AB và BD thực hiện liên tiếp thì tôi ký hiệu chỉ bằng ba chữ ABD, vì chữ B ở giữa vừa chỉ vùng mà người ấy tới ở lượt thứ nhất, vừa chỉ vùng mà người ấy rời khỏi ở lượt thứ hai.

[]{#b6} § 5. Tương tự, nếu người bộ hành đi tiếp từ vùng D sang vùng C qua cầu *g*, tôi sẽ ký hiệu ba lượt qua cầu liên tiếp này bằng bốn chữ ABDC. Vì từ bốn chữ ABDG này ta hiểu rằng người bộ hành lúc đầu ở vùng A, đã sang vùng B, từ đó đi tiếp đến vùng D, rồi từ D đi tiếp nữa sang C. Mà các vùng này bị sông ngăn cách với nhau, nên người bộ hành nhất thiết đã qua ba cây cầu. Như vậy, các lượt qua cầu thực hiện liên tiếp trên bốn cây cầu được ký hiệu bằng năm chữ; và nếu người bộ hành đi qua một số cầu tùy ý, chuyến đi của người ấy sẽ được ký hiệu bằng một số chữ lớn hơn số cầu []{.pb n=131} một đơn vị. Vì thế, để ký hiệu lượt qua bảy cây cầu cần có tám chữ.

[]{#b7} § 6. Trong cách ký hiệu này tôi không xét lượt qua cầu đã diễn ra trên những cây cầu nào; nhưng nếu cùng một lượt qua cầu từ vùng này sang vùng kia có thể thực hiện trên cầu này hay cầu khác trong nhiều cầu thì đi qua cầu nào cũng như nhau, miễn là tới được vùng đã ghi. Từ đó ta hiểu rằng, nếu có thể sắp đặt một hành trình qua bảy cây cầu trên hình sao cho mỗi cầu được đi qua một lần, và do đó không cầu nào được đi qua hai lần, thì hành trình ấy có thể biểu diễn bằng tám chữ. Các chữ này phải được xếp sao cho hai chữ A và B đứng liền nhau hai lần, vì có hai cây cầu *a* và *b* nối hai vùng A và B này. Tương tự, trong dãy tám chữ ấy hai chữ A và C cũng phải đứng liền nhau hai lần. Kế đó, hai chữ A và D sẽ đứng liền nhau một lần; cũng vậy, hai chữ B và D, rồi hai chữ C và D, nhất thiết phải đứng liền nhau một lần.

[]{#b8} § 7. Vậy câu hỏi quy về việc này: từ bốn chữ A, B, C và D lập một dãy tám chữ, trong đó mỗi cặp chữ liền nhau kể trên xuất hiện đúng số lần đã định. Nhưng trước khi bỏ công tìm một cách xếp như thế, nên chỉ ra xem các chữ này có thể xếp được theo cách ấy hay không. Vì nếu chứng minh được rằng hoàn toàn không thể có cách xếp như thế thì mọi công sức bỏ ra để lập nó đều vô ích. Do đó tôi đã tìm một quy tắc, nhờ nó mà cả với câu hỏi này lẫn với []{.pb n=132} mọi câu hỏi tương tự, ta dễ dàng phân biệt được có thể có cách xếp chữ như thế hay không.

[]{#b9} § 8. Để tìm quy tắc ấy, tôi xét riêng một vùng A, có một số tùy ý cầu *a*, *b*, *c*, *d* v.v. dẫn tới. Trong các cầu này, trước hết tôi chỉ xét một cầu *a* dẫn tới vùng A. Nếu người bộ hành đi qua cầu này thì hoặc trước lượt qua cầu người ấy phải ở vùng A, hoặc sau lượt qua cầu người ấy tới A. Vì thế, theo cách ký hiệu lượt qua cầu đã đặt ra ở trên, chữ A phải xuất hiện một lần. Nếu có ba cây cầu, chẳng hạn *a*, *b*, *c*, dẫn tới vùng A, và người bộ hành đi qua cả ba, thì trong ký hiệu chuyến đi ấy chữ A sẽ xuất hiện hai lần, dù người ấy có bắt đầu hành trình từ A hay không. Tương tự, nếu có năm cây cầu dẫn tới A thì trong ký hiệu lượt qua tất cả các cầu đó, chữ A phải xuất hiện ba lần. Và nếu số cầu là một số lẻ bất kỳ thì cộng thêm một vào số ấy rồi lấy một nửa, ta được số lần chữ A phải xuất hiện.

[]{#g2}
![Hình 2. Một con sông, tô màu xám, nằm ngang hình. Vùng đất A ở phía trên, vùng đất B ở phía dưới. Sáu cây cầu a, b, c, d, e và f, theo thứ tự này từ trái sang phải, nối A với B.](figures/g2.svg)

[]{#b10} § 9. Vậy trong trường hợp các cây cầu Königsberg cần đi qua, vì có năm cây cầu *a*, *b*, *c*, *d*, *e* dẫn tới đảo A nên trong ký hiệu lượt qua các cầu này, chữ A nhất thiết phải xuất hiện ba lần. Kế đó, chữ B phải xuất hiện hai lần, vì có ba cây cầu dẫn tới vùng B; tương tự, chữ D phải xuất hiện hai lần, và chữ C cũng hai lần. Do đó, trong dãy tám chữ đáng lẽ dùng để ký hiệu lượt qua bảy cây cầu, chữ A sẽ phải có mặt ba lần, còn mỗi chữ []{.pb n=133} B, C và D sẽ phải có mặt hai lần; nhưng điều này hoàn toàn không thể xảy ra trong một dãy tám chữ. Từ đó thấy rõ rằng không thể sắp đặt một lượt qua cầu như thế trên bảy cây cầu Königsberg.

[]{#b11} § 10. Bằng cách tương tự, trong mọi trường hợp khác về các cây cầu, nếu số cầu dẫn tới mỗi vùng đều là số lẻ, ta có thể xét xem có thực hiện được lượt qua cầu, mỗi cầu một lần, hay không. Vì nếu tổng số lần mà các chữ phải xuất hiện bằng số tất cả các cầu cộng thêm một thì lượt qua cầu như thế có thể thực hiện được. Còn nếu, như trong ví dụ của chúng ta, tổng số lần ấy lớn hơn số cầu cộng thêm một thì không thể nào sắp đặt được lượt qua cầu như thế. Quy tắc mà tôi đã cho để tìm số lần của chữ A từ số cầu dẫn tới vùng A vẫn đúng như nhau, dù mọi cầu đều dẫn từ một vùng B, như biểu diễn trên hình, hay từ những vùng khác nhau; vì tôi chỉ xét vùng A và hỏi chữ A phải xuất hiện bao nhiêu lần.

[]{#b12} § 11. Nhưng nếu số cầu dẫn tới vùng A là số chẵn thì khi xét lượt qua từng cầu, phải để ý xem người bộ hành có bắt đầu hành trình từ vùng A hay không. Vì nếu có hai cây cầu dẫn tới A và người bộ hành bắt đầu hành trình từ A thì chữ A phải xuất hiện hai lần: phải có một lần để chỉ việc rời A qua một cầu, và một lần nữa để chỉ việc trở về []{.pb n=134} A qua cầu kia. Còn nếu người bộ hành bắt đầu hành trình từ một vùng khác thì chữ A chỉ xuất hiện một lần; vì theo cách ký hiệu mà tôi đã định cho những hành trình như vậy, chữ A viết một lần sẽ chỉ cả việc tới A lẫn việc rời khỏi đó.

[]{#b13} § 12. Bây giờ giả sử có bốn cây cầu dẫn tới vùng A, và người bộ hành bắt đầu hành trình từ A. Khi đó trong ký hiệu của cả hành trình, chữ A sẽ phải có mặt ba lần, nếu người ấy đi qua mỗi cầu một lần. Nhưng nếu người ấy bắt đầu đi từ một vùng khác thì chữ A chỉ xuất hiện hai lần. Khi có sáu cây cầu dẫn tới vùng A, chữ A sẽ xuất hiện bốn lần nếu người ấy bắt đầu đi từ A; còn nếu lúc đầu người bộ hành không xuất phát từ A thì chữ A chỉ phải xuất hiện ba lần. Vậy nói chung, nếu số cầu là số chẵn thì một nửa số ấy cho số lần chữ A phải xuất hiện, nếu điểm bắt đầu không ở vùng A; còn lấy một nửa ấy rồi cộng thêm một, ta được số lần chữ A phải xuất hiện khi hành trình bắt đầu ở chính vùng A.

[]{#b14} § 13. Nhưng vì một hành trình như thế chỉ có thể bắt đầu từ một vùng duy nhất nên từ số cầu dẫn tới mỗi vùng, tôi xác định số lần mà chữ chỉ vùng ấy phải xuất hiện như sau: nếu số cầu là số lẻ, tôi cộng thêm một vào số cầu rồi lấy một nửa; còn nếu số cầu là số chẵn, tôi lấy một nửa của chính số cầu. Sau đó, nếu tổng số lần bằng số cầu cộng thêm một thì lượt qua cầu mong muốn thực hiện được, nhưng phải bắt đầu từ một vùng có số lẻ cầu []{.pb n=135} dẫn tới. Còn nếu lấy số cầu cộng thêm một mà tổng số lần kém kết quả ấy một đơn vị thì lượt qua cầu sẽ thực hiện được khi bắt đầu từ một vùng có số chẵn cầu dẫn tới, vì như thế số lần phải tăng thêm một.

[]{#b15} § 14. Vậy khi cho một hình bất kỳ gồm nước và cầu, để xét xem có ai đi qua được mỗi cầu một lần hay không, tôi tiến hành các bước như sau. Thứ nhất, tôi ký hiệu các vùng bị nước ngăn cách với nhau bằng các chữ A, B, C v.v. Thứ hai, tôi lấy số tất cả các cầu, cộng thêm một, rồi ghi số ấy ở đầu các bước làm dưới đây. Thứ ba, tôi viết các chữ A, B, C v.v. chữ này dưới chữ kia, và bên cạnh mỗi chữ tôi ghi số cầu dẫn tới vùng đó. Thứ tư, tôi đánh dấu sao vào những chữ có số chẵn ghi bên cạnh. Thứ năm, tôi ghi thêm một nửa của mỗi số chẵn này; còn với mỗi số lẻ thì tôi cộng thêm một rồi ghi một nửa của kết quả vào bên cạnh. Thứ sáu, tôi cộng các số viết sau cùng này thành một tổng. Nếu tổng ấy nhỏ hơn số ghi ở đầu một đơn vị, hoặc bằng số đó, tức là bằng số cầu cộng thêm một, thì tôi kết luận rằng lượt qua cầu mong muốn có thể thực hiện được. Nhưng phải nhớ điều này: nếu tổng tìm được nhỏ hơn số ghi ở trên một đơn vị thì phải bắt đầu đi từ một vùng có dấu sao; ngược lại, nếu tổng bằng số đã ghi ở đầu thì phải bắt đầu từ một vùng không có dấu. Vậy với trường hợp Königsberg, tôi tiến hành các bước như sau:

[]{.pb n=136}

[]{#b16 .center} Số cầu 7, vậy ta có 8

[]{#t1}
|  | *Cầu* |  |
| --- | --- | --- |
| A, | 5 | 3 |
| B, | 3 | 2 |
| C, | 3 | 2 |
| D, | 3 | 2 |

[]{#b17 .cont} Vậy vì kết quả lớn hơn 8 nên không thể nào thực hiện được một lượt qua cầu như thế.

[]{#b18} § 15. Cho hai hòn đảo A và B có nước bao quanh, và có bốn con sông thông với vùng nước ấy, như hình vẽ biểu diễn. Ngoài ra, giả sử có mười lăm cây cầu *a*, *b*, *c*, *d* v.v. bắc qua vùng nước bao quanh hai đảo và qua các con sông. Hỏi có ai sắp đặt được một hành trình sao cho mình đi qua mọi cầu, nhưng không cầu nào quá một lần, hay không. Vậy trước hết tôi ký hiệu mọi vùng bị nước ngăn cách với nhau bằng các chữ A, B, C, D, E, F; như thế có sáu vùng. Sau đó tôi cộng thêm một vào số cầu 15 và ghi tổng 16 ở đầu các bước làm dưới đây.

[]{#g3}
![Hình 3. Nước, tô màu xám, chảy quanh hai hòn đảo, A bên trái và B bên phải. Bốn con sông nối với vùng nước này và chia phần đất bên ngoài thành C ở bên trái, D ở phía trên bên trái, E ở phía trên bên phải và F ở phía dưới. Có mười lăm cây cầu. Cầu a nối E với F, cầu b và c nối B với F, cầu d và e nối A với F, cầu f nối C với F, cầu g và h nối A với C, cầu i nối C với D, cầu k nối A với D, cầu l nối D với E, cầu m và n nối A với E, cầu o nối B với E, cầu p nối A với B.](figures/g3.svg)

[]{#t2}
|  |  | 16 |
| --- | --- | --- |
| A\* — | 8 | 4 |
| B\* — | 4 | 2 |
| C\* — | 4 | 2 |
| D — | 3 | 2 |
| E — | 5 | 3 |
| F\* — | 6 | 3 |
|  |  | 16 |

[]{#b19 .cont} []{.pb n=137} Thứ ba, tôi viết các chữ A, B, C v.v. chữ này dưới chữ kia, và bên cạnh mỗi chữ tôi đặt số cầu dẫn tới vùng đó: chẳng hạn có tám cầu dẫn tới A, bốn cầu dẫn tới B, v.v. Thứ tư, tôi đánh dấu sao vào những chữ có số chẵn đi kèm. Thứ năm, tôi viết vào cột thứ ba một nửa của các số chẵn; còn các số lẻ thì tôi cộng thêm một rồi ghi một nửa vào bên cạnh. Thứ sáu, tôi cộng các số ở cột thứ ba lại với nhau và được tổng 16. Vì tổng này bằng số 16 ghi ở trên nên suy ra lượt qua cầu có thể thực hiện theo cách mong muốn, miễn là hành trình bắt đầu từ vùng D hoặc từ vùng E, vì đó là các vùng không có dấu sao. Hành trình có thể đi như sau: E*a*F*b*B*c*F*d*A*e*F*f*C*g*A*h*C*i*D*k*A*m*E*n*A*p*B*o*E*l*D, trong đó, giữa các chữ hoa, tôi ghi cả những cây cầu được đi qua.

[]{#b20} § 16. Vậy bằng cách này, ngay cả trong trường hợp phức tạp nhất, ta cũng dễ dàng xét xem lượt qua mọi cầu, mỗi cầu chỉ một lần, có thể thực hiện được hay không. Nhưng tôi sẽ đưa ra một cách còn dễ hơn nhiều để phân biệt điều đó; cách này có thể rút ra không khó từ chính cách trên, sau khi tôi nêu những nhận xét dưới đây. Trước hết, tôi nhận xét rằng mọi số cầu ghi bên cạnh các chữ A, B, C cộng lại thì gấp đôi số tất cả các cầu. Lý do là trong cách đếm này, với từng vùng, người ta đếm mọi cầu dẫn tới vùng ấy, nên tính chung lại mỗi cầu được đếm hai lần; vì mỗi cầu được tính cho cả hai vùng mà nó nối.

[]{#b21} []{.pb n=138} § 17. Từ nhận xét này suy ra rằng tổng của mọi số cầu dẫn tới từng vùng là một số chẵn, vì một nửa của nó bằng số cầu. Vậy trong các số cầu dẫn tới mỗi vùng, không thể có đúng một số lẻ; cũng không thể có ba số lẻ, hay năm số lẻ, v.v. Do đó, nếu trong các số cầu ghi bên cạnh các chữ A, B, C v.v. có những số lẻ thì số các số lẻ ấy nhất thiết phải chẵn. Chẳng hạn, trong ví dụ Königsberg có bốn số cầu lẻ ghi bên cạnh các chữ chỉ vùng A, B, C, D, như có thể thấy ở § 14; còn trong ví dụ ngay trước, ở § 15, chỉ có hai số lẻ, ghi bên cạnh các chữ D và E.

[]{#b22} § 18. Vì tổng của mọi số đi kèm các chữ A, B, C v.v. bằng hai lần số cầu nên rõ ràng tổng ấy cộng thêm hai rồi chia cho 2 thì cho số ghi ở đầu các bước làm. Vậy nếu mọi số ghi bên cạnh các chữ A, B, C, D v.v. đều chẵn, và ta lấy một nửa của từng số để được các số ở cột thứ ba, thì tổng các số này sẽ nhỏ hơn số ghi ở đầu một đơn vị. Vì thế trong những trường hợp này luôn có thể thực hiện lượt qua mọi cầu. Thật vậy, hành trình bắt đầu từ vùng nào thì vùng ấy cũng có số chẵn cầu dẫn tới, đúng như yêu cầu. Chẳng hạn, trong ví dụ Königsberg, người ta có thể đi qua mọi cầu, mỗi cầu hai lần; vì khi đó mỗi cầu như được chia thành hai, và số cầu dẫn tới mỗi vùng sẽ là số chẵn.

[]{#b23} []{.pb n=139} § 19. Ngoài ra, nếu trong các số ghi bên cạnh các chữ A, B, C v.v. chỉ có hai số lẻ, còn mọi số khác đều chẵn, thì lượt qua cầu mong muốn luôn thực hiện được, miễn là hành trình bắt đầu từ một vùng có số lẻ cầu dẫn tới. Vì nếu chia đôi các số chẵn, và cũng chia đôi các số lẻ sau khi cộng thêm một, như đã quy định, thì tổng các nửa ấy sẽ lớn hơn số cầu một đơn vị, và do đó bằng chính số ghi ở đầu. Từ đó còn thấy rằng, nếu ở cột thứ hai có bốn, sáu, tám v.v. số lẻ thì tổng các số ở cột thứ ba sẽ lớn hơn số ghi ở đầu, và vượt số ấy một, hai, ba v.v. đơn vị, nên không thể thực hiện được lượt qua cầu.

[]{#b24} § 20. Vậy với bất kỳ trường hợp nào được cho, nhờ quy tắc sau đây, ta có thể biết ngay và rất dễ dàng là có sắp đặt được một lượt qua mọi cầu, mỗi cầu một lần, hay không. Nếu có nhiều hơn hai vùng mà số cầu dẫn tới là số lẻ thì có thể khẳng định chắc chắn rằng không có lượt qua cầu như thế. Còn nếu chỉ có hai vùng mà số cầu dẫn tới là số lẻ thì lượt qua cầu thực hiện được, miễn là hành trình bắt đầu ở một trong hai vùng ấy. Cuối cùng, nếu không có vùng nào mà số cầu dẫn tới là số lẻ thì lượt qua cầu có thể sắp đặt theo cách mong muốn, dù bắt đầu đi từ vùng nào. Vậy với quy tắc này, bài toán đã cho được giải đáp trọn vẹn.

[]{#b25} []{.pb n=140} § 21. Nhưng khi đã tìm thấy rằng có thể sắp đặt được một lượt qua cầu như thế thì còn lại câu hỏi phải dẫn hành trình ra sao. Để làm việc này, tôi dùng quy tắc sau. Trong ý nghĩ, cứ hai cầu cùng dẫn từ một vùng sang một vùng khác thì bỏ đi, và làm như thế chừng nào còn làm được; như vậy số cầu thường sẽ giảm đi rất nhiều. Sau đó hãy tìm hành trình mong muốn qua các cầu còn lại, việc này sẽ dễ. Khi đã tìm được, những cầu đã bỏ đi trong ý nghĩ sẽ không làm xáo trộn hành trình ấy bao nhiêu; ai chú ý một chút sẽ thấy ngay điều đó. Và tôi cho rằng không cần chỉ dẫn gì thêm về việc thực sự lập ra các hành trình.
