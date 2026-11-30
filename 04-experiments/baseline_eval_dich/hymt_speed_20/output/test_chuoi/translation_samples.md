# Các đoạn đã dịch

## Đan_Khê_tâm_pháp__p2 — trang 2, phần 0

Nguồn:

本書簡介
本書簡介：
《丹溪心法》成書於元末明初，由朱震亨、戴思恭著，成書於西元1347年。這部叢書輯錄了朱丹溪的主要著作和他的私淑弟子戴思恭的一些著作。元·朱震亨著《丹溪心法》，凡書5卷。元·朱震亨著《醫學發明》，凡書1卷。元·朱震亨著《脈訣指掌》又名《脈訣指掌病式圖說》，凡書1卷。明·戴思恭錄《金匱鉤玄》，凡書3卷。明·戴思恭述《証治要訣》，凡書12卷。元·朱震亨著《活法機要》，凡書1卷。明·戴思恭輯《証治要訣類方》，凡書4卷。附錄宋濂撰《故丹溪先生朱公石表辭》。戴九靈撰《丹溪翁傳》。
《丹溪心法》並非朱氏手筆，而是由其門人根據丹翁先生平素所述及臨床治驗記錄整理纂輯成編的。

Model sinh:

Giới thiệu về cuốn sách này:
Đan Khê tâm pháp được biên soạn vào cuối thời Nguyên và đầu thời Minh, do Chu Chấn Hanh và Đới Tư Cung cùng nhau viết, hoàn thành vào năm 1347. Bộ sách này tập hợp các tác phẩm chính của Chu Đan Khê cùng một số tác phẩm của đệ tử thân cận của ông là Đới Tư Cung. Chu Chấn Hanh của triều Nguyên đã viết Đan Khê tâm pháp, gồm 5 quyển; ông cũng viết Y học phát minh, gồm 1 quyển; và Mạch giải chỉ chưởng, còn có tên khác là Mạch giải chỉ chưởng bệnh thức đồ thuyết, cũng gồm 1 quyển. Đới Tư Cung của triều Minh đã ghi chép Kim quỹ câu huyền, gồm 3 quyển; ông cũng soạn Thuyết trị yếu giải, gồm 12 quyển. Chu Chấn Hanh của triều Nguyên còn viết Hoạt pháp cơ yếu, gồm 1 quyển; Đới Tư Cung của triều Minh tổng hợp Thuyết trị yếu giải loại phương, gồm 4 quyển. Ngoài ra, còn có phụ lục gồm Lời từ biệt của Song Lian dành cho cụ Chu Đan Khê và Tiểu sử của Chu Đan Khê do Đới Cửu Linh viết.

Đan Khê tâm pháp không phải là tác phẩm do chính Chu Đan Khê viết ra, mà là do các môn đệ của ông dựa trên những gì ông thường nói và các ghi chép về kinh nghiệm lâm sàng để biên soạn thành cuốn sách này.

## Đan_Khê_tâm_pháp__p7 — trang 7, phần 0

Nguồn:

但不管如何，在沒有一個標準出現以前，這些都只是治標不治本，只會造成更多的字碼混亂，任何的人，或者字型檔的開發者，勢必還是需要進行移植的動作，麻煩且費時。
處理中醫古難字，我們的方法說明：
我們必須將4000多字的古難字轉換成Unicode並建立其圖檔
1. 将  $ 0x8140 \sim 0x8DFE $ 與  $ 0x8E40 \sim 0xA0FE $ 的字型改用 Unicode
2. 若不存在於 Unicode，則用 CNS 圖片或者自行製作圖片
缺字問題：


Model sinh:

Nhưng dù thế nào đi nữa, trước khi có một tiêu chuẩn được đặt ra, tất cả những biện pháp này chỉ giải quyết được các vấn đề bề ngoài mà chưa thể loại bỏ nguyên nhân gốc rễ; chúng chỉ khiến cho sự lộn xộn về các ký tự càng trở nên nghiêm trọng hơn mà thôi. Bất kỳ ai, hoặc những người phát triển các bộ phông chữ, đều sẽ phải tiến hành các thao tác chuyển đổi những ký tự này sang định dạng Unicode, và đây là một công việc tốn công sức và thời gian.

Đối với việc xử lý các ký tự cổ trong y học Trung Quốc, phương pháp của chúng tôi như sau:
Chúng tôi cần phải chuyển đổi hơn 4000 ký tự cổ này sang định dạng Unicode và tạo ra các tập tin hình ảnh tương ứng cho chúng:
1. Thay thế các phông chữ thuộc khoảng mã $0x8140 \sim 0x8DFE$ và $0x8E40 \sim 0xA0FE$ bằng phông chữ Unicode.
2. Nếu những ký tự đó không tồn tại trong bộ Unicode, thì sẽ sử dụng hình ảnh từ bộ CNS hoặc tự thiết kế hình ảnh riêng.

Vấn đề về những ký tự còn thiếu…

## Đan_Khê_tâm_pháp__p18 — trang 18, phần 0

Nguồn:

之中，坐於明堂之上，受業於岐伯，傳道於雷公，曰陰陽者，天地之道也，綱紀萬物變化，生殺之妙，蓋有不測之神斡旋宰制於其間也，人或受邪生病，不離於陰陽也，病既本於此，為工者豈可他求哉，必求於陰陽可也，至真要大論曰，有求之無者求之，此求其病機之說，與夫求於本，其理一也。丹溪心法論終。

Model sinh:

Trong số đó, có người ngồi ở nơi cao ráo, học hỏi dưới sự chỉ dạy của Kỳ Bá, và truyền bá giáo lý cho Lôi Công. Người này nói rằng âm dương chính là đạo lý của trời đất, là nguyên tắc điều khiển mọi sự thay đổi và biến hóa của vạn vật, cũng như bí mật của sự sinh sôi và tử vong. Chắc chắn có những thế lực thần bí không thể lường trước đang điều khiển mọi thứ ở đó. Khi con người mắc bệnh do tà khí xâm nhập, thì nguyên nhân cũng xuất phát từ âm dương. Vì bệnh đã bắt nguồn từ đây, thì những người chữa bệnh không thể tìm kiếm nguyên nhân ở nơi khác, mà phải tìm kiếm ngay trong âm dương. Cuốn “Đan Khê tâm pháp” đã nói rõ điều này.

## Đan_Khê_tâm_pháp__p24 — trang 24, phần 0

Nguồn:

曰朮茯苓各二兩，謂勝脾土之濕也，初秋大暑之後，本方中加厚朴一兩，藿香一兩，桂一兩，謂迎而奪太陰之氣也，望冬霜降之後，本方中加附子，官桂各一兩，當歸二兩，謂勝少陰之氣也，如得春氣候，減冬所加四時類此，此雖立四時加減，更宜臨病之際，審察虛實寒熱，土地之宜，邪氣多少，此藥具七情六欲，四氣無使五臟偏勝，及不動於榮衛，如風秘服之，永不結燥，此藥與天麻丸相為表裏，治未病之聖藥也，若已病者更宜常服，無問男女老幼，驚癇，搐搦，急慢驚風，四時傷寒等病，服之神效。四白丹。能清肺氣，養魄，謂中風者，多昏冒，氣不清利也。

Model sinh:

Dùng 2 lạng Đương quy và 2 lạng Phục linh; điều này nhằm khắc phục tình trạng thấp nước trong tạng Tỳ. Vào cuối mùa thu, sau thời điểm Đại Thử, trong công thức này nên thêm 1 lạng Hòa bộ và 1 lạng Hồ tiêu để thu hút và loại bỏ khí của tạng Thái Âm. Khi sắp đến mùa đông, sau thời điểm Sương giáng, trong công thức này nên thêm 1 lạng Phụ tử và 1 lạng Quế, cùng với 2 lạng Đương quy; điều này nhằm khắc phục tình trạng khí yếu của tạng Thiểu Âm. Nếu thời tiết vào mùa xuân phù hợp, có thể giảm bớt những thành phần được thêm vào vào mùa đông; cứ thế tuân theo các mùa khác nhau. Mặc dù công thức này được thiết kế theo các mùa, nhưng khi áp dụng thực tế, cần phải xem xét kỹ lưỡng tình trạng sức khỏe, thể trạng lạnh hay nóng, đặc điểm địa phương, và lượng tà khí có trong cơ thể. Loại thuốc này có thể điều chỉnh được bảy tình cảm và sáu dục vọng con người, đồng thời giúp cho năm tạng không bị mất cân bằng, và không ảnh hưởng đến hệ tuần hoàn máu. Nếu sử dụng trong trường hợp táo bón, thuốc này sẽ giúp ngăn chặn tình trạng khô cứng. Loại thuốc này kết hợp với viên Thiên ma thành một bộ thuốc hiệu quả trong việc điều trị các bệnh chưa phát sinh; đối với những người đã mắc bệnh, việc sử dụng thường xuyên càng có tác dụng tốt hơn. Dù là nam hay nữ, già hay trẻ, những người mắc chứng co giật, cứng người, sốt co giật cấp tính hoặc mãn tính, cảm lạnh do thời tiết gây ra, đều có thể đạt được hiệu quả thần kỳ khi sử dụng loại thuốc này. Thuốc Tứ Bạch Đan có thể thanh lọc khí phổi, nuôi dưỡng tâm hồn; đối với những người bị trúng phong, họ thường xuyên bị choáng váng và khí trong cơ thể không được lưu thông tốt.

## Đan_Khê_tâm_pháp__p35 — trang 35, phần 0

Nguồn:

以白芷石膏三物湯以盡其邪。六和湯。人參,知母,草果,貝母,烏梅,白芷,槟榔,柴胡(各一錢用酒拌),常山(二錢)。右剉,水煎,薑三片,棗一箇。秘方清脾丸。治瘧三日一發,或十日一發。薑黃 (三錢),白朮(一兩半),人參,槟榔,草果,莪朮(醋炒),厚朴(各半兩),黄芩,半夏,青皮(各一兩),甘草(三錢)。右為末,飯丸如梧子大,每六十丸食遠白湯下,日二服。紅丸子。消食瘧。胡椒 (一兩),阿魏(一錢醋化),莪朮,三稜(醋煮一伏時各二兩),青皮 (炒三兩)。右為末,另用陳倉米末,同阿魏醋煮糊丸,梧子大,炒土硃為衣,每服七十丸,薑湯下。二陳湯,見中風類。草果飲子。

Model sinh:

Dùng Nhị trần thang gồm ba vị Bạch truật, Thạch cao để loại bỏ tà khí. Lục hòa thang: Nhân sâm, Tri mẫu, Thảo quả, Bối mẫu, Ô mai, Bạch truật, Binh lang, Chai hu (mỗi vị 1 tiền (đơn vị cổ), trộn với rượu), Thường sơn (2 tiền (đơn vị cổ)). Các vị trên được nghiền thành bột, sau đó sắc với nước; thêm 3 lát gừng và 1 quả đào vào. Bài thuốc bí mật Quân tỳ hoàn dùng để điều trị bệnh sốt rét xuất hiện hàng ngày hoặc cách mỗi 10 ngày: Gừng vàng (3 tiền (đơn vị cổ)), Bạch truật (1 lượng ½), Nhân sâm, Binh lang, Thảo quả, E chi (xào với giấm), Hòa bổ (mỗi vị nửa lượng), Hoàng khuẩn, Bán hạ, Thanh bì (mỗi vị 1 lượng), Cam thảo (3 tiền (đơn vị cổ)). Tất cả các vị trên được nghiền thành bột, sau đó làm thành viên to bằng hạt vông, mỗi lần uống 60 viên, kèm theo nước sắc Bạch truật, uống 2 lần mỗi ngày. Viên đỏ dùng để giúp tiêu hóa và chữa bệnh sốt rét: Tiêu (1 lượng), A phiếm (1 tiền (đơn vị cổ), hòa tan trong giấm), E chi, Tam lăng (nấu với giấm, mỗi vị 2 lượng), Thanh bì (rang 3 lượng). Tất cả các vị trên được nghiền thành bột, sau đó trộn với bột gạo lứt đã được rang chín, cùng với A phiếm và giấm để làm thành viên to bằng hạt vông; bọc bên ngoài bằng một lớp chất màu đỏ, mỗi lần uống 70 viên, kèm theo nước gừng. Nhị trần thang có thể xem thêm ở mục về trúng phong. Thảo quả đồ uống.

## Đan_Khê_tâm_pháp__p40 — trang 40, phần 0

Nguồn:

末，入白麵四錢，滴水和為指尖大捻作餅子，陰乾，食前漿水磨化服之，大便黑色為妙。蘇感丸。以蘇合香丸與感應丸二藥和勻，如粟米大，每五丸淡薑湯空心下。宣明玄青膏。黃連，黃柏，大黃，甘遂，芫花（醋拌炒），大戟（各半兩），丑頭末（二兩），輕粉（二錢），青黛（一兩）。右為末，水丸，小豆大，初服十丸，每服加十丸，日三，以快利為度。保命集四物湯。本方內加槐花，黃連，御米殼等。薑附湯。理中湯（並見中寒類）。五苓散（見中暑類）。漿水散。半夏（一兩湯洗），附子（半兩炮），乾薑（一作乾生薑），桂，甘草（炙各五錢），良薑（二錢半）。右為細末，每服三五錢，漿水二盞，煎至半盞，和滓，熱服。升陽益脾湯。

Model sinh:

Cuối cùng, cho bốn tiền (đơn vị cổ) bột mì trắng vào, thêm một chút nước, nghiền chúng thành hình những viên nhỏ bằng kích thước đầu ngón tay, để khô trong bóng tối. Trước khi ăn, hãy ngâm những viên này trong nước rồi nghiền nhuyễn và uống. Nếu phân có màu đen thì rất tốt. Viên Súc Cảm: Trộn đều hai loại thuốc là viên Súc Hợp Hương và viên Cảm Ứng, tạo thành những viên có kích thước bằng hạt ngô; mỗi lần uống năm viên, dùng nước can khương loãng để uống khi bụng đói. Bột Xuân Minh Huyền Thanh: Gồm Hoàng liên, Hoàng bá, Đại hoàng, Gan suối, Dương hoa (trộn giấm rồi xào), Đại kích (mỗi loại nửa lạng), Chǒu đầu mài nhỏ (hai lạng), Khinh phấn (bốn tiền), Thanh đậu (một lạng). Nghiền những nguyên liệu trên thành bột mịn, vo thành những viên nhỏ bằng kích thước hạt đậu nhỏ; lần đầu tiên uống mười viên, mỗi lần sau tăng thêm mười viên, uống ba lần mỗi ngày, uống đến khi đi tiêu thông thoát là được. Tứ vật thang Bảo Mệnh Tập: Công thức này bổ sung thêm Hoa hoàng đàn, Hoàng liên, vỏ gạo ngựa v.v. Thang Gừng Phụ: Lý trung thang (xem thêm mục về bệnh do lạnh). Ngũ lĩnh tán (xem thêm mục về bệnh do nóng). Bán hạ tán: Bán hạ (một lạng, rửa sạch với nước), Phụ tử (nửa lạng, sao chín), Can khương (có thể dùng Can khương sống khô), Quế, Cam thảo (mỗi loại năm tiền, sao chín), Liang khương (hai tiền rưỡi). Nghiền những nguyên liệu trên thành bột mịn, mỗi lần uống ba đến năm tiền, dùng hai chén nước, đun sôi còn lại nửa chén, trộn đều với bã, uống khi còn nóng. Thang Thăng Dương Tích Tỳ.

## Đan_Khê_tâm_pháp__p51 — trang 51, phần 0

Nguồn:

入鹽少許煎，空心服。神秘湯。治上氣喘急不得臥。陳皮，桔梗，紫蘇，五味，人參（等分）。每服四錢用水煎，食後服。四磨湯。治七情鬱結，上氣喘急。人參，檳榔，沉香，台烏。右四味，各濃磨，水取七分盞，煎三五沸，溫服。三拗湯。治感冒風邪鼻塞聲重，語音不出，咳嗽喘急。生甘草，麻黄（不去節），杏仁（不去皮尖等分）。右服五錢，水一鍾半，薑五片，煎服。小青龍湯。治水氣發喘尤捷。麻黄，芍藥，甘草（炙），肉桂，細辛，乾薑（炮各三兩），半夏（炮七次三兩），半夏，五味（二兩）。右咀，每三錢，煎七分，食後服。導痰湯，千緡湯（並見痰類）。華蓋散。治感寒而嗽，胸滿聲重。

Model sinh:

Cho một ít muối vào, sắc với nước, uống khi bụng trống. Đây là một loại thuốc bí ẩn, dùng để điều trị tình trạng thở gấp, khó nằm xuống được. Nguyên liệu gồm: vỏ quýt già, Cát cánh, Tử thảo, Ngũ vị tử, Nhân sâm (đều chia đều). Mỗi lần uống dùng bốn tiền (đơn vị cổ), sắc với nước, uống sau bữa ăn. Đây là loại thuốc dùng để điều trị tình trạng ứ đọng tâm trạng, thở gấp. Nguyên liệu gồm: Nhân sâm, Bàng lang, Trầm hương, Đài ô. Bốn nguyên liệu trên, mỗi loại đều được xay nhuyễn, lấy bảy phần nước, sắc cho đến khi sôi ba đến năm lần, sau đó uống ấm. Đây là loại thuốc dùng để điều trị cảm lạnh, nghẹt mũi, giọng nói khàn, ho và thở gấp. Nguyên liệu gồm: Cam thảo tươi, Ma hoàng (không bỏ gốc), Hạnh nhân (không bỏ vỏ và đầu, đều chia đều). Mỗi lần uống dùng năm tiền, dùng một chén rưỡi nước, cùng năm lát Can khương, sắc rồi uống. Đây là loại thuốc rất hiệu quả trong việc điều trị tình trạng thở gấp do dư thừa nước trong cơ thể. Nguyên liệu gồm: Ma hoàng, Thược dược, Cam thảo (rang), Quế, Tế tinh, Can khương (nướng), Bán hạ (nướng bảy lần, mỗi lần ba lượng), Bán hạ, Ngũ vị tử (hai lượng). Mỗi lần uống dùng ba tiền, sắc với bảy phần nước, uống sau bữa ăn. Đây là các loại thuốc dùng để điều trị đàm, cũng có thể xem thêm thông tin về các loại đàm khác. Hoa Gai Tán. Dùng để điều trị tình trạng ho do cảm lạnh, cảm thấy đầy ngực và giọng nói khàn.

## Đan_Khê_tâm_pháp__p57 — trang 57, phần 0

Nguồn:

生地,熟地,黄耆,人参,白朮,赤苓,茯苓(各半錢),天門冬,麥門冬,赤芍,知母,黃柏(炒),五味子,白芍,柴胡,地骨皮,甘草,陳皮(各二錢),蓮心(半錢)。右以水煎生薑三片,棗一枚,食後服。驚悸加茯神,遠志,柏子仁,酸棗仁,淋濁加萆薢,台烏藥,豬苓,澤瀉,便澀加木通,石葦,萹蓄,遺精加龍骨,牡蠣,蓮鬚,連子,燥熱加滑石,石膏,青蒿,鱉甲,盜汗加浮麥子,炒牡蠣,黃耆,麻黃根。太平丸。治勞症欸嗽,日久肺痿,肺壅,並宜噙服。天門冬,麥門冬,知母,貝母,款冬花,杏仁(各二錢),當歸,生地,黃連,阿膠(炮各一兩半),蒲黃,京墨,桔梗,薄荷(各一兩),北蜜(四兩),射香(少許一方有熟地)。

Model sinh:

Sinh địa, Thục địa, Hoàng qí, Nhân sâm, Bạch truật, Chí linh, Phục linh (mỗi loại nửa lạng), Mạch môn đông, Mạch môn đông, Bạch thược, Chí mẫu, Hoàng bá (rang), Ngũ vị tử, Bạch thược, Bạch hoa xà, Địa cốt bì, Cam thảo, Trần bì (mỗi loại hai lạng), Liên tâm (nửa lạng). Dùng ba lát Sinh khương và một quả đào sắc với nước, uống sau bữa ăn. Nếu có triệu chứng hoảng sợ, thêm Phục thần, Viễn chí, Bạch tử nhân, Tân đào nhân; nếu có tình trạng tiểu đục, thêm Bạch mộc thông, Đài ô dược, Chu lăng, Tỳ ma; nếu đi tiêu khó khăn, thêm Mộc thông, Thạch mộc, Bạch thược; nếu có tình trạng xuất tinh không tự chủ, thêm Long cốt, Hàu, Liên tu; nếu có tình trạng nóng trong người, thêm Hoạt thạch, Thạch cao, Khấu cầm, Giáp sò; nếu đổ mồ hôi quá nhiều, thêm Phù mạch tử, Hàu rang, Hoàng qí, Mã hoàng căn. Thuốc viên Thái Bình. Dùng để điều trị các chứng ho kéo dài, phổi yếu, tắc nghẽn phổi; cũng có thể ngậm uống. Mạch môn đông, Mạch môn đông, Chí mẫu, Bối mẫu, Hoa Quán đông, Hạnh nhân (mỗi loại hai lạng), Đương quy, Sinh địa, Hoàng liên, Á cao (chế biến mỗi loại một lượng bằng nửa lạng), Bồ hoàng, Kinh mực, Cúc hoa, Bạc hà (mỗi loại một lượng), Mật bắc (bốn lạng), Xạ hương (một lượng nhỏ; trong một công thức có Thục địa).

## Đan_Khê_tâm_pháp__p69 — trang 69, phần 0

Nguồn:

惡心，實非心經之病，皆在胃口上，宜用生薑，蓋能開胃豁痰也。附錄，惡心欲吐不吐，心中兀兀如人畏舟船，宜大半夏湯，或小半夏茯苓湯，或理中湯加半夏亦可，又胃中有熱惡心者，以二陳加生薑汁，炒黃連黃芩各一錢最妙。==附方。大半夏湯。半夏，陳皮，茯苓（各二錢半）。右㕮咀，水二盞，薑二錢半，煎八分，食後服。小半夏茯苓湯。半夏（五兩），茯苓（三兩）。右㕮咀，每服八錢，用水一盞半，煎至一盞，入生薑自然汁，投藥中更煎一兩沸熱服無時，或用生薑半斤同煎。理中湯（見中寒）。==欬逆三十一。欬逆有痰，氣虛，陰火，視其有餘不足治之，其詳在格致餘論，不足者，人參白朮湯下大補丸，有餘並有痰者吐之，人參蘆之類。

Model sinh:

Cảm thấy buồn nôn thực sự không phải là bệnh do tâm kinh gây ra, mà đều xuất phát từ vấn đề với dạ dày. Nên sử dụng Sinh khương, bởi vì nó có tác dụng kích thích tiêu hóa và giúp loại bỏ đàm. Phụ lục: Nếu cảm thấy buồn nôn nhưng không thể nôn ra được, và trong lòng cảm thấy bất an như thể sợ hãi khi đi thuyền, thì nên dùng Lý trung thang kết hợp với Bán hạ, hoặc Lý trung thang thêm Phục linh và Bán hạ cũng được. Đối với những trường hợp có nhiệt trong dạ dày và cảm thấy buồn nôn, việc sử dụng hỗn hợp hai loại Chén và Sinh khương, sau đó rang Hoàng liên và Hoàng cầm mỗi loại một tiền (đơn vị cổ) là rất hiệu quả. ==Phụ phương:  
Lý trung thang: Bán hạ, Chén bì, Phục linh (mỗi loại 2,5 tiền). Cho tất cả các nguyên liệu vào nồi, thêm 2 chén nước và 2,5 tiền Sinh khương, đun sôi rồi uống sau bữa ăn.  
Lý trung thang nhỏ: Bán hạ (5 lượng), Phục linh (3 lượng). Cho tất cả các nguyên liệu vào nồi, thêm 1,5 chén nước, đun sôi còn lại 1 chén, sau đó thêm nước cốt Sinh khương và tiếp tục đun sôi thêm một lần nữa trước khi uống. Cũng có thể sử dụng nửa cân Sinh khương để đun cùng các nguyên liệu khác.  
==Chứng buồn nôn và nôn mửa (mục 31): Trong trường hợp buồn nôn kèm theo đàm, khí hư hoặc âm hỏa, cần xem xét xem nguyên nhân là do dư thừa hay thiếu hụt gì để điều trị phù hợp. Chi tiết có thể tìm thấy trong “Luận về các nguyên nhân bệnh”. Đối với những trường hợp thiếu hụt, nên dùng Nhân sâm Bạch truật thang kết hợp với viên bổ dưỡng; đối với những trường hợp dư thừa và kèm theo đàm, nên cho người bệnh nôn ra. Các loại thuốc như Nhân sâm và Phục linh cũng rất hữu ích trong trường hợp này.

## Đan_Khê_tâm_pháp__p74 — trang 74, phần 0

Nguồn:

三因方白朮散,脈弦澀三因當歸白朮散,濟生方五苓加葛根湯。女勞疸, 因房事後為水濕所搏,故額黑身黃小腹滿急,小便不利,以大麥一撮,同活石石膏末各一錢煎服。黃汗者,因脾胃有熱,汗出入水澡浴所致,故汗出黃染衣而不渴,濟生方黃耆散,茵陳湯,又以苦丁香如豆大,深吸鼻中出黃水差。發黃脈沉細遲,四肢逆冷,身冷自汗不止,宜茵陳四逆湯。==附方。茵陳蒿湯。治濕熱發黃,身熱,鼻乾,汗出, 小便赤而不利。茵陳(六兩),梔子(十四箇),大黃(三兩)。右三味,每服一兩半,水煎服。梔子大黃湯。治酒疸。梔子(十五箇), 大黃(一兩),枳實(五枚),豉(一升)。水煎溫服。硝石礬石散。治女勞疸,身黃。硝石,礬石(各燒等分)。

Model sinh:

Ba nguyên phương Bạch truật tán, mạch hẹp và khô; Ba nguyên Đương quy Bạch truật tán, phương Cứu sinh Ngũ linh gia Cát căn thang. Bệnh vàng da ở phụ nữ do quan hệ tình dục sau đó bị thấp nhiệt xâm nhập, gây ra hiện tượng trán đen, cơ thể vàng, bụng dưới đầy và đau nhức, tiểu tiện khó khăn; nên dùng một nắm lúa mì lớn, kết hợp với một tiền (đơn vị cổ) bột Hoạt thạch và một tiền (đơn vị cổ) bột Thạch cao, sắc với nước uống. Người bị đổ mồ hôi màu vàng do nhiệt trong tỳ vị và do tắm rửa bằng nước; mồ hôi đổ ra có màu vàng làm ố vàng quần áo nhưng không khát nước; nên dùng phương Cứu sinh Hoàng kỳ tán, Thảo mộc thang; ngoài ra, có thể dùng quả Hương đinh hương to bằng hạt đậu, hít sâu vào mũi để giúp đổ mồ hôi màu vàng. Trường hợp da vàng, mạch yếu, chậm, tứ chi lạnh, cơ thể lạnh và đổ mồ hôi không ngừng, nên dùng Thảo mộc Tứ nghịch thang. == Phụ phương: Thảo mộc Hao thang. Dùng để trị thấp nhiệt gây vàng da, cơ thể nóng, mũi khô, đổ mồ hôi, tiểu tiện đỏ và khó khăn. Nguyên liệu: Thảo mộc (sáu lạng), Quả Bưởi (mười bốn quả), Đại hoàng (ba lạng). Mỗi lần uống một lạng rưỡi, sắc với nước uống. Quả Bưởi Đại hoàng thang. Dùng để trị bệnh vàng da do uống rượu. Nguyên liệu: Quả Bưởi (mười lăm quả), Đại hoàng (một lạng), Chỉ thực (năm quả), Đậu phụ (một thăng). Sắc với nước ấm uống. Nitre Canxi thạch tán. Dùng để trị bệnh vàng da ở phụ nữ, cơ thể vàng. Nguyên liệu: Nitre, Canxi thạch (mỗi loại đều được đốt cháy và phân thành các phần bằng nhau).

## Đan_Khê_tâm_pháp__p85 — trang 85, phần 0

Nguồn:

樗根白皮（一兩半）。右為末，糊丸，每服三十丸。附錄，遺精得之有四，有用心過度，心不攝腎以致失精者，有因思色慾不遂，精乃失位輪精而出者，有慾太過滑泄不禁者，有年高氣盛，久無色欲精氣滿泄者，然其狀不一，或小便後出多不可禁者，或不小便而自出，或莖中出而癢痛，常如小便者，並宜先服辰砂妙香散，或威喜丸，或分清飲，別以綿裹龍骨同煎，又或分清飲半貼，加五倍子，牡蠣粉，白茯苓，五味子各半錢煎服。夢遺俗謂之夜夢鬼交，宜溫膽湯去竹茹，加人參，遠志，連肉，酸棗仁，炒茯神各半錢。==附方。妙香散（見溺血類）。威喜丸。黃蠟（四兩），白茯苓（去皮四兩作塊用，豬苓一分，同於磁器內煮二十沸，取出日乾，不用豬苓）。

Model sinh:

Rễ cây Chu, vỏ trắng (một lạng rưỡi). Nghiền thành bột, làm thành viên, mỗi lần uống ba mươi viên. Phụ lục: Có bốn nguyên nhân gây tình trạng xuất tinh không tự chủ: Thứ nhất, do tâm quá vọng động, khiến tâm không kiểm soát được thận, dẫn đến xuất tinh; thứ hai, do ham muốn tình dục không được thỏa mãn, khiến tinh dịch rơi ra ngoài; thứ ba, do ham muốn quá mức, dẫn đến xuất tinh không thể kiềm chế; thứ tư, do tuổi tác cao, khí huyết dồi dào, lâu ngày không có ham muốn tình dục nhưng tinh khí vẫn bị tiết ra. Tuy nhiên, các triệu chứng có thể khác nhau: Có trường hợp xuất tinh nhiều sau khi đi tiểu và không thể kiềm chế được; có trường hợp xuất tinh mà không đi tiểu; có trường hợp xuất tinh từ trong thân cây kèm theo cảm giác ngứa đau, giống như khi đi tiểu. Trong những trường hợp này, nên uống trước thuốc Chen Sha Miao Xiang San, hoặc Wei Xi Wan, hoặc Fen Qing Yin; đồng thời có thể dùng bông bọc xương rồng để sắc chung với các vị thuốc khác; hoặc chỉ sử dụng nửa liều Fen Qing Yin, thêm nửa tiền đậu quý, bột hàu, Phục linh trắng, Ngũ vị tử để sắc uống. Việc xuất tinh trong giấc mơ thường được coi là “giao hợp với ma quỷ trong mơ”, nên dùng thuốc Wen Dan Tang, loại bỏ bã tre, thêm Nhân sâm, Yuan Zhi, Liên Nhục, Hạt Táo Chua, Sao Phục Linh, mỗi vị nửa tiền. == Phụ phương: Miao Xiang San (xem mục về xuất huyết). Wei Xi Wan. Sáp vàng (bốn lạng), Phục linh trắng (bỏ vỏ, cắt thành khối, dùng bốn lạng; thêm một phần của Phục linh heo, đun chung trong đồ sành khoảng hai mươi lần, sau đó lấy ra phơi khô; không cần dùng Phục linh heo).

## Đan_Khê_tâm_pháp__p91 — trang 91, phần 0

Nguồn:

續斷,蛇床(微炒各一兩),兩頭尖(二錢半)。右為末,糊丸,每服三十丸,淡鹽湯下。瑣陽丸。龜板(炙),知母(酒炒),黃柏(酒炒各一兩),虎骨(炙),牛膝(酒浸),杜仲(薑炒),瑣陽(酒浸五錢),破故紙,續斷(酒浸各二錢半),當歸,地黃 (各三錢)。右為末,酒糊丸,梧子大,服五十丸。諸補命門藥須入血藥,則能補精,陽生陰長故也,陽藥若多則散火。補心丸。硃砂(二錢五分),瓜蔞(五錢),黃連(三錢),歸身尾(三錢五分)。右為末,豬心血為丸。又方,寧心益智。人參,茯苓,茯神,牡蠣,酸棗仁,遠志,益智(各半兩),辰砂(二錢半)。右為末,棗肉丸。大補丸。降陰火,補腎水。

Model sinh:

Nhân sâm, Thảo dược rắn (mỗi loại đều được xào nhẹ 1 lạng), hai đầu nhọn (2,5 tiền (đơn vị cổ)). Các nguyên liệu trên được nghiền thành bột, sau đó làm thành viên; mỗi lần uống 30 viên, uống với nước muối loãng. Viên Bảo Dương. Vỏ rùa (được nướng chín), Tri mẫu (được xào với rượu), Hoàng bá (mỗi loại đều được xào với rượu 1 lạng), Xương hổ (được nướng chín), Gối cừu (ngâm trong rượu), Đỗ trọng (được xào với gừng), Bảo Dương (ngâm trong rượu 5 tiền (đơn vị cổ)), Pò cốt, Nhân sâm, Đương quy, Địa hoàng (mỗi loại 3 tiền (đơn vị cổ)). Các nguyên liệu trên được nghiền thành bột, sau đó trộn với rượu và làm thành viên kích thước bằng hạt vút; mỗi lần uống 50 viên. Tất cả các loại thuốc bổ dưỡng cho cửa mệnh đều cần phải kết hợp với các loại thuốc có tác dụng vào máu thì mới có thể bổ sung tinh khí; bởi vì dương sinh ra âm và âm phát triển nhờ dương. Nếu sử dụng quá nhiều thuốc dương thì sẽ gây ra tình trạng tán phát hỏa. Viên Bổ Tâm. Hồng phấn (2,5 tiền (đơn vị cổ)), Quả bí đao (5 tiền (đơn vị cổ)), Hoàng liên (3 tiền (đơn vị cổ)), Đuôi Nhân sâm (3,5 tiền (đơn vị cổ)). Các nguyên liệu trên được nghiền thành bột, sau đó trộn với máu tim heo và làm thành viên. Một công thức khác dùng để an thần và tăng trí tuệ: Nhân sâm, Phục linh, Phục thần, Sò điệp, Hạt táo chua, Viễn chí, Chỉ nhược (mỗi loại nửa lạng), Hồng phấn (2,5 tiền (đơn vị cổ)). Các nguyên liệu trên được nghiền thành bột, sau đó làm thành viên từ hạt táo. Viên Bổ Đại. Công dụng của viên này là giảm bớt hỏa âm và bổ sung nước thận.

## Đan_Khê_tâm_pháp__p102 — trang 102, phần 0

Nguồn:

濕以仙朮，白朮，防己，川芎為主，或六物附子湯，或當歸拈痛湯。腳氣氣鬱甚者，舟車丸，除濕丹；有飲者 ，東垣開結導飲丸；腳氣解表用麻黃，左經湯等藥；隨經選用，有兼痰氣寒濕者， 五積散加木瓜。若雙解以大黃左經湯，東垣羌活導滯湯，若理血以八味丸，或四物 加羌活，天麻；又或四物加黃柏，南星或健步丸。若疏風養血用獨活寄生湯最效。 ==附方。六物附子湯。附子，桂，防己（各四錢），甘草（炙二錢），白朮，茯苓（各三錢）。右㕮咀，每服半兩，入薑煎。當歸拈痛湯。

Model sinh:

Dùng đàm, Bạch truật, Phòng đãi, Xuyên khung làm chính, hoặc dùng Thang lục vật Phụ tử, hoặc Thang Đương quy Niêm đau. Đối với những trường hợp bệnh chân thối do đàm ẩm và khí uất nặng, có thể dùng Viên chu thuyền, Đan trừ ẩm; nếu người bệnh có thói quen uống rượu, có thể dùng Viên Đông Nguyên Khai kết Dẫn uống; để giải tỏa triệu chứng bệnh chân thối, có thể sử dụng Ma hoàng, Thang Tả kinh v.v.; tùy theo tình trạng cụ thể mà lựa chọn phương thuốc phù hợp. Nếu có đồng thời các triệu chứng đàm ẩm và khí lạnh, có thể dùng Bát tích tán thêm Mộc qua. Nếu muốn giải quyết cả hai vấn đề trên, có thể dùng Thang Đại hoàng Tả kinh, Thang Đông Nguyên Qiang hoạt Dẫn trì; nếu cần điều hòa máu, có thể dùng Viên Bát vị, hoặc Tứ vật thêm Qiang hoạt, Thiên ma; hoặc Tứ vật thêm Hoàng bá, Nam tinh, hoặc Viên Kiện bộ. Nếu muốn thông gió và dưỡng huyết, việc sử dụng Thang Độc hoạt Ký sinh sẽ rất hiệu quả. ==Phụ phương. Thang lục vật Phụ tử: Phụ tử, Quế, Phòng đãi (mỗi loại 4 tiền), Cam thảo (rang chín 2 tiền), Bạch truật, Phục linh (mỗi loại 3 tiền). Nghiền nhỏ, mỗi lần uống nửa lượng, cho vào gừng và sắc lấy nước uống. Thang Đương quy Niêm đau.

## Đan_Khê_tâm_pháp__p107 — trang 107, phần 0

Nguồn:

夏（二兩半），白茯苓，厚朴（各一兩半），茯神，紫蘇（各一兩），遠志（炒），甘草（炙半兩）。右每服四錢，生薑五片，石菖蒲一寸，棗一枚，水煎服。硃砂安神丸。硃砂（五錢水飛過另研），黃連（酒洗六錢），甘草（炙二錢半），生地（一錢半），當歸（二錢半）。右四味為末，蒸餅丸如黍米大，硃砂為衣，服二十丸或五十丸津下。 定志丸（見健忘類）。==健忘六十二。健忘精神短少者多，亦有痰者。戴云，健忘者為事有始無終，言談不知首尾，此以為病之名，非比生成之愚頑不知人事者。

Model sinh:

Hạ (2 lạng rưỡi), Phục linh trắng, Hòa bộc (mỗi loại 1 lạng rưỡi), Phục thần, Tử tô (mỗi loại 1 lạng), Viễn chí (rang), Cam thảo (nướng ½ lạng). Mỗi lần uống dùng 4 tiền (đơn vị cổ), 5 lát Sinh khương, 1 inch Thạch tảo, 1 quả Đào, sắc với nước để uống. Viên An thần nhân thạch. Nhân thạch (5 tiền, cho vào nước sắc rồi nghiền riêng), Hoàng liên (rửa với rượu, 6 tiền), Cam thảo (nướng 2 lạng rưỡi), Sinh địa (1 lạng rưỡi), Đương quy (2 lạng rưỡi). Trộn 4 loại trên nghiền thành bột, ép thành viên to bằng hạt kê, phủ nhân thạch bên ngoài, uống 20 hoặc 50 viên, nuốt với nước. Viên Định chí (xem mục Quên lãng). == Quên lãng số 62. Người bị quên lãng thường có tinh thần yếu ớt, và cũng có trường hợp do đàm gây ra. Theo Đại Vân, người bị quên lãng thường bắt đầu công việc nhưng không hoàn thành, nói chuyện không biết đầu cuối; đây là tên gọi của một căn bệnh, không giống như những người bẩm sinh ngu dốt, không hiểu biết gì về con người và thế giới xung quanh.

## Đan_Khê_tâm_pháp__p118 — trang 118, phần 0

Nguồn:

下之，草豆蔻丸多治氣餒弱人心痛妙。==附方。草豆蔻丸。治客寒犯胃痛者宜此丸，熱亦可服止可一二服。草豆蔻（一錢四分麵裹煨去皮），益智，橘皮，殭蚕，人参，吳茱萸（湯洗去苦），黃耆（各八分），生甘草（三分），炙甘草（三分），歸身，青皮（各六分），神麯（炒），薑黃（各四分），澤瀉（一錢小便數者減半），桃仁（七箇去皮尖另研），麥芽（炒一錢五分），柴胡（四分詳脇下加減用），半夏（洗一錢）。右除桃仁另研，餘為末，浸蒸餅丸，如梧子大，服三十丸，白湯下食遠旋斟酌多少用之。丁香止痛散。治心氣痛不可忍。良薑（五兩），茴香（炒），甘草（各一兩半），丁香（半兩）。右為末，每服二錢，沸湯點服。失笑散。

Model sinh:

Dùng thuốc này, Viên Thảo đậu khấu rất hiệu quả trong việc điều trị tình trạng khí hàn xâm nhập dạ dày gây đau tim. == Phụ phương: Viên Thảo đậu khấu. Đây là loại viên thuốc thích hợp để điều trị chứng đau tim do lạnh xâm nhập; ngay cả trong trường hợp nhiệt cũng có thể sử dụng, chỉ cần uống 1–2 viên là đủ. Nguyên liệu: Thảo đậu khấu (nghiền thành bột, bọc bột mì và hầm chín sau đó bóc vỏ), Nhân sâm, Ngô thù du (rửa sạch để loại bỏ vị đắng), Hoàng kỳ (mỗi loại 8 phần), Cam thảo sống (3 phần), Cam thảo sao (3 phần), Quế, Vỏ cam (mỗi loại 6 phần), Đào nhân (bóc vỏ và nghiền riêng), Mạch nha rang (1 lạng 5 phần), Bạch chỉ, Bán hạ (rửa sạch, mỗi loại 1 lạng). Ngoại trừ Đào nhân được nghiền riêng, các nguyên liệu còn lại đều được nghiền thành bột, sau đó trộn đều và ép thành viên nhỏ cỡ hạt vông; uống 30 viên, cho vào nước sôi để uống. Có thể điều chỉnh lượng thuốc tùy theo tình trạng sức khỏe. Bột Đinh hương giúp giảm đau. Được sử dụng để điều trị chứng đau tim dữ dội không thể chịu đựng được. Nguyên liệu: Gừng tươi (5 lượng), Hồi tử rang, Cam thảo (mỗi loại 1 lượng rưỡi), Đinh hương (nửa lượng). Trộn các nguyên liệu trên thành bột, mỗi lần uống 2 lượng, hòa với nước sôi để uống. Bột Thất tiếu giúp giảm đau.

## Đan_Khê_tâm_pháp__p124 — trang 124, phần 0

Nguồn:

為末,酒糊丸,桐子大,空心鹽湯下七十丸。治小腸氣及木腎偏墜。黑牽牛一斤,用豬尿胞裝滿,以線縛定口子,好酒米醋各一碗,於砂鍋內煮乾為度 ,取出黑牽牛用青紅娘子各十九箇於鐵鍋內炒燥去青紅娘子,將牽牛碾取頭末四兩 ,另入豬芩,澤瀉細末各二兩,醋糊丸,如梧桐子大,每服三十丸,空心鹽酒送下 ,不可多服,多服令人頭眩,如頭眩可服黑錫丹。腎囊濕瘡。蜜陀僧,乾薑,滑石。右為末,擦上。又方,先用吳茱萸煎湯洗。吳茱萸(半兩),寒水石(三錢),黃柏(二錢),樟腦(半兩),蛇床子(半兩 ),輕粉(十盏),白礬(三錢),硫黃(二錢),檳榔(三錢),白芷(三錢)。右為末,麻油調擦。又方,治腎上風濕瘡及兩腿。

Model sinh:

Nghiền thành bột, trộn với rượu thành viên, có kích thước bằng hạt cây đa, uống 70 viên khi bụng trống, kèm theo nước muối. Đây là phương thuốc dùng để điều trị tình trạng khí ở ruột non và thận bị lệch vị trí. Dùng 500g cây Đen Kéo Bò, nhồi đầy bằng nước tiểu heo, buộc chặt miệng bằng dây, sau đó cho một bát rượu và một bát giấm vào nồi cát, đun sấy khô. Lấy cây Đen Kéo Bò ra, cho 19 quả Xanh Đỏ Nương Tử vào nồi sắt, xào khô rồi loại bỏ Xanh Đỏ Nương Tử, nghiền cây Đen Kéo Bò lấy phần bột mịn, sau đó trộn thêm 100g Cam Khương và 100g Tỳ Thảo đã nghiền nhỏ, trộn đều với giấm thành viên, có kích thước bằng hạt cây đa. Mỗi lần uống 30 viên, uống khi bụng trống kèm theo nước muối và rượu; không được uống quá nhiều vì có thể gây chóng mặt. Nếu bị chóng mặt, có thể uống thuốc Hắc Tín Đan. Đối với các vết loét ẩm ướt ở thận, dùng Mật Đà Sưng, Can Khương và Thạch Cao, nghiền thành bột rồi bôi lên vùng bị tổn thương. Còn có một phương pháp khác: trước tiên dùng Ngô thù du đun lấy nước để rửa vùng bị bệnh. Ngô thù du (nửa lạng), Thạch Hàn Thủy (3 tiền (đơn vị cổ)), Hoàng bá (2 tiền (đơn vị cổ)), Cam Phong (nửa lạng), Xà Chàng Tử (nửa lạng), Khinh Phấn (10 chén), Bạch Lan (3 tiền (đơn vị cổ)), Lưu Huỳnh (2 tiền (đơn vị cổ)), Bàng Lang (3 tiền (đơn vị cổ)), Bạch Chỉ (3 tiền (đơn vị cổ)). Nghiền tất cả các nguyên liệu trên thành bột, trộn với dầu mè rồi bôi lên vùng bị bệnh. Một phương pháp khác nữa dùng để điều trị các vết loét ẩm ướt ở thận và hai chân.

## Đan_Khê_tâm_pháp__p135 — trang 135, phần 0

Nguồn:

在上多服通聖散,在下多須用下;腳腫出血分濕熱用藥。入方,瘡有三種。膿泡瘡治熱為主。黃芩,黃連,大黃(各二錢),蛇床,寒水石(三兩),黃丹(半錢),白礬(一錢),輕粉,白芷,無名異(少許炒),木香(少許痛者用)。右為末,油調傅。沙瘡。蕪荑(二錢),剪草(二錢),蛇床,白礬(枯),吳茱萸,黃柏(各一錢),蒼朮,厚朴,雄黃(各五分),寒水石(二錢),輕粉(十帖)。右為末,油調傅。疥瘡藥。春天發瘡疥,開鬱為主,不宜抓破傅。白礬(二錢),吳茱萸(二錢),樟腦(半錢),輕粉(十盞),寒水石(二錢半),蛇床子(三錢),黄柏,大黄,硫黄(各一钱),槟榔(一箇)。又方。

Model sinh:

Nên sử dụng nhiều hơn bài thuốc Thông Thánh Tán ở phía trên cơ thể, còn ở phía dưới thì cần phải dùng những phương pháp khác; đối với tình trạng chân sưng và chảy máu do thấp nhiệt, cần sử dụng phù hợp các loại thuốc tương ứng. Trong bài thuốc này, có ba loại mụn khác nhau: Mụn mủ thường được điều trị chủ yếu bằng các vị thuốc giúp giải nhiệt. Các thành phần bao gồm Hoàng cầm, Hoàng liên, Đại hoàng (mỗi vị 2 tiền (đơn vị cổ)), Xà chiết, Hàn thủy thạch (3 lạng (đơn vị cổ)), Hoàng đan (nửa tiền (đơn vị cổ)), Bạch long (1 tiền (đơn vị cổ)), Khinh phấn, Bạch chỉ, Vô danh dị (một ít, sao chín), Mộc hương (dùng cho những trường hợp đau nhức). Các thành phần trên được nghiền thành bột, sau đó trộn với dầu để bôi ngoài da. Đối với loại mụn cát, các thành phần bao gồm Diệp hạch (2 tiền (đơn vị cổ)), Tiên thảo (2 tiền (đơn vị cổ)), Xà chiết, Bạch long (loại đã khô), Ngô thù du, Hoàng bá (mỗi vị 1 tiền (đơn vị cổ)), Thảo quế, Hòa bổ, Hùng hoàng (mỗi vị 5 phần), Hàn thủy thạch (2 tiền (đơn vị cổ)), Khinh phấn (10 liều). Các thành phần trên cũng được nghiền thành bột, sau đó trộn với dầu để bôi ngoài da. Đối với bệnh ghẻ, vào mùa xuân thường xuất hiện các loại ghẻ, việc làm vỡ vết thương là không nên; các thành phần bao gồm Bạch long (2 tiền (đơn vị cổ)), Ngô thù du (2 tiền (đơn vị cổ)), Camphor (nửa tiền (đơn vị cổ)), Khinh phấn (10 chén), Hàn thủy thạch (2 tiền rưỡi (đơn vị cổ)), Xà chiết tử (3 tiền (đơn vị cổ)), Hoàng bá, Đại hoàng, Lưu huỳnh (mỗi vị 1 tiền (đơn vị cổ)), Bính lang (1 quả). Còn có một bài thuốc khác nữa.

## Đan_Khê_tâm_pháp__p140 — trang 140, phần 0

Nguồn:

消矣。玉燭散。治瘰癧，和血通經，服之自消，日進一服，七八日取效（方見婦人類）。東垣升陽調經湯。治瘰癧遶遶或至頰車，此皆出足陽明胃經中，未若瘡深遠隱曲肉底是足少陰腎經中來，乃戊脾傳於癸腎，是夫傳與妻，俱作塊子堅硬大小不等，並皆治之，或作丸亦可。升麻（八錢），葛根，龍膽草（酒製），酒芩，莪术（酒洗炒），三稜（酒炒），甘草（炙），黃連（酒洗），連翹，桔梗（已上各五錢），生黃芩（四錢），歸梢，芍藥（各三錢），黃柏（酒炒二錢），知母（酒洗一两）。

Model sinh:

Đã tan biến hết. Ngọn nến ngọc cũng tàn đi. Đây là bài thuốc chữa các khối u ở cổ, giúp hòa hợp máu và thông kinh mạch; uống vào sẽ tự động tan biến. Nên uống mỗi ngày một liều, sau bảy tám ngày sẽ thấy hiệu quả (xem thêm phần dành cho phụ nữ). Đông Viên Thăng Dương Điều Kinh Thang: Được dùng để chữa các khối u ở cổ lan rộng ra vùng má hoặc cổ; những trường hợp này thường xuất phát từ kinh Dương Minh của dạ dày. Tuy nhiên, nếu khối u ẩn sâu dưới lớp da, có nguồn gốc từ kinh Thận Thiểu Dương, thì bệnh sẽ lây từ tạng Tỳ sang tạng Thận. Khi bệnh này xảy ra ở cả vợ lẫn chồng, các khối u sẽ hình thành, có kích thước lớn nhỏ khác nhau và đều rất cứng. Có thể chế thành viên để sử dụng. Các thành phần bao gồm: Thăng ma (tám tiền (đơn vị cổ)), Cây kudzu, Cỏ long đảm (được chế biến với rượu), Hoàng cầm, Củ Curcuma zedoaria (rửa và xào với rượu), Tam diện (xào với rượu), Cam thảo (nướng), Hoàng liên (rửa với rượu), Liên kiều, Quế căn (mỗi loại năm tiền), Hoàng cầm sống (bốn tiền), Quy tử, Thược dược (mỗi loại ba tiền), Hoàng bá (xào với rượu hai tiền), Tri mẫu (rửa với rượu một lượng).

## Đan_Khê_tâm_pháp__p151 — trang 151, phần 0

Nguồn:

紫瘡,肌肉光紫,與夫疳勞,渴瀉,面稿,色夭,骨露,齒張,肚硬不食者,皆危篤矣,凡此等類盧扁復生難施其巧。==附方。集聖丸。治小兒疳通用,蘆薈,五露脂,好夜明(砂焙),砂仁,陳皮,青皮,莪朮(煨),木香,使君子(煨各二錢),黃連,蝦幕(日乾炙焦各三分)。右為末,用雄豬膽二枚取汁和藥入糕糊丸,麻子大,每服十五丸,米飲送下。大蘆薈丸。治諸疳。蘆薈,蕪荑,木香,青黛,檳榔,黃連(炒二錢半),蟬殼(二十四枚),黃連(半兩),麝香(少許)。右為末,豬膽汁二枚,取汁浸糕為丸,麻子大,每服二十丸,米飲下。褐丸子。治疳腫服。

Model sinh:

Bệnh phát ban màu tím, cơ bắp có màu tím nhạt; kết hợp với các triệu chứng như suy dinh dưỡng ở trẻ em, khát nước, tiêu chảy, da mặt nhợt nhạt, xương lộ ra ngoài, răng mở to, bụng cứng và không thể ăn uống được, tất cả đều là những trường hợp nguy kịch. Đối với những trường hợp này, việc sử dụng phương pháp Lu Bian để cứu chữa sẽ rất khó khăn. == Phương thuốc bổ trợ: Viên Jisheng. Dùng để điều trị các loại suy dinh dưỡng ở trẻ em. Nguyên liệu gồm: cỏ Lu Hui, chất béo từ năm loại cây, hạt Haoye Ming (nghiền thành bột sau khi được rang), hạt Sharen, vỏ quýt già, vỏ quýt non, cây E Zhu (nướng chín), cây Muxiang, cây Shijunzi (mỗi loại nghiền thành bột 2 lạng (đơn vị cổ)), Hoàng liên, vỏ tôm (phơi khô dưới nắng mặt trời rồi nướng cháy, mỗi loại 3 phần). Trộn tất cả các nguyên liệu trên thành bột, sau đó lấy dịch mật của 2 quả gan heo đực, trộn với hỗn hợp thuốc trên để làm thành viên có kích thước bằng hạt vừng. Mỗi lần uống nên dùng 15 viên, uống kèm với nước gạo. Viên Lu Hui lớn: Dùng để điều trị các loại suy dinh dưỡng. Nguyên liệu gồm: cỏ Lu Hui, cây Mu Xi, cây Muxiang, bột than chì xanh, quả Bàng long, Hoàng liên (rang chín 2,5 lạng), vỏ châu chấu (24 cái), Hoàng liên (nửa lạng), một lượng nhỏ xạ hương. Trộn tất cả các nguyên liệu trên thành bột, sau đó lấy dịch mật của 2 quả gan heo, trộn với hỗn hợp thuốc trên để làm thành viên có kích thước bằng hạt vừng. Mỗi lần uống nên dùng 20 viên, uống kèm với nước gạo. Viên màu nâu: Dùng để điều trị tình trạng sưng do suy dinh dưỡng.

## Đan_Khê_tâm_pháp__p163 — trang 163, phần 0

Nguồn:

浸炒黃），南星（四兩生），半夏（湯洗七次）。右為末，薑糊丸。寬中丸。治胸膈痞悶，停滯飲食。山楂（不拘多少蒸熟晒乾）。右為末，作丸服。溫清丸。治翻胃伐肝邪。乾薑（一兩），滑石，甘草（各二兩）。右為末丸服。大安丸。脾經消導之藥。山楂（二兩），神麯（炒），半夏，茯苓（各一兩），陳皮，蘿蔔子，連翹（各半兩），白朮（二兩）。右為末，粥糊丸服。右丹溪秘撰方，已散於各類甚多，如阿魏丸，保和丸，小胃丹，越鞠丸，大補丸，參朮飲，束胎丸，達生散等，及諸秘法不及一一重錄，姑舉此數方，以表其用藥之旨，大抵治法，以氣血痰為主，凡病血虛，四物，氣虛四君子，有痰二陳，酌量輕重加入主病引經之藥，一循活法不執專方，學者推此求之，則達其蹊徑矣。

Model sinh:

Dùng hoàng quế nghiền thành bột, Nam tinh (4 lạng sống), Bán hạ (rửa bằng nước sôi 7 lần), sau đó nghiền thành bột và làm thành viên với bột Can khương. Thuốc này dùng để điều trị tình trạng ngực và bụng chật chội, khó tiêu hóa. Dùng Sơn tra (không kể lượng, hấp chín rồi phơi khô), sau đó nghiền thành bột và làm thành viên. Thuốc này có tác dụng điều hòa khí huyết, trị chứng nôn mửa do tà khí trong gan gây ra. Dùng Can khương (1 lạng), Thạch cao, Cam thảo (mỗi loại 2 lạng), sau đó nghiền thành bột và làm thành viên. Thuốc này có tác dụng bảo vệ tỳ vị, thúc đẩy quá trình tiêu hóa. Dùng Sơn tra (2 lạng), Thần mễ (rang chín), Bán hạ, Phục linh (mỗi loại 1 lạng), Trần bì, Cà rốt, Liên kiều (mỗi loại nửa lạng), Bạch truật (2 lạng), sau đó nghiền thành bột và làm thành viên với cháo. Đây là các bài thuốc bí truyền của Đan Huy, đã được phân phối rộng rãi trong nhiều loại thuốc khác nhau, như Việt quất viên, Bảo Hòa viên, Tiểu Vị Đan, Việt Cúc viên, Đại Bổ viên, Tham Truật Dung, Thú Tử Viên, Đạt Sinh Tán, v.v. Do không thể ghi lại hết tất cả, chỉ xin nêu ra một vài ví dụ để thể hiện nguyên tắc sử dụng các loại dược liệu trong điều trị bệnh. Nhìn chung, các phương pháp điều trị này chủ yếu tập trung vào khí huyết và đàm; đối với các bệnh do huyết hư gây ra, có thể sử dụng bài “Tứ vật”, đối với bệnh do khí hư gây ra, có thể dùng bài “Tứ quân tử”; nếu có đàm, có thể sử dụng bài “Nhị Trần”. Cần căn cứ vào mức độ nặng nhẹ của bệnh để thêm các loại dược liệu phù hợp. Cần tuân theo nguyên tắc linh hoạt trong việc sử dụng thuốc, không nên cứng nhắc áp dụng một phương pháp duy nhất. Những người học y nên dựa vào những nguyên tắc này để tìm ra con đường đi đúng đắn trong việc điều trị bệnh.
