# FC Sale Team HCM — web app

App forecast doanh số theo quý cho team HCM (CVRM, WHC; kênh bệnh viện), thay cho file Excel dùng chung. Chạy trên GitHub Pages + Supabase.












## 5.1.0 (nhánh giao-dien-kinh) · Giao diện kính cho Dashboard, Tools, Admin
- Dashboard Overview: 1 khối navy với FC quý là số lớn, thanh %Ach, số còn thiếu / vượt, FC cả năm và 3 ô nhỏ (Act. QTD, FC đổi vs tuần trước, Nộp FC tuần) thay 4 ô bằng nhau. Số, cách tính và nơi bấm tới giữ nguyên.
- Tools trên điện thoại: 4 ô icon, không phải vuốt ngang. Admin: đầu trang có kỳ FC, ngày sales, account thiếu, phân bổ cần xem; bấm ô để tới đúng mục.
- Điện thoại: thanh tab nổi. Máy tính: menu trái nổi, nền có màu nhẹ.
- Bảng, ô nhập, chart vẫn nền trắng đặc. FC Input và Listing giữ bố cục cũ.
- Menu tài khoản → Giao diện kính: bật / tắt. Tắt là về giao diện 5.0, nhớ theo máy (`fcapp_kinh`).
- Sửa: 2 ô Overview tràn khỏi thẻ trên điện thoại; nhãn hạn nộp lệch trái và thanh %Ach co thành 1 chấm ở FC Input; câu "Mở FC quý sau" bị tách 3 cột.

## 5.0.8 (31/12/2026) · Dashboard → FC còn lại
- Tab mới sau Full Year (RFFM / admin): từng đơn FC còn phải ra trong tháng đang chạy: MR, Cus code, Cus name, SKU, Boxes, Value. Còn lại = FC tháng − sales đã lên, tự giảm khi nạp raw.
- Theo bộ lọc MR / Brand / Kênh, tách Bệnh viện / Phòng mạch, bấm tiêu đề cột để sắp xếp, có Copy bảng và Tải Excel. Không gồm New launch.

## 5.0.7 (31/12/2026) · Hàng trả đầu quý
- Nạp raw: dòng trả hàng (SL âm) có ngày hoá đơn 1–4 của tháng đầu quý trừ vào tháng cuối quý trước, khớp cách tính của Power BI. Từ ngày 5 trở đi giữ quý mới.
- Đơn vừa bán vừa trả trong cùng quý mới (cùng số đơn) thì giữ quý mới. Log nạp raw liệt kê các dòng đã chuyển.

## 5.0.6 (31/12/2026) · Full Year Performance: nguồn Actual
- Thẻ ghi rõ Actual lấy từ Power BI hay từ raw trên app (không gồm Firialta và Qlaira). Kỳ `YYYYFY-PB`, dòng `SRC` = 1 là raw. Nhập lại số Power BI thì tự về nguồn Power BI.

## 5.0.5 (31/12/2026) · Full Year Performance: Actual quý
- Trả lại ô Actual quý (bản 5.0.4 bỏ). Để trống thì app chốt Act. QTD trên app lúc lưu.
- Actual FY đổi mà Actual quý vẫn là số cũ thì không cho lưu, tránh phần còn thiếu bị sai.

## 5.0.4 (31/12/2026) · Full Year Performance: FC còn lại
- FC còn lại = FC quý − Act. QTD trên app, app tự chốt lúc nhập số Power BI. Trước đây trừ Actual quý của Power BI, số này gồm cả New launch và account chưa có MR nên phần còn thiếu bị cao hơn thực tế.
- Ô nhập số Power BI chỉ còn Target FY và Actual FY.

## 5.0.3 (31/12/2026) · Sửa bảng Roll-back của WHC
- Thưởng → Roll-back: các dòng `#QTD` (số bán quý trước do app lưu) bị đọc thành brand riêng và cộng nhầm vào target, làm %Ach quý trước và nửa năm thấp hơn thực tế. Nay chỉ còn các brand thật.
- Nhãn nguồn Act. quý trước (SFE / app lưu) xét theo từng MR.

## 5.0.2 (31/12/2026) · Nạp SFE theo từng team
- Tools → Target & Actual các quý (SFE): nạp lại 1 quý chỉ thay số của team có trong bảng dán. Trước đây dán số của 1 team sẽ xoá số cùng quý của team kia.
- Đã nạp target Q3 của WHC theo MR × brand (kỳ `2026Q3-RB`); actual Q3 của WHC lấy raw × ratio hiện tại (`#QTD`), chưa phải SFE.

## 5.0.1 (31/12/2026) · Target đứng trước Act. QTD
- Mọi bảng: sales các quý → Target → Act. QTD → FC → %Ach QTD → %Ach FC → … (thay cho Act. QTD → Target → FC ở 5.0). New launch (không có target): Act. QTD → FC. Bảng Forecast và FC theo tháng · SKU ở Overview giữ nguyên.

## 5.0 (31/12/2026) · Thống nhất cột các bảng, chọn Value / Box
- Mọi bảng cùng 1 thứ tự cột: sales các quý → Act. QTD → Target → FC → %Ach QTD → %Ach FC → Gap → Gr vs LYSP → Gr vs quý trước, rồi nhóm cả năm (FC FY / YTD → %Ach FY → Gr vs năm trước) sau 1 vạch ngăn, cuối cùng là %Contri, Note, trạng thái. Cùng 1 tên cột ở mọi nơi (`HQ()`).
- Nút Value / Box ở By MR, MR × brand, By brand / channel / type BV, Account, chi tiết account, Risk, FC Input, Tender, New launch. Nhớ theo từng người; các bảng cùng nhóm đổi cùng lúc. Box chỉ đổi phần hiển thị (`bxBegin` / `bxv`), số tiền gốc dùng để lưu, cảnh báo, biểu đồ, Excel không đổi. Tender theo Value = box × giá Tender.
- Chỉ có Value: Full Year (target cả năm, SFE không có box), FC tuần (số chốt lưu theo tiền), Ước tính thưởng. %Ach FY ẩn khi xem Box.
- Bảng Forecast theo brand và FC theo tháng · SKU ở Overview giữ nguyên cột và file Excel.
- MR × brand và By brand (Dashboard MR) thêm %Ach FY. Account, By account thêm FC FY, Gr. Sửa số bị cắt ở ô chỉ số trong chi tiết account khi xem VND.

## 4.99 (30/12/2026) · Dashboard → Full Year
- Tab Full Year (RFFM, admin): còn thiếu bao nhiêu để về 100% cả năm = (Target − Actual) − (FC quý này − Actual quý này), luôn tính cả 2 team. FC lấy trực tiếp nên tự chạy khi MR sửa FC.
- Target FY, Actual FY, Actual quý này: admin nhập từ Power BI (`targets` kỳ `YYYYFY-PB`, rep_name trống, MR không đọc được). Actual quý này để trống thì lấy raw trên app. App báo khi raw đã mới hơn số Power BI.
- Full Year by MR: %Ach FY, gap vs 100%, target, actual, FC, còn phải bán; theo team đang chọn. Không đổi cấu trúc database.

## 4.98 (30/12/2026) · %Ach cả năm trong By MR
- Dashboard → By MR thêm cột %Ach FY = (Act. các quý trước + FC quý này) / (target các quý trước + target quý này). Quý trước lấy SFE đã nạp theo MR (kỳ `-RB`), quý chưa nạp thì lấy số app tự lưu. MR không đủ 4 quý có ghi chú "từ Q2" / "chỉ Q4".
- Team chưa nạp target, actual các quý trước theo MR thì cột hiện "–". Dòng Tổng team dùng Target FY của team như bảng Forecast. Có trong sắp xếp cột và Copy cho slide.

## 4.97 (30/12/2026) · Admin reset mật khẩu
- Admin → Thành viên & giá: mỗi thành viên (trừ ADMIN) có nút Reset mật khẩu. Admin nhập mật khẩu tạm, người đó đăng nhập xong phải đặt mật khẩu mới.
- Edge Function `admin-reset-pw` tự kiểm phiên đăng nhập + vai trò ADMIN ở mỗi lần gọi, không đổi tài khoản ADMIN, không ghi mật khẩu hay email vào log. Không đổi database.

## 4.96 (30/12/2026) · Chọn đơn vị tiền cho toàn app
- Thanh trên cùng có ô Đơn vị: VND · tr VND · tỷ VND. Áp cho mọi màn (FC Input, Dashboard, Tools, Trình chiếu, Copy slide). Lưu riêng từng tài khoản ở máy đang dùng (`fcapp_unit:<user>`), không ảnh hưởng người khác.
- Chưa chọn: màn hình từ 1440px hiện VND, laptop nhỏ và điện thoại hiện tr VND.
- Mọi số tiền đi qua tr / trU / trc / trT / big / bigU / ovNum / trN theo `UNIT`. Không theo: nhãn trong biểu đồ, tin copy Zalo (`uShort`), file Excel, POA.

## 4.95 (29/12/2026) · Bảng FC theo MR × brand ghi đủ VND
- Áp dụng ở FC tuần và By MR (Target, Act. QTD, FC quý, FC năm), kèm dòng so số hiện tại với số chốt. Bảng khác giữ tr VND.

## 4.94 (29/12/2026) · Thử số: điền thẳng số box thêm / bớt
- Mỗi SKU chọn + hoặc − rồi điền 1 số (gõ -50 cũng được), thay nút ±10. Dòng dưới tên SKU ghi FC cũ → FC mới. Bớt quá số BV đã lên đơn thì app tự giới hạn và báo.

## 4.93 (29/12/2026) · Thử số: %Ach 2 số thập phân
- %Ach tổng, %Ach từng brand và số điểm tăng / giảm ghi 2 số thập phân; icon xét theo số đang hiện (99.96% chưa tính là đạt). Các màn khác giữ 1 số thập phân.

## 4.92 (28/12/2026) · Icon %Ach ở bảng Forecast, ghi rõ số chốt / số hiện tại
- Icon ✓ / ! / ✕ thêm ở bảng Forecast theo brand (%Ach quý, %Ach FY), thẻ FC, nhóm account, Thử số, Trình chiếu. Bảng Forecast bớt khoảng cách cột để vừa màn 1360. File Excel giữ nguyên.
- FC tuần, bảng MR × brand của tuần đã chốt: ghi thêm số hiện tại và chênh lệch so với số chốt.

## 4.91 (27/12/2026) · Icon %Ach, dọn giao diện
- %Ach có dấu ✓ (từ 100%) / ! (80% đến dưới 100%) / ✕ (dưới 80%) thay thanh nhỏ. Cột %Ach QTD dùng cùng ngưỡng; tiến độ so phasing xem ở tooltip và ô Act. QTD.
- Bo góc 3 bậc, bớt nền màu ở Cần xử lý, số báo tuần cũ và nhãn tín hiệu về xám. Máy tính: tab + bộ lọc 1 hàng, nút Submit không rớt dòng. Điện thoại: bảng By MR, Account hiện đủ %Ach.
- Không đổi số liệu, không đổi database.

## 4.90 (27/12/2026) + DB 34 · Quota thầu tự trừ theo raw
- File Tender chỉ cập nhật 2 tuần / lần: app tính ngược ngày số liệu của file từ cột Run_rate (không theo tên file), dò với raw để biết file đã gồm đơn đến ngày nào (lưu ở tenders.as_of), rồi trừ tiếp đơn trong raw sau ngày đó. Tự làm lại mỗi lần nạp raw hoặc file Tender.
- Từng mã × SKU: đã dùng trong file khớp tổng đơn raw tới ngày nào thì trừ mọi đơn sau ngày đó; không khớp thì trừ theo ngày chung. Nhiều gói: gói hết hạn trước dùng trước. Đơn vượt quota được báo riêng (có thể có gói mới / MSBS).
- Remaining, RR, trạng thái, FC vượt quota, Excel đều theo số đã trừ. Excel thêm 2 cột: Remaining theo file, Đã trừ theo raw.
- migration_v34.sql: sales_agg.days (box theo ngày, chỉ mã có thầu / BV công). Dữ liệu nạp trước bản này dùng đơn đầu + đơn cuối tháng.

## 4.89 (27/12/2026) + DB 33 · 7 tính năng mới
- **Nhịp Q1 theo Tết** (FC Input quý 1): % sales Jan / Feb / Mar của 2 năm trước theo brand, đúng account đang xem × ratio, đặt cạnh FC đang nhập. Cam = lệch hơn 10 điểm so với cả 2 năm. Chỉ tham khảo, không tự điền.
- **Hoàn tác**: sau khi sửa ô FC / lý do / note hiện nút Hoàn tác 15 giây (máy tính: Ctrl+Z khi không ở trong ô). Sửa 1 lần chạm nhiều dòng thì trả lại cùng lúc; ô người khác vừa sửa thì giữ nguyên.
- **Tools → Thử số**: thêm / bớt box theo SKU, xem %Ach và thưởng ước tính. Không ghi vào FC.
- **Dashboard → Trình chiếu** (RFFM / admin): toàn màn hình, cả team rồi từng MR.
- **Nhật ký account** (cuối hộp chi tiết account): sales từng tháng, lịch sử sửa FC, note, listing, thầu.
- **Tools → Tổng kết quý**: MR thấy của mình khi sales đủ đến cuối quý; RFFM / admin xem trước được.
- **Nhắc nộp FC** (menu tài khoản): thông báo trên máy tự bật, trước hạn FC tuần 24 giờ và 3 giờ, trước hạn FC quý sau 1 ngày và đúng ngày. migration_v33.sql + supabase/functions/fc-remind (khóa gửi nằm trong database, không có trong code). Lịch: cron fc_remind 30 phút / lần, 8:00–20:00.

## 4.88 (27/12/2026) · biểu đồ FC tuần, chuyển tab, nộp FC
- FC qua các tuần: đường vẽ dần khi mở tab / đổi brand (tự làm mới thì không chạy lại), nền tô nhạt, hàng chọn brand gồm cả New launch (Firialta, Qlaira). Chạm / kéo / phím mũi tên để xem số từng tuần và chênh so tuần trước. Số ghi theo tr VND.
- Tab Dashboard và Admin: viên chọn trượt sang tab mới, nội dung lướt theo hướng (0.28 giây).
- Nộp FC xong: hộp có dấu tick, giờ hạn, FC và %Ach vừa nộp, tự đóng sau 4 giây (thay dòng thông báo nhỏ).
- Máy bật Giảm chuyển động: không chạy hiệu ứng.

## 4.87 (23/12/2026) · màn hình chờ khi mở app
- Mở app / đăng nhập: thay trang trống bằng thẻ chờ (logo FC, 4 chấm màu theo brand, thanh tiến độ theo số bảng đã tải xong). Tải xong vào app ngay, không giữ thêm giây nào.
- Quá 8 giây báo mạng chậm; quá 20 giây hiện nút Tải lại.
- Làm mới và đổi quý: vạch mỏng chạy trên đầu trang, màn hình đang xem giữ nguyên.

## 4.86 (23/12/2026) · rà soát bằng dữ liệu thật
- Quý sau: Overview hiện số MR đã / chưa nộp FC quý sau (trước báo "Team đã nộp đủ" khi chưa ai nhập); tên không có tài khoản (NEW MR) tách riêng, có nút mở FC Input.
- FC Input quý sau: account mới nhận luôn hiện dù chưa có sales; có dòng "Đang ẩn N account" + nút Hiện tất cả; tìm kiếm ra cả dòng đang ẩn.
- Forecast Q1–Q3: Gr so với cùng số quý năm trước (YTD), không so 1 quý với cả năm. Q4 giữ nguyên.
- Chưa có target: ẩn biểu đồ Hụt ở đâu, bảng Account xếp theo sales gần nhất.
- New launch: đếm BV theo account (merge code) cho khớp bảng; mã chưa có trong raw tự vào kênh theo type BV.
- Dashboard MR: thẻ Account dưới target / FC cao hơn TB 2Q không còn tràn khi tên BV dài.

## 4.85 (22/12/2026)
- Tên SKU đậm, có chấm màu theo brand (Xarelto tím, Adalat đỏ, Firialta vàng; WHC mỗi brand 1 màu). Quota thành chữ nhỏ dưới tên, chỉ có màu khi hết quota, RR cao hoặc sắp hết hạn.

## 4.84 (22/12/2026)
- Tên SKU viết gọn trên toàn app: Xarelto 10mg, Firialta 20mg; brand chỉ có 1 SKU thì chỉ ghi brand (Adalat, Mirena…). Rê chuột thấy tên đầy đủ. Excel, file mẫu và bảng giá Admin giữ tên gốc để khớp raw.

## 4.83 (22/12/2026)
- Sửa lỗi trắng màn hình ở quý sau (Admin → Phân bổ account, FC Input) khi dòng địa bàn thiếu tên brand.
- Lỗi hiển thị giờ có thông báo và nút Tải lại, không để trống.

## 4.82 (22/12/2026)
- Admin: account có sale nhưng chỉ thuộc địa bàn quý sau không còn được gợi ý gán vào quý này.

## 4.81 (22/12/2026) · DB 32
- New launch có thêm kênh / type **Pharmacy around** (nhà thuốc quanh BV): FC Input, bộ lọc, By type, Kênh × tháng, By MR, Excel. Tính giá Retail.
- Import địa bàn: cột Channel ghi "Pharmacy around" thì tự vào kênh này.
- Pharmacy around phải đăng ký trước với Commex: không add new, không đổi type, không xoá trên app; danh sách chỉ đổi qua file địa bàn.

## Bản 4.80 (22/12/2026) — Địa bàn / ratio riêng từng quý
- Đang xem FC quý sau: đổi MR, ratio, thêm, xoá, nạp file account chỉ áp dụng từ quý đó. Số quý hiện tại giữ nguyên. Đổi MR thì FC quý sau đi theo MR mới.
- Admin → Phân bổ account (quý sau): bảng thay đổi so với quý hiện tại + Excel. MR thấy tóm tắt địa bàn của mình đổi gì.
- Tra cứu địa bàn: ghi "từ Q1'27" cho MR phụ trách từ quý sau, "hết quý này" cho MR sắp bàn giao.
- Sang quý mới app tự dùng địa bàn quý đó, không phải nạp lại.
- Database bản 31: `migration_v31.sql` (cột `mapping.rq`, hàm `eff_ratio`). Bản 30.1: tự sao lưu mỗi đêm 23:30.

## Bản 4.74 (22/12/2026) — sửa theo góp ý dùng thử vai Admin, MR, CFO
**Admin**
- Chuyển kỳ: 3 lựa chọn (Không chuyển / Chuyển, không chốt / Chốt rồi chuyển), chỉ chuyển từng quý một.
- Ratio nhận 0,5 · 50% · 50; ngoài 0–100% thì báo, không lưu. File account: chặn ratio sai, hỏi lại khi tên MR hoặc SKU lạ, file rỗng không xoá địa bàn.
- Bảng giá: file mẫu chỉ có SKU của team đang chọn; nạp file bỏ SKU của team khác; bỏ trống giá thì hỏi lại. Nút × xoá thành viên bấm được.
- Số FC lớn bất thường ở Cả team / Địa bàn chung cũng hỏi lại, chọn trả về số cũ thì số cũ được ghi lại.
- Chuông báo account có tổng ratio khác 100%.
**MR**
- Gõ 12.5 giữ 12 (trước thành 125). Chọn lý do Khác mở luôn ô Note. Tìm có dấu / viết tắt. SĐT thiếu số không thêm được.
- Add New launch vào account đã có MR khác: có ô Ratio. Banner hạn FC tuần có nút "Số không đổi, nộp luôn".
- FC quý sau: TB 2Q chỉ tính tháng đã chốt; tải lại trang vẫn ở quý đang nhập. Nút Back điện thoại đóng hộp trước.
**CFO / FC tuần**
- Excel MR × brand khớp tổng trên màn hình, có trạng thái nộp, giờ đúng múi giờ. CFO có nút Excel tuần.
- Sang quý mới không báo "không nộp" các tuần quý cũ. MR đã nghỉ có dòng riêng để cộng khớp. Tuần đã chốt dùng target lúc chốt.
- Tự làm mới sau 17:00; nhãn Tuần này / Tuần tới; tin Zalo có câu nhắc nộp.
- Database bản 30: `migration_v30.sql` (đổi mã tự add có số 0 đầu về mã trong raw; khoá hàm nội bộ với người chưa đăng nhập).

## Bản 4.73 (22/12/2026)
- Admin, đang xem FC quý sau: ghi rõ địa bàn (account, MR, ratio) dùng chung cho cả quý hiện tại.
- Nạp account "Thay toàn bộ": hỏi lại trước khi xoá, ghi số dòng, số MR và số dòng đang có FC sẽ mất.

## Bản 4.72 (22/12/2026)
- Add New launch / Đề xuất In-market: gõ tên PK / BV, bấm chọn trong danh sách gợi ý, code + địa chỉ + type tự điền. Không cần chép code.
- Tra cứu địa bàn: account đã có người phụ trách vẫn có nút Add new (cùng phụ trách).
- Gõ SĐT có số 0 mà danh mục đã có mã không số 0: app dùng đúng code trong raw.

## Bản 4.71 (22/12/2026)
- Tra cứu địa bàn: tìm theo mọi tên từng có của 1 mã (BV đổi tên), tên viết tắt (BV, PK, PM, NT, ĐHYD…), SĐT có hoặc không có số 0 đầu.
- Chỉ hiện account TPHCM (và mọi account trong địa bàn team). Mã chưa rõ tỉnh có ghi chú.
- Nạp raw: tên khách hàng lấy theo hoá đơn mới nhất; lưu thêm tên cũ, tỉnh / thành, quận.
- Database bản 29: `migration_v29.sql` (bảng `account_dir`, hàm `find_account`, `dir_upsert`).

## 4.70 (22/12/2026) — New launch: hỏi đổi FC cho partner ngay khi nhập
- MR nhập New launch ở FC của tôi, partner chưa nhập: hỏi "Đổi FC cho partner luôn không?" (Có = chia theo ratio của đúng SKU đó; Không = chỉ lưu số của mình, Submit bình thường). Chỉ đổi số FC, không đổi ratio.
- Partner đã nhập mà lệch quá ±2 box: chọn 1 trong 2 như In-market.
## 4.69 (22/12/2026) — New launch khớp ratio như In-market
- New launch dùng cùng quy tắc ratio địa bàn chung (4.46): nhập lệch quá ±2 box so với partner → chọn "theo số partner" hoặc "giữ, đổi số partner theo ratio"; partner chưa nhập thì kiểm lúc Submit.
- FC của tôi · New launch: dòng cảnh báo "n ô lệch ratio" + nút Chia lại theo ratio. Submit chặn cả dòng New launch lệch.
- Hộp lệch ratio trên điện thoại: nút dài xuống dòng.
## 4.68 (22/12/2026) — FC tuần: mở tuần này từ thứ 2, MR × brand theo số chốt
- Mặc định mở tuần này ngay từ thứ 2 (trước: tuần đã qua hạn gần nhất); app mở sẵn qua tuần mới cũng tự chuyển. Nút "Xem FC tuần" ở Cần xử lý mở đúng tuần của việc đó.
- Bảng FC theo MR × brand + Excel: tuần đã qua 17:00 lấy số chốt của tuần đó (FC, target, Act. QTD trong fc_wk_hist); chỉ tuần chưa chốt dùng số hiện tại. Áp cho RFFM / admin / CFO.
## 4.67 (22/12/2026) — FC tuần tải nhanh
- FC tuần (RFFM / admin): hiện số chốt ngay, không chờ tải lịch sử sửa FC (fc_history); cột Sửa số ghi "…" rồi tự điền.
- fcRebuild: xếp lịch sử theo dòng 1 lần mỗi lượt tải (trước xếp lại toàn bộ cho từng account); nhiều chỗ cùng cần thì dùng chung 1 lượt tải.
## 4.66 (15/12/2026) — giá Firialta Hospital / Retail
- Giá net Firialta (trước VAT): Hospital (BV, policlinic) 868,000 / 1,036,000; Retail (phòng mạch, IDP, nhà thuốc) 929,600 / 1,108,800 (cột Giá Clinic).
- Kênh giá: nhà thuốc lẻ / chuỗi (Channel Pharmacy, Group 2 VN:Pharmacy) tính giá Retail (trước tính như Self-pay). Policlinic (VN:Clinic Pharmacy) giữ giá Hospital.
- Mã chưa có trong raw: theo type BV MR chọn: PK đa khoa → giá Hospital, phòng mạch / PK BS → giá Retail, BV tư → Self-pay.
## 4.65 (15/12/2026) — FC Input New launch Cả team như In-market
- Cả team (admin): mỗi dòng = BV × SKU cộng mọi MR, cột MR · ratio; admin nhập box cả account, app tự chia cho từng MR theo ratio (ai lưu sau thắng). RFFM chỉ xem.
- Lọc "Địa bàn <MR>": hiện full account MR đó phụ trách, số của mọi MR, kèm dòng so số cả account với phần của MR theo ratio.
- Cả team xếp BV có sales trước (Act. QTD → FC), không chia khối theo type BV. Note: hiện ghi chú của từng MR (chỉ xem).
- Điện thoại, Cả team: BV thu gọn 1 dòng, chạm để mở SKU.
## 4.64 (15/12/2026) — New launch By BV xếp theo sales
- Dashboard → New launch → By BV / phòng khám: xếp Act. QTD cao → thấp (nơi có sales lên đầu), chưa có sales thì theo FC; không còn nhóm theo type BV. Lọc type BV vẫn giữ.
- Live 15/12: đổi tên SKU Firialta theo raw: FIRIALTA 10MG 2X14'S, FIRIALTA 20MG 2X14'S (prices, mapping, fc_archive; bản sao bak_firialta_sku_20261215).
## 4.63 (15/12/2026) — báo SKU raw chưa khớp tên
- Nạp raw: dòng có SKU cùng brand của team nhưng tên khác bảng giá (vd SKU_Name Firialta thật ≠ tên dự kiến trên app) trước bị bỏ qua im lặng; giờ log báo đầu tiên: tên SKU trong raw, số dòng, box, giá trị chưa được tính.
## 4.62 (14/12/2026) — ô nạp raw theo màu team
- Admin → ô Raw sales: CVRM nền xanh + nhãn CVRM, WHC nền hồng + nhãn WHC, để không nạp nhầm ô (14/12 nạp raw WHC sai; FC WHC đã khôi phục về 13:30 bằng fc_history, bản sao trong bak_fc_whc_20261214 / bak_fchist_whc_20261214).
## 4.61 (12/12/2026) — rà design, P2 còn lại
- Dashboard: đầu trang cố định 2 hàng (tiêu đề + Excel / tab + lọc). Tab không lọc brand / kênh thì khoá ô lọc thay vì ẩn → tab và lọc không nhảy. Điện thoại: 1 hàng lọc, tab cuộn ngang.
- Màn ≥ 1600px: nội dung canh trái theo header, rộng tới 1680px. Sidebar máy tính: nhãn canh trái, badge cùng dòng.
- Overview: % Gr vs LYSP cùng cỡ số ô; bỏ nút "Xem By MR" trùng; dòng độ phủ ghi thêm phần FC quý đang nằm ở dòng chưa nhập. FC vs target by MR: MR chưa nhập lên đầu, %Ach thấp → cao, đọc theo cột dọc.
- Tiêu đề card cùng 1 cỡ (20px, điện thoại 18px).
- FC tuần: chip Trễ màu cam nhạt; bảng MR × brand thu gọn mặc định với RFFM / admin (CFO mở sẵn), nhớ theo máy. CFO: tên MR khác không còn là link.
- Risk: "Tín hiệu" thành ô chọn → 1 hàng lọc; điện thoại 3 ô mức rủi ro 1 hàng.
- Tender: ô tổng rộng, 6 ô lọc gọn, nhãn không bị cắt.
- FC Input Cả team trên điện thoại: account thu gọn 1 dòng (FC · %Ach · số SKU · số dòng cần xem), chạm để mở; trang 70,000px → ~5,000px.
- Bỏ chữ "duyệt" còn sót khi không có luồng duyệt; "sửa sau khi nộp" màu cam; "Deadline submit" → "Hạn nộp FC quý".
## 4.60 (12/12/2026) — sửa theo rà soát 5 agent (P0 + P1)
- File mẫu Account chỉ gồm dòng của team đang chọn; nạp file bỏ dòng SKU của team khác và báo số dòng bỏ.
- Nạp raw sales / Tender: hỏi lại khi file ít hơn hẳn dữ liệu đang có (dòng hoặc giá trị giảm > 30%, hoặc file cũ hơn ngày dữ liệu).
- Ô "FC đổi vs tuần trước": so với lần chốt 17:00 gần nhất đã qua (từ hạn nộp tới 17:00 vẫn so chốt tuần trước); bấm mở đúng tuần có cùng mốc so, giữ lọc MR. Không dựng số chốt cho mốc 17:00 chưa tới.
- CFO: MR "chưa nhập" tính theo số dòng đã nhập trong số FC đã lưu.
- Trạng thái nộp: Không nộp (đỏ) > Trễ / chưa nộp trong 24h (cam nhạt); ô Overview tách "chưa nộp" khỏi "không nộp".
- Forecast theo brand: Excel và Copy ghi rõ bộ lọc brand / kênh / MR.
- FC Input: hỏi lại khi 1 tháng > 5 lần TB tháng 2 quý gần nhất hoặc > 1 tỷ / dòng; nhắc khi dán số thập phân vào ô box.
- FC tuần: ghi chú cạnh account đổi số kèm ngày ghi.
## 4.59.2 — Sửa CSS Listing
- Lỗi từ 4.50: 1 comment CSS không đóng (`.b-no … /* 4.50 (D07)`) nuốt 58 rule của Listing (chú thích, thang màu trạng thái, ô ngày, thẻ mobile). Đã đóng comment; test nên kiểm số `/*` = `*/`.

## 4.59.1 — Sửa lỗi Cần xử lý
- Lỗi 4.59: việc FC tuần trễ / không nộp không hiện ở Cần xử lý (khai báo biến bị dính vào comment → ReferenceError bị bắt im lặng).

## 4.59 — Overview gọn lại (RFFM / admin)
- Ô số đầu trang: FC quý (+ FC FY) · Act. QTD vs phasing · **FC đổi vs chốt 17:00 tuần trước** (cùng định nghĩa tab FC tuần) · **Nộp FC tuần** (x/y đã nộp tuần này, tuần trước bao nhiêu trễ / không nộp). Bỏ dòng "7 ngày qua" (2 định nghĩa thay đổi FC).
- Cột trái: Tổng quan + Hụt ở đâu (bridge target → FC). Cột phải: Cần xử lý + Hoạt động gần đây.
- Cần xử lý gộp 4 thẻ nhỏ cũ (MR chưa nhập / dưới 90%, account rủi ro cao, FC cao hơn TB 2Q) + FC tuần trễ hiện tới hạn tuần kế (trước chỉ 3 ngày); xếp FC tuần lên đầu.
- Sau đó: FC vs target by MR (2 cột) → Forecast theo brand (báo cáo tháng, giữ nguyên Copy / Excel) → FC theo tháng · SKU → Trade → By channel / By type BV (1 chỗ, 2 nút chọn).
- Bỏ: thẻ FC theo brand dạng thanh, 4 thẻ nhỏ, chart Sales by quarter của team. Trang Overview từ ~4,600px còn ~3,200px (1440).

## 4.58 — Rà soát ổn định (12/12/2026)
- Rà đơn trùng trong raw: chỉ đơn phòng mạch / phòng khám (Clinic), bỏ BV (Khoa Dược, NTBV). Cảnh báo cũ của BV ẩn ngay, nạp raw lần tới tự xoá.
- Thẻ "MR dưới target": số và danh sách cùng nhóm (MR < 90% + MR chưa nhập FC), gap = target − FC của MR.
- FC tuần: MR chưa nhập FC ghi "chưa nhập" thay vì %Ach; MR không có số ở mốc ghi "–" (không tính 0), KPI ghi x/y MR có số. Chữ thống nhất Trễ / Không nộp / Chưa nộp (trong 24 giờ), Copy Zalo tách 2 nhóm. Nhãn tuần đầu: "tuần đầu quý" / "tuần đầu theo dõi".
- Admin mở app tự ghi số FC (fc_snap) cho cả MR chưa từng lưu FC → số chốt 17:00 và số CFO thấy không thiếu MR.
- Bảng Forecast theo brand theo bộ lọc brand / kênh (lọc kênh thì không có target FY / phần chưa giao).
- Bảng FC theo tháng · SKU chế độ Box: không cộng box giữa các brand, ẩn cột Target khi file target không có số box.
- Ô box tối đa 6 chữ số. Tên file Excel cả team theo ngày giờ VN. Tile Act. QTD / FC FY mở bảng Forecast. Listing chuyển "Không listing được" bỏ ngày.
- Bảng MR × brand ghi chú MR chưa nhập được tính FC = Act. trong Tổng team.

## 4.57 — Overview: hết khoảng trống
- Lỗi 4.55: nút Ẩn bớt dùng trùng class `.ovmb` với cột biểu đồ tháng (cao 210px) → khung Hoạt động phình, kéo cả hàng. Đổi tên `.ovactb`.
- Bố cục 2 cột độc lập: trái Tổng quan + FC theo brand, phải Cần xử lý + Hoạt động gần đây; card không kéo giãn. Danh sách hoạt động cuộn trong khung, đáy 2 cột bằng nhau (`ovBal`). Cần xử lý dạng hàng gọn (icon · tiêu đề · mô tả · nút nhỏ). Điện thoại / ≤1100px: Tổng quan → Cần xử lý → FC theo brand → Hoạt động.

## 4.56 — FC tuần: thêm lại bảng MR × brand
- Card "FC theo MR × brand" (số mới nhất MR đã lưu, không đợi Submit) nằm ngay dưới bảng MR của FC tuần, cho CFO, RFFM, admin; nút Excel (sheet MR × brand + Brand). Admin có nút lấy số hiện tại cho MR chưa có số.

## 4.55 — Hoạt động gần đây: nút Ẩn bớt
- Sau khi bấm Xem thêm, có nút Ẩn bớt để thu danh sách về 7 dòng / 7 ngày gần nhất.

## 4.54 — FC theo tháng × SKU (Overview)
- Bảng mới dưới Forecast theo brand: brand (tổng) → từng SKU, cột 3 tháng (Act. / Act. + FC / FC), quý, target quý, %Ach FC. Nút chọn Box / Giá trị (nhớ theo máy), theo bộ lọc MR / brand / kênh của Dashboard. Target gồm phần chưa giao MR khi không lọc MR / kênh. New launch tách riêng, không cộng Grand Total. Copy cho slide. Điện thoại: tên SKU ngắn (Xa20, Adalat LA 30…).

## 4.53.2 / 4.53.3 — Rà bảng / chart trên điện thoại (390px)
- FC tuần, By MR, thưởng định lượng: bảng thường trên điện thoại (bỏ thẻ).
- Bảng: số không xuống dòng, cột tên dính trái rộng 132px – 46% màn hình, tiêu đề cột tối thiểu 66px (FC POA, thưởng 92px), dòng thấp lại (link tên 28px).
- Chart FC vs target by MR: tên + %Ach một hàng, thanh + số một hàng (trước bị lệch tên, số FC / target xuống dòng).
- Dashboard MR: 3 thẻ việc cần xử lý xếp dọc (trước bị ép 3 cột hẹp). Nút Excel ngắn lại trên điện thoại; nút / chip không xuống dòng.

## 4.53.1 — Điện thoại dùng bảng thường
- Bỏ đổi bảng thành thẻ trên điện thoại (Forecast theo brand, chi tiết BV, MR × brand, New launch By BV, FC POA, thưởng…): bảng giữ hàng / cột như máy tính, cuộn ngang, cột tên dính trái.

## 4.53 — FC tuần theo mốc 17:00, bỏ duyệt / trả lại
- Bỏ duyệt / trả lại FC (RFFM chỉ theo dõi nộp FC tuần đúng giờ theo giờ Submit). Trạng thái FC: Chưa nộp / Đã nộp. `migration_v28.sql`: approved / returned cũ → submitted (không ghi thêm lượt nộp), `rep_approved` luôn false, DB bản 28.
- FC tuần làm lại: mốc mỗi tuần = FC chốt 17:00 ngày hạn; Δ = số tuần này − chốt 17:00 tuần trước, tách phần MR sửa số và phần sales / khác. Bảng MR (Chốt trước · Chốt này · Δ · Sửa số · %Ach · brand đổi nhiều nhất · cả quý), ▸ mở brand + account, lọc FC giảm / trễ / dưới 90%, Δ theo brand, account đổi số nhiều nhất, chart FC qua các tuần (chuyển từ Overview). Copy Zalo, Copy slide, Excel 4 sheet.
- By MR chỉ còn số hiện tại vs target, sắp %Ach QTD tăng dần. Overview RFFM: việc cần xử lý = MR chưa nộp / trễ FC tuần.
- MR nộp sau 17:00: FC tuần đó giữ số lúc 17:00, phần sửa sau hiện "sau chốt ±x".

## 4.52 — rà soát đợt 3
- Điện thoại: bảng By brand / By channel / By type BV / By account / POA / Forecast brand / FC tuần hiện dạng thẻ (mỗi dòng 1 thẻ, nhãn cột trước số).
- Dashboard MR: Overview cùng mẫu card + tile với RFFM / admin, 3 thẻ việc chia đều hàng.
- FC Input Cả team không cuộn ngang ở 1440.

## 4.51 — FC New launch theo kênh × tháng + rà soát đợt 2
- New launch: thẻ "Theo kênh × tháng" (Tender / Self-pay / Clinic × Oct–Dec, tách SKU, đổi Box / tr VND) ở Dashboard → New launch và FC Input → New launch (MR, Cả team, admin).
- Duyệt FC: Duyệt kiểm lại số hiện tại (ô trống, lý do, ratio, MR sửa sau submit), hộp duyệt có tóm tắt FC / %Ach / gap, "Duyệt & mở MR tiếp", lý do trả lại mẫu, "Mở lại để cập nhật" tách khỏi "Trả lại", hiện tên người duyệt.
- RFFM: mở app vào Overview, chuông "n MR chờ duyệt", By MR có trạng thái + lọc + sắp xếp + Δ vs chốt tuần + nút Duyệt, thẻ trên điện thoại, độ phủ FC dưới số tổng, Copy cho slide, sheet Summary trong Excel, tìm tên MR → mở FC.
- MR: số lưu lỗi giữ trong máy và tự lưu lại (20 giây, khi có mạng, khi mở lại app); chỉ xét lý do khi dòng đủ tháng; hộp ratio nói theo số trên ô, áp 1 lần cho cả account, số tham chiếu = partner đã duyệt / nhập gần nhất; chuông khi admin / partner sửa số; Enter đi Nov → Dec → SKU kế trên điện thoại; thưởng dạng thẻ trên điện thoại, H2 không còn %Ach ảo; Listing: "Đã listing" mặc định ngày hôm nay.
- FC tuần chỉ đếm submit của quý đang xem. Kỳ khoá thì không trả lại. FC đã duyệt không còn nút Submit lại. Admin sửa FC đã duyệt phải xác nhận, MR / RFFM thấy ghi chú.
- Web: hộp thoại chuẩn (Esc, giữ focus), nhãn cho ô chọn, dòng bấm được dùng được bằng bàn phím, Mapping phân trang 50 dòng, thư viện CDN ghim phiên bản + SRI, SheetJS 0.20.3, CSP, service worker (mất mạng vẫn mở được app).

## 4.50 — rà soát giao diện + 4 quyết định nghiệp vụ
- Đơn vị tiền: số tổng ghi tỷ (≥ 1 tỷ) / tr, bảng chi tiết ghi tr, VND đủ chỉ ở tooltip / Excel / Thưởng.
- Ô bắt buộc nhập: SKU có target > 0 hoặc có sales 2 quý (bỏ ngưỡng 20 tr).
- Địa bàn chung: partner chưa nhập tháng đó thì không bật hộp ở từng ô, vẫn tính lệch (ô trống = 0) và chặn lúc Submit. Nút trong hộp ghi rõ hậu quả.
- Sang quý mới: FC quý sau đã duyệt trước khi sang quý tự về chờ duyệt (migration_v27, không tính là nộp FC tuần).
- Bảng FC Input không cuộn ngang 1280–1440: gộp cột "Lý do · Note".
- Lỗi lưu: dải đỏ cố định + nút Thử lại, tự thử lại khi có mạng, không cho Submit khi còn dòng chưa lưu.
- Submit bị chặn vì ô trống: cuộn tới ô cam đầu tiên. Hộp ratio: không bị toast đè, ghi "dòng x/n", đóng bàn phím trước khi mở.
- Điện thoại: FC Input gọn (ô nhập vào màn hình đầu), xoay ngang ô nhập 16px. iPad / 761–1180: header 1 dòng.
- Design system: --ink3 đậm hơn (AA), --mid / --bad theo token, số KPI 2 cấp, Listing thang navy, Risk không đè chữ, Tender gọn cột, sidebar căn thẳng. DESIGN.md cập nhật.

## 4.49.2
- Thanh tab đáy (điện thoại): vòng tròn tab đang mở đặt lại đúng vị trí khi nút giữa (Thêm BV / Submit) hiện ra, không còn che icon.
- Nhãn nút giữa không xuống dòng.
- Chip kỳ và chip team ở header: chữ + mũi tên tự vẽ, iOS không còn hiện mũi tên ⇕ lệch xa.

## Bản 4.49.1
- Dashboard quý sau: brand chưa có FC thì Gr vs LYSP / FY để trống, không ghi −100%.

## Bản 4.49 – FC quý sau (DB bản 26)
- Admin → Cài đặt kỳ: "Mở FC quý sau" + hạn nhập. MR thấy thông báo và ô chọn kỳ ở header (Quý hiện tại / Quý sau).
- FC quý sau: nhập từng tháng × SKU như hiện tại, submit và duyệt riêng; áp đủ quy tắc (ô trống, lệch ratio, lý do lệch TB 2Q). Các phần chỉ thuộc quý hiện tại (FC tuần, chốt 17:00, thưởng) tắt.
- Target quý sau: chọn kỳ quý sau ở header rồi nạp file target như thường; chưa có target thì %Ach để trống.
- Admin đổi Kỳ FC sang quý sau: số MR đã nhập giữ nguyên để sửa tiếp, ô "Mở FC quý sau" tự tắt.
- DB: settings.next_open / next_deadline, hàm next_period(), fc_period_ok(); quyền ghi fc_entries / submissions của MR cho phép quý hiện tại (chưa khoá) hoặc quý sau (đã mở).

## Bản 4.48 – Menu trái cố định + chuyển động mượt
- Xoay ngang / iPad / laptop: menu trái cố định khi cuộn (position fixed, không phụ thuộc sticky của Safari); màn thấp (điện thoại ngang) thu gọn icon cho vừa.
- Điện thoại dọc giữ như cũ: thanh tab đáy lướt xuống thì ẩn, lướt lên hiện lại.
- Vòng tròn tab đang mở trượt mượt sang tab mới (menu trái và thanh đáy); nội dung tab mới hiện dần; nút / chip nhún nhẹ khi bấm; header có bóng khi đã cuộn. Tôn trọng chế độ giảm chuyển động của máy.

## Bản 4.47 – Ô trống = 0, SKU có target / sales phải nhập đủ
- Ô trống tính là 0 ở mọi chỗ, kể cả so ratio địa bàn chung: partner chưa nhập = 0 → vẫn tính lệch, bắt chọn theo partner hoặc đổi số cả team.
- SKU có target hoặc sales 2 quý gần nhất: mọi tháng chưa chốt phải có số (không có đơn thì nhập 0). Ô còn trống nền cam, dấu "?"; còn ô trống thì không Submit được.
- Ô không bắt buộc hiện chữ 0 mờ.
- Thứ tự chặn Submit: ô trống → lệch ratio → lý do lệch TB 2Q.

## Bản 4.46 – Địa bàn chung không được lệch ratio
- Nhập số lệch ratio với partner quá ±2 box → bắt chọn 1 trong 2 (không có giữ lệch, bấm ra ngoài không đóng):
  1. Hủy · theo số partner: số của mình về đúng ratio theo số partner đang có.
  2. Đổi số cả team theo số của mình (chỉ hiện khi sửa được số mọi partner; FC partner đã duyệt / khoá thì chỉ còn lựa chọn 1).
- Còn dòng lệch ratio thì không Submit được: bấm Submit sẽ lần lượt mở hộp xử lý từng dòng, xử lý xong mới submit.
- Việc cần xử lý có thêm "n dòng lệch ratio địa bàn chung", bấm để xử lý.
- Partner chưa nhập tháng đó: chưa tính lệch. Tháng đã chốt bỏ qua.

## Bản 4.45 – Đồng bộ FC tức thì (DB bản 25)
- Admin / RFFM / MR cùng địa bàn lưu FC → máy đang mở nhận số mới sau 1–2 giây (Supabase Realtime, theo đúng quyền đọc RLS), không cần làm mới.
  - Đang không gõ: màn hình vẽ lại, giữ vị trí cuộn. Đang gõ dở: ô đang gõ giữ nguyên, các ô khác + tổng cập nhật.
  - Ô có số mới nháy nhẹ, thông báo "<người> vừa cập nhật FC · <account>". Thay đổi của chính mình bỏ qua.
  - Vẫn giữ lớp dự phòng: hỏi server mỗi 30 s và khi mở lại app.
- Cả team → Địa bàn 1 MR: ghi chú rõ đây là số cả account (cộng mọi MR cùng phụ trách) và phần của MR đó theo ratio (= số ở FC của MR).

## Bản 4.44 – Đồng bộ số FC, cảnh báo lệch ratio, lịch sử FC chốt 17:00
- Sửa lỗi admin sửa số nhưng máy MR không thấy: MR cũng tự nhận số mới (hỏi server mỗi 30 s, và ngay khi mở lại app), không tải lại vì thay đổi của chính mình.
- Lưu từng ô: chỉ ghi đúng tháng / lý do / ghi chú vừa sửa → không đè số admin hoặc MR cùng địa bàn vừa sửa trên máy khác.
- Địa bàn chung: nhập số lệch ratio với partner quá ±2 box → hỏi có đổi số partner theo ratio không (partner chưa nhập tháng đó thì chưa hỏi; tháng đã chốt bỏ qua).
- Lịch sử FC chốt lúc 17:00 ngày hạn FC tuần (DB bản 24: bảng fc_wk_hist + job pg_cron 17:00 giờ VN). Tuần trước khi có bảng: admin mở app → dựng lại từ lịch sử sửa FC.
  - Chart "FC quý qua các tuần": mỗi điểm = số chốt 17:00 ngày hạn, điểm cuối = số hiện tại.
  - FC tuần: thêm cột "FC chốt 17:00" và "Δ tuần trước".
  - Mọi số khác trong app luôn là số hiện tại.
- Hoạt động gần đây: nút "Xem thêm" (7 → 30 → 90 ngày).

## Bản 4.43 – Giao diện điện thoại theo mẫu (DESIGN.md mục 6b)
- Header 1 hàng: tên app + kính lúp (bấm mới hiện ô tìm) + chuông + avatar; kỳ · team · ngày sales thành dòng phụ. Làm mới nằm trong menu avatar.
- FC Input: KPI lưới 2×2; chip lọc cuộn ngang (Cần làm · Chưa nhập · Cần lý do · Lệch TB 2Q · Dòng có số · Tất cả). Lọc "Cần làm" có cả trên máy tính (ô lọc dòng).
- Card account: pill trạng thái (cần lý do / chưa nhập / đã nhập, tự cập nhật khi gõ), FC + %Ach, nút mũi tên thu gọn; account đã xong tự thu gọn khi có > 3 account.
- Nút tròn giữa thanh tab: Submit ở FC Input, Thêm BV ở Listing (bỏ thanh Submit cố định).
- Chi tiết account và lịch sử listing mở thành trang riêng có nút quay lại. Lịch sử listing có timeline từng bước theo kênh (ngày đạt lấy từ nhật ký).
- Chip trạng thái rút gọn trên điện thoại ("Đã submit · chờ duyệt", "· đã sửa", "Hạn 13:00 T3 01/12 · còn …").
- Mới: chart "FC quý qua các tuần" (Dashboard tổng quan + Dashboard của tôi), dựng lại từ lịch sử sửa FC, có vạch target.

## Bản 4.42 – Design system thống nhất (DESIGN.md)
- Thêm `DESIGN.md`: token màu, chữ, bo góc, icon, card, tile, nút, chip, bảng, chart. Mọi màn hình theo file này.
- Menu trái: icon trong vòng tròn, mục đang mở tô vòng tròn navy (không tô cả hàng). Header: chip, tìm kiếm, nút tròn viền mảnh.
- Card trắng bo 24, tile số nền nhạt bo 18, nút / chip / tab con dạng pill, tab đang chọn viền navy.
- Bảng: header đổ nền lavender, dòng nhóm nền nhạt, dòng tổng nền xanh nhạt, bỏ tô màu riêng từng nhóm cột; ô nhập trắng viền mảnh.
- Chart: cùng 1 bộ màu (sales thực tế navy đậm, FC còn lại xanh pastel, cùng kỳ xanh xám, target vạch hồng); cột bo tròn, nhãn trục dạng pill, kỳ hiện tại tô navy + nền cột nhạt. Bar ngang (FC vs target by MR, bridge, brand) có số phía trên thanh.
- Cần xử lý: card peach / lavender có icon tròn, nút full-width; hiện 3 việc, bấm Xem thêm.
- FC Input: dải KPI thành các tile riêng, số ghi tr như bảng (số đủ ở tooltip).
- Sửa: chip "Đã duyệt · khoá" bị phình thành khối ở FC tuần.

## 4.41 – Dashboard tổng quan mới
- Overview: thẻ "Tổng quan" (FC quý / Act. QTD / FC FY–YTD, biểu đồ tháng so cùng kỳ, Gr vs LYSP, cần thêm bao nhiêu để đạt target, FC đổi 7 ngày qua theo MR), "Cần xử lý" (đơn trùng, BV quá hạn listing, dòng lệch chưa lý do, MR chưa submit, MR sửa sau submit), "FC theo brand", "Hoạt động gần đây" (sửa FC, đổi trạng thái listing, submit).
- Bảng Forecast theo brand (template báo cáo) giữ nguyên chỉ số, đưa lên ngay dưới Tổng quan.

## 4.40 – Khung giao diện mới
- Máy tính: menu dọc bên trái (FC Input, Listing, Dashboard, Tools, Admin) + ô hạn FC tuần; máy tính bảng: menu icon hẹp; điện thoại: giữ tab dưới đáy.
- Header gọn: chip kỳ FC / TA / ngày sales, ô tìm account (tên có dấu hay không dấu, mã KH, MR) → mở chi tiết account, nút Làm mới, chuông thông báo (đơn trùng, BV quá hạn listing, MR trễ FC tuần, FC bị trả lại), menu người dùng (Giao diện MR, Tra cứu địa bàn, Đổi mật khẩu, Đăng xuất).
- Font Be Vietnam Pro, thẻ trắng bo tròn trên nền xám xanh nhạt.

## 4.39.1 – Listing sắp theo trạng thái
- Trong từng nhóm priority: BV sắp theo trạng thái (Đã listing → Cài giá → Chờ thầu / HĐT → Đề xuất / hồ sơ → Chưa bắt đầu, Không listing cuối), rồi first order, rồi tên.
- Ô chọn sắp xếp: theo trạng thái / ngày dự kiến / tên BV. Đổi trạng thái thì dòng nhảy về đúng chỗ và nháy vàng để dễ thấy.

## 4.39 – First order (KPI ≥ 5 box) trong Listing · DB bản 23
- Cột First order ở Listing (Firialta, Qlaira). BV đã có đơn trong raw → lấy đơn đầu tiên (ngày + box), tô xám, không sửa. Chưa có đơn → MR điền ngày + box dự kiến; qua ngày dự kiến mà chưa có đơn → quá hạn.
- Ô KPI "First order ≥ 5 box": số BV đạt / tổng BV, số BV đã có đơn, số đơn đầu < 5 box; bấm để lọc BV chưa đạt. Bảng theo MR / priority và file Excel có thêm cột first order.
- Nạp raw lưu thêm ngày + số box đơn đầu mỗi tháng (sales_agg.first_date, first_qty). Tháng nạp trước bản này hiện số cả tháng cho tới khi nạp lại raw.
- Chạy `migration_v23.sql`.

## 4.38.4 – Listing sort theo trạng thái
- Trong từng nhóm (Must win / Priority 1 / Priority 2 / BV core / MR tự thêm): BV Đã listing lên đầu, rồi Đang cài giá → Đợi họp HĐT → Chờ KQ thầu → Đợi mở thầu → Làm hồ sơ → Đã xin đề xuất → Chưa bắt đầu; Không listing được ở cuối. Cùng trạng thái xếp theo tên.
- Firialta (2 kênh): xếp theo kênh tiến xa hơn, hoà thì xét kênh còn lại.
- Đổi trạng thái: BV tự chuyển chỗ, app cuộn tới và nháy sáng dòng đó. File Excel xuất cùng thứ tự.

## 4.38.3 – Dashboard By MR chỉ còn số FC
- By MR và By MR × brand: chỉ số FC mới nhất của MR. Bỏ cột Trạng thái, Duyệt, Nộp tuần, chip trễ / giờ nộp, "x/y đã submit", nút Copy nhắc submit.
- Trạng thái nộp xem ở tab FC tuần (có link ngay đầu bảng). Duyệt / Trả lại FC vẫn ở FC Input của từng MR.

## 4.38.2 – Sửa nút lịch ở Listing
- Bấm icon lịch mở lịch chọn ngày (máy tính + iPhone): ô chọn ngày phủ thẳng lên icon thay vì mở gián tiếp.

## 4.38.1 – Listing theo TA, ngày dd/mm/yyyy
- Listing theo TA đang chọn ở header: CVRM → Firialta, WHC → Qlaira, cả 2 TA → cả 2.
- Ngày dự kiến / ngày listing hiển thị và nhập theo dd/mm/yyyy (gõ 15122026 tự thành 15/12/2026), nút lịch để chọn ngày; ngày sai báo lỗi, không lưu.

## 4.38 – Thẻ Tools + sửa thanh tab điện thoại bị kẹt ẩn
- FC POA và Ước tính thưởng gom vào thẻ **Tools** (chọn tool ở đầu trang, nhớ tool dùng gần nhất). Thêm tool mới: thêm 1 dòng vào `TOOLS`.
- Thanh thẻ: FC Input · Listing · Dashboard · Tools · Admin.
- Điện thoại: ô đang gõ bị app vẽ lại (tự lưu / làm mới) không còn làm thanh tab dưới đáy kẹt ẩn; đổi trang luôn hiện lại thanh tab.
- Rà soát tự động mọi vai trò (Admin, RFFM, MR, CFO) × mọi thẻ trên điện thoại và máy tính: đủ thẻ, thanh tab hiện, không tràn ngang, không lỗi JS.

## 4.37.2 – Sửa lỗi mất thẻ FC POA / Thưởng / Admin
- Bản 4.37.1 làm ẩn các thẻ sau Dashboard. Đã hiện lại đủ.

## 4.37.1 – Listing thành thẻ riêng
- Thẻ **Listing** nằm ngay sau FC Input (máy tính và thanh tab dưới đáy điện thoại), có số BV quá hạn trên thẻ. Bỏ tab Listing trong Dashboard.
- Admin / RFFM thấy cả Firialta và Qlaira, không phụ thuộc team đang chọn ở header.

## 4.37 – Tracking listing New launch (Firialta, Qlaira) · DB bản 21 + 22
- Dashboard → tab **Listing** (admin, RFFM, MR). Chọn sản phẩm; Qlaira chỉ theo dõi Nhà thuốc BV, Firialta theo dõi NTBV + Khoa Dược.
- Đầu trang: BV đã listing / đang xử lý / quá ngày dự kiến / chưa bắt đầu; thanh tiến độ theo kênh (bấm để lọc).
- RFFM / admin: bảng theo MR phụ trách, theo priority; xuất Excel.
- Danh sách BV nhóm theo Must win / Priority 1 / Priority 2 / MR tự thêm. Mỗi kênh: chọn trạng thái, ngày dự kiến (quá hạn tô đỏ), ghi chú tự lưu, bấm tên BV xem lịch sử thay đổi.
- MR phụ trách tự nhận diện theo Territory hiện tại (merge code), chỉ bệnh viện. MR cập nhật BV mình phụ trách, tự thêm BV khác trong Territory nếu thấy potential.
- Chạy `migration_v21.sql` rồi `migration_v22.sql`.

## 4.36 – Tăng trưởng trong merge code gọn lại
- Dòng SKU: Gr so với chính SKU đó ở kênh (mã KH) đó kỳ trước, bỏ dòng phụ "mã:".
- Dòng tổng từng kênh (mã KH): thêm Gr vs LYSP, Gr vs quý trước của kênh đó.
- Dòng tổng BV (merge code): Gr của cả BV. Kỳ trước chưa có sales ghi "mới".

## 4.35 – FC Input: bấm tên account xem chi tiết
- Bấm dòng tổng account / merge code (máy tính) hoặc đầu thẻ account (điện thoại) → mở chi tiết account như Dashboard: Target, FC, %Ach, Act. QTD, TB 2Q, LYSP, FY/YTD, từng brand, tín hiệu cần chú ý.
- Lọc theo brand đang chọn ở FC Input.

## 4.34 – Số FC CFO / RFFM xem luôn khớp số mới nhất (DB bản 20)
- MR sửa dòng Địa bàn chung của đồng nghiệp → số FC theo brand (fc_snap) của đồng nghiệp cập nhật theo (hàm `fc_snap_bump`, chỉ cho MR cùng account × SKU, RFFM, admin).
- Admin mở app → tự ghi lại số FC theo brand của MR nào đang lệch số hiện tại (đồng nghiệp sửa trước đây, admin dời / nạp số, nạp raw, đổi target). Giờ cập nhật giữ theo lần sửa FC cuối.
- Chạy `migration_v20.sql`.

## Bản 4.33.1 — tăng trưởng từng mã trong merge code
- FC Input (từng MR + Cả team): dòng có FC + lịch sử sales luôn có Gr vs LYSP / Gr vs quý trước. Dòng dẫn của merge code giữ Gr tổng account, thêm dòng nhỏ "mã: …" là Gr riêng mã đó; các mã còn lại hiện Gr riêng mã (trước để "–").
- %Ach vẫn tính theo merge code (target giao theo account): các mã không phải dòng dẫn ghi "·", rê chuột xem tính ở mã nào.
- Kỳ so sánh không có sales mà có FC: ghi "mới" thay vì "–".

## Bản 4.33 + DB 19 — Rà soát raw: đơn trùng / nghi trùng
- Mỗi lần admin nạp raw sales, app rà các dòng của quý FC + quý trước, theo từng MR (raw chia dòng theo MR ở địa bàn chung nên không tính là trùng):
  - **Trùng dòng**: cùng MR, số đơn (Order Number), lô (SAP Batch), số lượng, tiền, ngày xuất hiện ≥ 2 lần; hoặc 2 số đơn cùng số hoá đơn (Government Invoice Number).
  - **Nghi trùng đơn**: cùng MR × khách × SKU × số lượng × tiền, ≥ 2 số đơn cùng ngày hoặc hôm sau, không có dòng trả hàng (SL âm) bù lại.
  - Bỏ qua phần tính dư < 1 triệu.
- Cảnh báo hiện ở đầu mọi tab: MR thấy đơn của mình, RFFM / admin thấy cả team (bảng `sales_dups`, RLS). Bấm "Xem danh sách": account, SKU, ngày HĐ, SL, giá trị, số lần, phần có thể dư, số đơn / số HĐ; ghi kết quả kiểm tra (Chưa kiểm tra · 2 đơn thật, không trùng · Đã báo sửa raw) + Note. Nạp lại raw giữ kết quả kiểm tra; raw đã sửa thì cảnh báo tự mất.
- Log nạp raw ghi: số dòng trùng, số đơn nghi trùng, tổng có thể dư, số MR.
- DB 19 (`migration_v19.sql`, đã chạy live 17/11): bảng `sales_dups`; MR / RFFM chỉ sửa được trạng thái + Note (trigger chặn sửa số), ghi người / giờ kiểm tra.

## Bản 4.32 — lý do FC theo chiều tăng / giảm
- Ô lý do chỉ hiện danh sách khớp với cờ của dòng: **FC cao hơn TB 2Q** (9 lý do tăng), **FC thấp hơn TB 2Q / FC = 0** (9 lý do giảm), **FC vượt quota thầu** (3 lý do). Dòng có 2 cờ hiện cả 2 nhóm. Luôn có "Khác (ghi rõ ở Note)". Lý do đã chọn trước đây vẫn giữ.
- Lý do mới: Stock up remaining quota trước hạn thầu · Hết gap thầu / bù đơn trễ quý trước · Gx / đối thủ out of quota, hết hàng → chuyển toa · Tăng BAL key HCPs sau SHKH / GM · Mở rộng PGMI / khoa mới · Tăng tốc self-pay (NTBV, PK theo yêu cầu) · Gói thầu mới đã ký, chưa cập nhật quota trên app · Thầu mới trễ / first order dời sang quý sau · Đơn dồn quý trước (stock up) → quý này giảm · Thiếu hàng / chậm giao từ NPP. Dashboard nhóm issue thêm "Self-pay", "Supply".

## Bản 4.31.2 — Q4 chấm POA
- Điểm test định tính Q4'26 đổi từ Test kiến thức sản phẩm sang **Điểm POA** (Developing · Capable · Strong) theo user chốt 17/11/2026 (bản scheme v2 ghi Q1 & Q4 test kiến thức). Live đã đổi `tests.4 = poa`.

## Bản 4.31.1 — điểm test định tính theo quý
- Dòng điểm test ghi rõ quý và lịch theo scheme (Q1, Q4: Test kiến thức sản phẩm · Q2: Điểm POA · Q3: Kỹ năng thuyết trình). Đổi lịch ở Admin → Thưởng → Scheme (khoá `tests`).
- Nhãn KPI Self-pay: "Self-pay / private channel (CVRM)".

## Bản 4.31 — Quali Self-pay CVRM tính như Commex
- Đối chiếu Power BI "Qualitative KPI _ CVRM Self-paid" Q4'26 (data đến 16/11) với raw trên app: Commex tính mọi kênh trừ Tender (Khoa Dược BV công) — gồm NTBV, Khoa Dược BV tư, chuỗi NT BV (Long Châu Hoàn Mỹ) và **Clinic (Sub-dis clinics)**; **không** tính mã có Channel_name Pharmacy / Wholesales. 14/15 MR khớp tới đồng; Vo Thi Thanh Thao lệch 7.7tr (1 đơn ở account chưa có trong danh sách phụ trách trên app).
- App: KPI Self-pay đổi kênh từ Self-pay → Self-pay + Clinic, trừ mã Pharmacy / Wholesales (scheme `spChannels`, `spExcl`; live đã cập nhật).

## Bản 4.30.1 — dòng tổng in đậm
- Mọi bảng: dòng Total / Subtotal / tổng MR / tổng brand / tổng account / merge code in đậm toàn bộ chỉ số (kể cả %Ach, Gr). Dòng thường để %Ach, Gr chữ vừa để dòng tổng nổi bật.

## Bản 4.30 — kiểm tra bảo mật XSS + clickjacking
- **XSS:** mọi chữ người dùng nhập hoặc nạp từ file (tên MR, tên account, merge name, Note, lý do, ghi chú duyệt, địa chỉ, kênh, tên chương trình trade, quota dự kiến) hiển thị qua hàm `esc()` / `textContent`, không chạy code. Đã thử nhét mã độc vào các trường này rồi đi 70 màn hình (admin, RFFM, MR; mọi tab, tab con, chi tiết BV, Tra cứu, Đã add): 0 mã chạy, 0 thuộc tính sự kiện bị chèn; 65/70 màn hình hiện mã độc dưới dạng chữ thường. Không có eval / document.write / href động.
- **Clickjacking:** GitHub Pages không cho đặt header X-Frame-Options / CSP frame-ancestors, nên dùng chặn bằng code ở đầu trang: trên *.github.io, nếu bị trang khác nhúng vào iframe thì toàn bộ app ẩn và thử mở ra cửa sổ chính. Thử: trang lạ nhúng iframe thường và iframe sandbox → app ẩn hoàn toàn (bản 4.29.1 trở về trước vẫn hiện). Mở trực tiếp bình thường; bản demo không ở github.io không bị ảnh hưởng.

## Bản 4.29.1 — Roll-back và Kết quả SFE đủ số nửa năm / cả năm
- Bảng Roll-back: thêm %Ach Q4, Target H2, FC H2 (Act. Q3 + FC Q4), %Ach H2 cho từng brand và Tổng.
- Kết quả SFE các quý: thêm dòng quý đang chạy (target + FC, %Ach từng brand), dòng Total FY có %Ach từng brand.
- Áp cho mọi giao diện xem Thưởng (MR, RFFM, admin chọn MR).

## Bản 4.29 — Roll-back theo full performance
- Thưởng từng quý vẫn tính theo brand. Roll-back nửa năm tính theo **full performance**: %Ach tổng nửa năm (Act. quý trước + FC quý này) / (target 2 quý), mọi brand cộng chung; định lượng tính lại = 2 × hạn mức × tỷ trọng định lượng × hệ số theo %Ach tổng; roll-back = phần này − định lượng đã trả 2 quý, chỉ khi tổng ≥ 100%.
- Thẻ Roll-back: 3 ô %Ach tổng · Hệ số · Định lượng tính lại; bảng brand chỉ còn số đầu vào (target / act. / FC) và phần đã trả từng quý.

## Bản 4.28.1 — hộp thoại trên điện thoại
- Mở chi tiết BV (và mọi hộp thoại) thì nền trang khoá, lướt chỉ lướt trong hộp; hết nội dung không lướt sang nền.
- Điện thoại: hộp thoại dạng tấm trượt từ đáy, cao vừa màn hình; dòng tên BV + nút Đóng dính trên cùng khi lướt.

## Bản 4.28 — thẻ Account (gộp By account + Top account)
- Dashboard admin / RFFM: bỏ thẻ Top account, By account đổi thành **Account**: 1 bảng duy nhất, mặc định account lớn (target) lên đầu.
- Đầu thẻ: "N account chiếm 80% target", lọc Type BV (BV công / BV tư / Clinic, kèm % FC) và 4 ô bấm để lọc: Tất cả · Dưới target (gap tổng) · Chưa nhập FC · Rủi ro cao.
- Cột: Account · Target · FC · %Ach FC · Gap · Gr vs LYSP · Gr vs FY25 (Q1–Q3: YTD) · Note. Bỏ QTD, TB 2Q, FC vs TB 2Q, Q3, %Contri, danh sách top 10 riêng (xem trong chi tiết BV). Nhãn rủi ro chỉ hiện khi Cao / Trung bình; dòng chưa nhập FC ghi "chưa nhập".
- Ma trận target × %Ach thu gọn ở cuối thẻ, bấm để mở.

## Bản 4.27.3 — FC FY / YTD ở By channel, By type BV, chi tiết BV
- Bảng By channel, By type BV (Overview admin, Dashboard MR) thêm cột FC FY26 / Gr vs FY25 (Q1–Q3: YTD) cho từng kênh / type, brand bên dưới và Total.
- Chi tiết BV: thêm thẻ FC FY26 (Gr vs FY25) cạnh LYSP; bảng Chi tiết theo brand thêm 2 cột cho từng brand, từng kênh BHYT / Self-pay.

## Bản 4.27.2 — FC FY / YTD ở Dashboard MR → By brand
- Bảng By brand (Dashboard của MR, admin ở Giao diện MR) thêm cột FC FY26 và Gr vs FY25 (Q1–Q3: FC YTD / Gr vs YTD) cho từng brand và Total.

## Bản 4.27.1 — FC FY / YTD ở bảng MR × brand
- Bảng MR × brand (Dashboard → By MR và FC tuần) thêm cột FC FY26 và Gr vs FY25 (Q1–Q3: FC YTD / Gr vs YTD) cho từng MR, từng brand và Tổng team. Bản Submit cũ (MR xem FC tuần) chưa có số này thì để trống.
- Tổng team cộng cả dòng chưa nhập FC, cùng cách với Gr vs LYSP.

## Bản 4.27 — FC YTD / FY và growth vs cùng kỳ năm trước
- Quý 1–3: FC YTD = Act. các quý trước trong năm + FC quý này, so Act. YTD năm trước (cùng số quý). Quý 4: FC FY = Act. Q1–Q3 + FC Q4, so Act. FY năm trước. Act. tính raw × ratio hiện tại, khớp bảng Forecast.
- Dashboard → By MR (admin / RFFM): thêm cột FC FY26 và Gr vs FY25 (Q4), dòng Tổng team.
- Overview admin và Dashboard của MR: nhóm Growth thêm thẻ Gr vs FY25 (FY25 → FC FY26).

## Bản 4.26.2 — sửa hiển thị điện thoại
- Header điện thoại: nút Giao diện MR, Tra cứu, Đổi mật khẩu thu về icon, hàng nút không còn tràn qua nút Đăng xuất; màn hình rất hẹp thì vuốt ngang được.
- Top accounts (Dashboard → By account): cột %Ach và mức rủi ro đủ rộng, không đè nhau (cả máy tính và điện thoại); điện thoại ẩn thanh nhỏ trong ô %Ach.

## Bản 4.26.1 — thanh tab đáy tự ẩn khi lướt xuống
- Điện thoại: lướt xuống thì thanh tab dưới đáy trượt ẩn cho gọn, thanh Submit hạ xuống sát đáy; lướt lên, về đầu trang hoặc tới cuối trang thì hiện lại. Lướt rất nhẹ (< 24px) không đổi.

## Bản 4.26 — giao diện pastel, icon, thanh tab dưới đáy điện thoại, báo có bản mới
- Theme pastel xanh trời: header và nền nhạt, nút chính xanh navy, chữ và số giữ đậm.
- Bộ icon nét mảnh (SVG, cùng màu chữ) thay emoji / ký tự ở nút và nhãn; hiển thị giống nhau trên iPhone, Android, Windows. Chuỗi copy sang Zalo vẫn giữ ký tự.
- Nhãn trạng thái (đã submit, chưa nộp, đã nộp FC tuần…) thống nhất 1 kiểu: chấm màu + chữ.
- Bo góc 3 mức (ô nhập 6px, nút / thẻ 10px, nhãn trạng thái bo tròn), cỡ chữ gom về 6 mức, chữ nhỏ nhất 12px trên điện thoại.
- Điện thoại: thẻ FC Input / Dashboard / FC POA / Thưởng / Admin chuyển xuống thanh tab dưới đáy (icon + chữ), tự ẩn khi đang gõ số; nút, ô nhập, ô chọn cao tối thiểu 40px; chip quota, link nhỏ nới vùng chạm.
- Báo **"App có bản mới · Tải lại"** khi đã deploy bản mới mà máy còn giữ bản cũ (cache GitHub Pages ~10 phút). App đọc `ver.json`, chỉ báo khi số bản trong đó mới hơn bản đang chạy.
- **Khi deploy bản mới: sửa `APP_VER` trong index.html và `ver.json` cùng số.** Quên sửa `ver.json` thì app không báo, không lỗi.

## Bản 4.25.8 — FC POA: New launch tách slide riêng
- Slide 1–2 chỉ tính In-market (khớp FC / %Achie trên app, giống FC Input, Dashboard, Thưởng); trước đây dòng Firialta có FC bị cộng vào Grand total.
- Thẻ FC POA thêm **Slide 3 · New launch**: account × SKU, type BV, FC box từng tháng, FC box / mil VND quý, %Contri, tháng first order (theo FC), Act. đến nay; subtitle tự viết + ô thêm ý. File PowerPoint có thêm slide "FORECAST Qx’yy · NEW LAUNCH" (dùng khung slide 1 của mẫu); MR không có FC New launch thì không có slide này.

## Bản 4.25.7 — biểu đồ quý / tháng
- Sales by quarter: dưới mỗi quý ghi % tăng trưởng so với quý trước (quý FC tính theo FC). Rê chuột / chạm cột xem số chi tiết.
- By month: cạnh mỗi tháng ghi % phasing (tỷ trọng tháng trong FC quý), ghi chú phasing chuẩn của các quý trước.
- Đơn vị tự chọn: số dưới 1 tỷ (vd 1 MR) ghi theo tr VND thay vì 0.2 / 0.3 tỷ. Nhãn Target có nền trắng, không đè lên cột.

## Bản 4.25.6 — sửa hiển thị Bridge target → FC trên điện thoại
- Số VND đầy đủ bị tràn khỏi thẻ, nhãn bị cắt ("Vượt target ở …"): điện thoại xếp nhãn + số trên 1 dòng, thanh bên dưới; máy tính cột số tự giãn theo độ dài số.
- FC vs target by MR: khi lọc 1 MR, MR đó lên đầu, chữ đậm; MR khác mờ đi như cũ.

## Bản 4.25.5 — dòng Total cho các bảng Dashboard
- Thêm dòng Total (đứng cuối khi sort): By channel, By type BV, By brand (Overview và Dashboard của tôi), By account (RFFM / admin, tính trên cả danh sách đang lọc, không chỉ dòng đang hiện), Top account theo Type BV / kênh, By account của MR, New launch By type BV và By month.
- Không thêm Total ở Nộp FC tuần, Issue từ Note, Tender quota (cộng box nhiều SKU không có nghĩa).

## Bản 4.25.4 — thay đổi của MR đồng bộ sang admin ở mọi thẻ
- RFFM / admin / CFO: mỗi 60 giây app hỏi database có thay đổi mới không (FC, submit / duyệt, note, FC POA, thưởng, quota dự kiến, account đề xuất); có thì tự tải lại ở thẻ đang mở (FC Input, Dashboard, FC POA, Thưởng), giữ vị trí cuộn. Đang gõ / mở hộp thoại / vừa thao tác < 20 giây thì đợi lần sau. Thẻ Admin không tự tải lại.
- Thay bản 4.23 (Dashboard tải lại toàn bộ mỗi 2 phút): giờ chỉ tải lại khi có thay đổi → ít dung lượng hơn.
- MR rời app / chuyển app trên điện thoại: lưu ngay các ô đang chờ (FC, note, FC POA, thưởng).
- FC POA, thưởng, note ghi thời điểm sửa mỗi lần lưu.

## Bản 4.25.3 — gọn giao diện: tổng quan trước, chi tiết sau
- **Admin → Kỳ & nạp dữ liệu → Dữ liệu nhập 1 lần**: Target FY, Scheme thưởng, Target & Actual SFE các quý, Chỉ tiêu Self-pay, Mẫu PowerPoint POA, kèm trạng thái đã có / chưa có. Bỏ các nút này khỏi thẻ Thưởng, FC POA, Dashboard.
- **Thưởng**: 3 ô tổng (thưởng quý, roll-back nửa năm, tổng); RFFM / admin thấy bảng cả team trước (thêm cột Roll-back), bấm tên xem chi tiết; thứ tự Định lượng → Định tính → 2 quý liên tiếp → Roll-back → Kết quả SFE. Cột kết quả (%Ach, hệ số, tiền) đứng trước, điện thoại thấy ngay. Số quý trước chỉ hiện ô nhập khi bấm "Sửa tay". Chưa có target quý trước (MR mới) thì không tính roll-back.
- **Dashboard**: tab FC tuần ngay sau Overview, Risk & issue sau By MR. Overview: KPI → việc cần xử lý → Bridge / FC vs target by MR → Forecast theo brand → kênh, type BV → biểu đồ.
- Ghi chú hướng dẫn (FC Input, FC POA, roll-back) gom vào mục "Cách nhập / Cách dùng / Cách tính" bấm mở; chọn account POA thu gọn 1 dòng.

## Bản 4.25.2 — thứ tự thẻ
- FC Input → Dashboard → FC POA → Thưởng → Admin.

## Bản 4.25.1 — Chỉ tiêu Self-pay theo MR × brand, tải file form SFE
- Admin → Thưởng → **Chỉ tiêu Self-pay** → **Tải file Excel**: đọc form "CVRM Self-Pay Target Allocation" (sheet By Rep: REP Name · Group Product · Final Target <quý>), lấy MR có trong app, bỏ dòng Total / Vacant / MR vùng khác. Quý lưu theo cột Final Target. Sửa tay được trước khi Lưu.
- %Ach Self-pay = FC kênh Self-pay / tổng chỉ tiêu Self-pay (Xarelto + Adalat); hiện kèm Act. QTD kênh Self-pay. Kênh lấy theo `spChannels` trong scheme (mặc định chỉ Self-pay, không gồm Clinic).

## Bản 4.25 — Target & Actual SFE các quý, tự lưu target quý
- Admin → thẻ Thưởng → **Target & Actual các quý**: dán bảng Power BI "Performance tracking by REP & SKU" (REP Name · SKU_Name · Target · Actual), chọn quý. SKU tự gộp về brand; tên không có trong app được liệt kê để kiểm tra.
- Roll-back, thưởng 2 quý liên tiếp và FY dùng target / actual **theo phân công của từng quý** (không theo địa bàn hiện tại). Quý đã nạp SFE thì không lấy raw sales × ratio hiện tại.
- App tự lưu target và actual QTD theo MR × brand của quý hiện tại mỗi khi admin mở app; sang quý sau dùng lại, không cần nạp lại. Số SFE nạp sau sẽ thay số tự lưu.
- Thẻ **Kết quả SFE các quý**: target, actual, %Ach theo quý và brand, dòng FY = các quý trước + FC quý này.
- Roll-back ghi rõ chỉ tính phần định lượng (70%), cột "tính lại" là tổng 2 quý.

## Bản 4.24.2 — sửa hộp thoại Scheme thưởng
- Tự làm mới (quay lại app / dashboard 2 phút) không chạy khi đang mở hộp thoại, không hiện thông báo che nút Lưu.
- JSON scheme hiển thị gọn: mỗi mốc curve / band trên 1 dòng (`[90, 50]`).

## Phiên bản 4.24.1 (15/11/2026) — Thưởng: MR không phụ trách brand
- MR không có target quý của 1 brand trong KPI định lượng (vd không phụ trách Xarelto): tỷ trọng brand đó dồn sang brand còn lại theo tỷ lệ (CVRM: toàn bộ phần định lượng cho Adalat). Áp cho cả Roll-back. Tắt theo team bằng `"reallocate": false` trong Scheme (WHC đang tắt).

## Phiên bản 4.24 + Database bản 18 (15/11/2026) — Ước tính thưởng (PBR) + Roll-back
- Thẻ **Thưởng** (cạnh FC POA): ước tính thưởng quý theo Incentive Plan của SFE. Kịch bản FC base · Best case (thẻ FC POA) · Tự chỉnh %Ach.
  - Định lượng: hạn mức × tỷ trọng brand × hệ số theo mốc %Ach (mỗi 1% là 1 mốc, lấy phần nguyên của %Ach 1 số lẻ), có cổng tổng portfolio. Dòng "Lên mốc kế tiếp": cần thêm bao nhiêu VND / box, thưởng tăng bao nhiêu.
  - Định tính: cổng MCCP & CLM mặc định đạt (MR tick nếu không đạt); Enterprise factor = %Ach FC của team (hàm `team_perf`, từ `fc_snap`), Self-pay (CVRM, theo chỉ tiêu admin nạp) / Active Clinic (WHC, MR nhập), điểm test theo quý.
  - Thưởng 2 quý liên tiếp: tự xét theo target quý trước, MR sửa được.
  - **Roll-back nửa năm** (đang ở Q2 / Q4): %Ach nửa năm theo brand (Act. quý trước + FC quý này), thưởng nửa năm 2 quý − thưởng 2 quý, chỉ khi tổng nửa năm ≥ 100%.
  - RFFM / admin: chọn MR, bảng thưởng ước tính cả team.
- Scheme (hạn mức, tỷ trọng, khung chi trả) lưu trong database (`incentive_cfg`, admin sửa ở nút Scheme), không nằm trong repo. Admin nạp **Chỉ tiêu Self-pay** (targets kỳ `<kỳ>-SP`) và **Target các quý** cho roll-back (dán từ Excel, targets kỳ `<YYYYQn>-RB`).
- `migration_v18.sql`: `incentive_cfg`, `incentive_inputs`, `team_perf(team)`. `schema.sql` đã gộp. App thật đã chạy 15/11 (`v18_incentive`).

## Phiên bản 4.23.3 (15/11/2026) — FC POA: best case nhập box
- Thẻ FC POA, slide 2: MR nhập **best case bằng box** (theo ratio, ô gợi ý = FC box hiện tại); app quy ra mil VND = box × giá / box của dòng (giá TB của FC dòng đó, gồm giá kênh và giá trade; dòng chưa có FC lấy giá TB 4 quý, rồi bảng giá). Rà chuột vào ô mil VND thấy cách tính. File PowerPoint giữ nguyên mẫu (cột Best case mil VND). Không đổi database.

## Phiên bản 4.23.2 (15/11/2026) — MR × brand: brand nằm dưới tên MR
- Bỏ cột Brand riêng: dòng MR (tổng) rồi ↳ từng brand ngay trong cột MR · Brand; MR 1 brand ghi tên brand nhỏ dưới tên MR. Điện thoại thấy thêm 1 cột số. Tổng team theo brand ghi "Team · <brand>". Không đổi database.

## Phiên bản 4.23.1 (15/11/2026) — Sắp xếp theo cấp (mẹ lẫn con)
- Bấm tiêu đề cột: dòng cha (MR, merge code / account, nhóm) sắp theo số của dòng cha; dòng con (brand, mã KH, SKU) sắp trong từng cha và luôn đi theo cha. Dòng Total / Tổng team đứng yên.
- Bảng MR × brand: dòng đầu mỗi MR là Tổng của MR, các brand nằm dưới (↳). MR 1 brand: 1 dòng. Tổng team theo brand + Tổng team ở cuối.
- Đơn gần nhất: mỗi dòng ghi đủ tháng, sắp tháng theo thời gian. Bảng xem trước slide FC POA không sắp. Không đổi database.

## Phiên bản 4.23 + Database bản 17 (15/11/2026) — FC POA, số live cho admin, xem lại account đã add
- **Thẻ FC POA** (cạnh FC Input): dựng lại 2 slide Forecast của bài POA theo **account (merge code) × brand**. Base case = FC trên app (theo ratio). Ô nhập: quota còn lại (khi khác số app), sell-out TB 4 quý, tồn kho cuối quý trước, **best case (mil VND) + note**, lý do trên subtitle, target FY (để tính best case FY). Chọn account phân tích full, account bỏ chọn gộp **Others**. Số tự lưu (`poa_inputs`). **⬇ Tải PowerPoint**: app điền vào file mẫu POA (2 slide, quá 10 dòng tự sang trang). File mẫu lưu trong database (`app_assets`, chỉ thành viên đăng nhập đọc), không để trong repo; admin đổi mẫu bằng nút **Mẫu PPT** (chọn bài POA có 2 slide Forecast, app chỉ giữ 2 slide đó, bỏ số cũ).
- **Đồng bộ FC cho admin không đợi Submit**: mỗi lần MR lưu, app ghi lại số FC theo brand (`fc_snap`) sau vài giây; RFFM / admin xem FC tuần bằng số đang tính; Dashboard tự lấy số mới mỗi 2 phút khi đang mở và không thao tác. Submit chỉ để ghi nhận MR đã chốt (trạng thái + giờ nộp tuần).
- **FC tuần / By MR → bảng MR × brand dạng dọc**: MR · Brand · Target · Act. QTD · %Ach QTD · FC · %Ach FC · Gr vs LYSP · Gr vs quý trước, số VND đầy đủ, dòng Tổng mỗi MR + Tổng team theo brand. Nút **⬇ Tải Excel** (sheet MR x brand lọc được, sheet Brand dùng SUMIFS, %Ach / Gr là công thức).
- **%Ach 1 số thập phân** trên toàn app và file Excel (97.3%). **Số tiền đầy đủ VND** thay cho "tỷ" (1,852,345,000); bảng dày vẫn ghi tr, rà chuột vào ô thấy số VND đầy đủ. **Rà chuột vào ô số** hiện tên dòng, tên cột, số đầy đủ, giải thích chữ viết tắt (QTD, TB 2Q, LYSP, RR). Bỏ các dòng hướng dẫn màu (≥100% / 80–99% / <80%).
- **Merge code**: dòng dẫn (dòng hiện target, %Ach, Gr) theo dòng MR đã nhập FC, không còn theo dòng có sales cũ.
- **📋 Đã add** (FC Input, New launch, Tra cứu): xem lại BV / phòng khám đã add new hoặc đề xuất, **Gỡ** khi điền nhầm (MR: dòng của mình, kỳ còn mở; admin: mọi dòng).
- **Tra cứu → account chưa ai phụ trách → 🧾 Đơn gần nhất**: 4 tháng có đơn gần nhất (SKU, box, giá trị VND, ngày hoá đơn cuối). MR chỉ xem được account chưa ai phụ trách.
- `migration_v17.sql`: `poa_inputs` (MR ghi của mình, RFFM / admin đọc), `app_assets` (thành viên đọc, admin ghi), policy MR gỡ dòng đề xuất của mình, `sales_agg.last_date` (ngày hoá đơn cuối, có từ lần nạp raw sau), hàm `recent_orders(code)`. `schema.sql` đã gộp.

## Nâng cấp từ bản 16
1. Supabase → **SQL Editor** → chạy `migration_v17.sql` (kết quả `db_version = 17`). App thật đã chạy 15/11 (`v17_poa_orders`).
2. Admin → thẻ FC POA → **Mẫu PPT** → chọn bài POA có 2 slide Forecast (chỉ cần làm 1 lần).
3. Nạp lại raw sales để có ngày hoá đơn cuối ở Đơn gần nhất.

## Phiên bản 4.22.3 (14/11/2026) — Ô trên = box thường, ô dưới = box trade
- Tháng có chương trình trade: **ô trên chỉ là box KHÔNG trong chương trình** (giá thường), **ô dưới là box trade**; FC tháng = cộng 2 ô, MR không phải trừ. Tháng đang chạy: số nhỏ trước ô trên = đơn giá thường đã lên, trước ô trade = trade đã lên. Tháng đã chốt: ô trên = Act. giá thường, dòng dưới = Act. trade.
- Lưu không đổi (m = tổng box tháng, t = box trade) nên báo cáo, cảnh báo TB 2Q, tự trừ sales, Excel giữ nguyên. Không đổi database.

## Phiên bản 4.22.2 (14/11/2026) — Chương trình trade: mỗi dòng 1 SKU × 1 kênh
- Admin → Chương trình trade nhập theo thứ tự **SKU → Tên chương trình → Kênh → Giá trước giảm → % giảm → Giá trade → Từ / Đến ngày**. Chọn SKU / kênh → app tự điền giá trước giảm = giá / box của kênh trong bảng giá (sửa được), nhập % → app tính giá trade (sửa giá trade thì app tính lại %).
- Cùng SKU chạy ở nhiều kênh: thêm dòng cho từng kênh, mỗi kênh 1 giá trade. App chặn 2 dòng cùng SKU × kênh trùng thời gian. Không đổi database.

## Phiên bản 4.22.1 + Database bản 16 (14/11/2026) — Chương trình trade theo kênh
- Admin → Chương trình trade: cột **Kênh** (tick nhiều: Tender / Self-pay / Clinic; chương trình mới mặc định Clinic; tick cả 3 = mọi kênh). Chỉ account thuộc kênh đã chọn mới có ô trade; nạp raw chỉ tính Act. trade ở mã KH thuộc kênh đó (mã chưa rõ kênh vẫn nhận theo giá). Cùng SKU có thể chạy nhiều chương trình cho các kênh khác nhau; Dashboard tách bảng theo chương trình.
- `migration_v16.sql`: `promos.channels text[]` (trống = mọi kênh). Đã chạy trên Supabase 14/11 (`v16_promo_channels`); `schema.sql` đã gộp.

## Phiên bản 4.22 + Database bản 15 (14/11/2026) — Chương trình trade, bỏ nút Điền TB 2Q
- **Chương trình trade** (vd Mirena hàng cận date giảm 20%): Admin → Thành viên & giá → **Chương trình trade**: SKU, tên, giá gốc + % giảm (app tự tính giá trade) hoặc nhập thẳng giá trade / box, từ ngày – đến ngày. Sau này sản phẩm nào có chương trình chỉ cần thêm 1 dòng.
- **FC Input:** SKU có chương trình chạy trong tháng → chip "Trade −20%" cạnh SKU và ô **trade** nhỏ ngay dưới ô box của tháng đó (máy tính và điện thoại). Ô trade = trong số box FC của tháng, bao nhiêu box bán giá trade. FC tiền = box thường × giá kênh + box trade × giá trade. Tháng đang chạy: số nhỏ bên trái ô trade là box trade đã lên (raw), MR nhập phần còn lại. Trade lớn hơn box tháng: ô viền đỏ, app chỉ tính tối đa bằng box. Cả team / Địa bàn chung: hiện tổng box trade (chỉ xem), MR nhập trade ở FC của tôi.
- **Act. trade:** nạp raw sales, dòng có đơn giá = giá trade (±2%) trong thời gian chương trình được tính là bán trade (`sales_agg.qty_promo / value_promo`). Raw WHC: đơn trade Mirena qua NPP không có SAP Batch / Order Reason, chỉ nhận ra được theo đơn giá (2,139,657 = 80% của 2,674,571).
- **Dashboard:** bảng **Trade · <tên chương trình>** ở Overview (RFFM / admin: theo tháng + theo MR; MR: của mình): box FC cả SKU, trong đó trade, % trade, Act. trade đã lên, tiền trade. **Excel:** sheet **Trade** (từng account × SKU × MR: box FC, box trade từng tháng, tiền trade).
- **Bỏ nút "Điền theo TB 2Q"** ở thanh FC Input.
- `migration_v15.sql`: bảng `promos` (thành viên đọc, admin ghi), `fc_entries.t1..t3`, `sales_agg.qty_promo / value_promo`. Không đổi quyền cũ. Đã chạy trên Supabase 14/11 (`v15_trade_promos`); `schema.sql` đã gộp.

## Nâng cấp từ bản 14 (đang chạy)
1. Supabase → **SQL Editor** → chạy `migration_v15.sql` rồi `migration_v16.sql` (kết quả `db_version = 16`). App thật đã chạy cả 2.
2. Admin → Thành viên & giá → Chương trình trade: thêm Mirena cận date (giá trade 2,139,657 hoặc giá gốc 2,674,571 − 20%), từ ngày – đến ngày → Lưu.
3. Nạp lại raw sales WHC để tách Act. trade.

## Phiên bản 4.21.4 (13/11/2026) — Đăng xuất chỉ máy đang dùng
- Bấm Đăng xuất ở 1 máy (laptop, iPad, điện thoại) không còn đăng xuất các máy khác. Mỗi máy vẫn tự nhớ đăng nhập. Không đổi database.

## Phiên bản 4.21.3 (13/11/2026) — Ẩn dòng trống, target về mã có sales
- **FC Input mặc định ẩn dòng trống:** không có sales 4 quý gần nhất + QTD, không có target, FC = 0 hoặc chỉ có Note (kể cả note nhập nhầm). Chọn **Tất cả dòng (+N dòng trống)** để hiện. Dòng có FC > 0 (account muốn mở rộng trong quý) vẫn hiện ở FC của MR và ở Cả team cho RFFM / admin. Đề xuất, dòng tự add, dòng cần lý do luôn hiện.
- **Target về mã có sales:** cùng MR × merge code × SKU, mã có target nhưng không có sales 4 quý + QTD (vd target giao ở mã Khoa Dược, sales nằm ở NTBV) → target tính ở mã có sales. Tổng target MR / brand / account không đổi, chỉ đổi mã (kênh) mang target; rê chuột ô target để xem target chuyển từ mã nào. Mã chưa gộp merge code thì app chưa biết là cùng BV: thêm ở Admin → Merge code.
- Subtotal, %Ach, Excel giữ nguyên số khi ẩn (dòng ẩn đều = 0).

## Phiên bản 4.21 (13/11/2026) — Địa bàn tự add, tra cứu ai phụ trách
- **Thêm địa bàn mới** (FC Input → New launch → ＋ Thêm BV / phòng khám, và In-market → ＋ Đề xuất account/SKU): điền **Code** (mã KH; chưa có mã thì SĐT phòng khám / BS, gõ có dấu cách, dấu chấm, +84 đều được, app lưu dạng 0903456789) + **Tên PK / BV**; địa chỉ không bắt buộc. Gõ mã có trong raw thì app tự điền tên, địa chỉ, type BV. Code lạ không phải SĐT (9–11 số) và không có trong raw thì báo lỗi.
- Ngay khi gõ, app kiểm tra **đã có ai phụ trách** code / tên đó (cả team, kể cả account gộp): "⚠ Đã có Lê Minh Chi phụ trách" hoặc "✓ SĐT mới, chưa ai phụ trách". Vẫn thêm được nếu cùng phụ trách (địa bàn chung).
- **Nhãn "tự add"** (viền xanh nét đứt) chỉ ở dòng người phụ trách **tự thêm bằng tool** (Thêm BV New launch, Đề xuất account), kể cả admin có FC tự thêm dòng của mình; rê chuột: ai add, ngày, mã / SĐT, địa chỉ. Account từ raw / danh sách allocate, hoặc admin thêm cho MR khác = được allocate, không có nhãn. Mọi dòng đang có trước 13/11 là allocate. Lọc nhanh: In-market → ô lọc "Địa bàn tự add", New launch → ô type BV "Địa bàn tự add", Admin → Phân bổ account → "Địa bàn tự add".
- **🔎 Tra cứu** (header, mọi người): gõ mã KH / SĐT / tên PK, BV (không dấu được) → code, tên, địa chỉ, type, người phụ trách (team, brand, tự add). Chưa ai phụ trách → "Chưa có ai phụ trách · bạn có muốn add new không?" + nút ＋ Add New launch / Đề xuất In-market (MR và admin; RFFM, CFO chỉ xem). Không hiện số sales.
- **Địa chỉ từ raw cũ:** Admin → Nạp dữ liệu → thẻ **📍 Địa chỉ khách hàng**: chọn 1 hoặc nhiều file raw sales đã nạp trước đây (app không lưu file raw gốc, chỉ lưu số tổng hợp). App chỉ lấy mã KH + địa chỉ, không đổi sales / FC / phân bổ; file chọn sau ghi đè file trước; mã chưa có trong danh mục được thêm kèm tên.
- **Địa chỉ từ raw sales mới:** mỗi lần nạp raw (Admin → Nạp dữ liệu → Raw sales), app cũng lấy cột địa chỉ (Customer Address, Ship-to Address, Địa chỉ…; không có thì ghép Street / Ward / District / Province) vào danh mục khách hàng để Tra cứu hiện địa chỉ. Nhật ký nạp ghi lấy từ cột nào, bao nhiêu mã có địa chỉ.

## Phiên bản 4.20 + Database bản 14 (13/11/2026) — Admin có FC, ghi chú đồng đội
- **Admin có FC (anh Kha, anh Chung) tính như MR** khi nộp FC tuần: CFO, RFFM thấy trong tab FC tuần của team mình có dòng FC.
- Nút **👤 Giao diện MR** ở header (admin / RFFM có dòng FC): xem và nhập FC như MR (chỉ dòng của mình, Dashboard của tôi, chip hạn FC tuần). Bấm **↩ Giao diện Admin** để về. App nhớ lựa chọn trên máy đó.
- Header: chip kỳ ghi **hạn FC tuần** gần nhất (vd "hạn 13:00 T3 17/11") thay cho deadline quý.
- Tab FC tuần: bảng MR × brand bỏ cột trạng thái (đã có ở bảng trên), rê tên MR để xem số lấy lúc nào.
- **Ghi chú đồng đội:** FC của tôi hiện ghi chú của MR cùng địa bàn và ghi chú ở Cả team ngay dưới ô Note, kèm tên người điền. Ở **Cả team**, RFFM / admin ghi chú được từng dòng account × SKU (tự lưu, ghi tên người điền); MR ghi chú dòng của mình như cũ.
- `migration_v14.sql`: `wk_people()` (người phải nộp tuần = MR + admin / RFFM có dòng FC ở team), `fc_entries.note_by / note_at` (server ghi), bảng `fc_notes` (mỗi người 1 ghi chú / dòng, MR đọc ở mã mình phụ trách), `mapping.self_add / added_by / added_at / address` (server ghi khi MR thêm dòng, MR không sửa được), `customers.address`, hàm `find_account(q)` (tra cứu, chỉ member, không có doanh số). Không đổi quyền cũ. Test trên Postgres 16: MR, CFO, MR team khác, RFFM, admin, anon; cài mới từ `schema.sql` chạy được.

## Nâng cấp từ bản 13 (đang chạy)

1. Supabase → **SQL Editor** → dán toàn bộ `migration_v14.sql` → **Run**. Kết quả cuối file: `db_version = 14` (cột số người nộp tuần ra NULL khi chạy ở SQL Editor là bình thường). App thật đã chạy 13/11 20:40.
2. Chạy tiếp `migration_v14_1.sql` (sửa nhãn tự add: gỡ nhãn ở mọi dòng đang có, chỉ dòng tự thêm bằng tool mới có nhãn). Kết quả: `dong_tu_add = 0`.
3. Bấm **Làm mới** trên app. Nạp lại raw sales để có địa chỉ cho Tra cứu.

## Phiên bản 4.19.1 (13/11/2026) — Merge code: target, %Ach, Gr hiện ở mã có sales
- FC Input (từng MR và Cả team): account gộp nhiều mã (merge code) trước đây luôn hiện target / %Ach / Gr / lý do của cả account ở mã gốc (thường là mã Khoa Dược). Nhiều BV có mã Khoa Dược không có sales, mọi sales nằm ở mã NTBV (vd BV Từ Dũ), nên dòng không có sales lại hiện Gr, dòng có sales thì không.
- Nay số chung hiện ở mã gốc nếu mã gốc có sales 2 quý gần nhất / QTD; không thì ở mã có sales nhiều nhất. Không tính FC khi chọn để dòng không nhảy lúc MR đang nhập. Số %Ach, Gr, target không đổi, chỉ đổi dòng hiển thị; lý do đã chọn vẫn giữ.
- Rà app thật 13/11: 43 dòng merge × SKU ở 22 account đổi dòng hiện số (CVRM 9 account, WHC 13 account, gồm BV Từ Dũ, Hùng Vương, Nhân Dân 115, Thống Nhất, Viện Tim…).

## Phiên bản 4.19 + Database bản 13 (13/11/2026) — CFO theo dõi nộp FC tuần
- **Hạn nộp FC tuần** (giờ VN): WHC 13:00 thứ 2, CVRM 13:00 thứ 3. Admin đổi thứ / giờ / ngày bắt đầu theo dõi ở Admin → Thành viên & giá → Hạn nộp FC tuần & CFO. Mặc định theo dõi từ hạn 16/11 (WHC), 17/11 (CVRM).
- **Quy tắc mỗi tuần:** Đúng giờ = MR bấm Submit / Submit lại trong 6 ngày trước hạn · Trễ = Submit trong 24 giờ sau hạn (ghi trễ bao lâu) · quá 24 giờ = Không nộp · Khoá = FC đã duyệt hoặc kỳ khoá nhập lúc tới hạn (MR không Submit được, không tính). Mỗi lần Submit chỉ tính cho 1 tuần: Submit lại trong 24 giờ sau hạn không tính cho tuần sau. Giờ nộp lấy theo server (bảng `submit_log`), MR không sửa được.
- **CFO:** MR được admin tick cột CFO ở bảng Thành viên. CFO chỉ theo dõi MR cùng team. Header ghi "MR · CFO".
  - Dashboard → tab **FC tuần**: chọn tuần (số đỏ = MR trễ / chưa nộp), thẻ Đúng giờ · Trễ · Chưa nộp · Khoá, bảng MR (trạng thái, giờ Submit, số tuần đúng giờ · trễ · không nộp trong quý, tổng thời gian trễ), nút **📋 Copy báo cáo** để dán Zalo / Teams.
  - Bảng **FC theo MR × brand**: mỗi brand FC (tr) · %Ach · Gr LYSP · Gr quý trước + cột nộp tuần. Số theo lần Submit gần nhất của từng MR (bảng `fc_snap`, app ghi lúc MR bấm Submit), CFO không đọc được số account của MR khác.
  - **Thông báo:** hạn vừa qua (trong 3 ngày) có MR trễ / chưa nộp → số đỏ trên tab Dashboard + banner đầu app ("Xem báo cáo" / "Đã xem"). App đang mở lúc tới hạn thì tự làm mới 1 phút sau hạn. Chưa gửi email / thông báo đẩy (cần dịch vụ gửi mail riêng).
- **RFFM / admin:** Dashboard → tab FC tuần (cả 2 team, chọn team). Tab By MR: bảng By MR × brand cũ gộp thành bảng mới (thêm cột FC tiền từng brand + cột Nộp tuần), số đang tính. Admin có nút "Lấy số hiện tại cho N MR chưa có số" ở tab FC tuần để CFO thấy số ngay, không cần chờ MR Submit.
- **MR:** FC Input có chip hạn FC tuần (còn bao lâu / đã nộp giờ nào / chưa nộp tuần trước), nhắc khi còn dưới 24 giờ hoặc đã quá hạn. Toast sau khi Submit ghi "đúng giờ hạn …" hoặc "tính trễ …".
- `migration_v13.sql`: `team_members.cfo`, `teams.wk_dow / wk_time / wk_from`, bảng `submit_log` (trigger ghi mỗi lần submit / duyệt / trả lại / khoá, mở kỳ; đã ghi lại các lần submit đang có), bảng `fc_snap`, quyền đọc: RFFM / admin cả team, MR của mình, CFO MR cùng team; MR chỉ ghi `fc_snap` của mình ở kỳ hiện tại. Không đổi quyền cũ. Test trên Postgres 16: MR, CFO, MR team khác, RFFM, admin, anon. Đã chạy trên app thật 13/11 (migration `v13_cfo_weekly_fc`): db_version 13, hạn WHC T2 13:00, CVRM T3 13:00, theo dõi từ 14/11.

## Nâng cấp từ bản 12 (đang chạy)

1. Supabase → **SQL Editor** → dán toàn bộ `migration_v13.sql` → **Run**. Kết quả cuối file: `db_version = 13`, hạn nộp 2 team.
2. Admin → Thành viên & giá: tick **CFO** cho 1 MR mỗi team → Lưu. Xem lại hạn nộp, ngày bắt đầu theo dõi.

## Database bản 12.1 (13/11/2026) — Tăng tốc quyền địa bàn chung
- `migration_v12_1.sql`: viết lại `my_shared_ids()`, `my_co_reps()` (join theo account × SKU) + index `mapping (cust_code, sku)`. Không đổi quyền: so 22 tài khoản test × các bảng, kết quả giống hệt; trên app thật 19 MR cùng danh sách dòng chung / đồng nghiệp. Đã chạy trên Supabase (`v12_1_shared_fast`); `schema.sql`, `migration_v12.sql` đã gộp sẵn.
- Load test (database test cỡ team, thêm New launch + địa bàn chung): 20 người cùng đăng nhập 0.9 s (trước 1.3–1.6 s), 40 người 1.7–1.9 s, 80 người 3.5–3.6 s, 150 người 5.8–6.5 s, 0 lỗi; lưu FC p50 50 ms. 20 trình duyệt thật cùng nhập, nhập giùm địa bàn chung, New launch, submit: 0 lỗi lưu, 0 dòng lệch database.

## Phiên bản 4.18 (13/11/2026) — Lý do dùng chung, New launch nhập giùm ở địa bàn chung
- Lý do điều chỉnh FC ở địa bàn chung: account (merge code) × SKU có từ 2 MR, 1 MR đã chọn lý do (Khác thì có Note) là đủ. MR còn lại thấy tên MR + lý do + Note ngay dưới ô lý do ("– Dùng lý do chung"), không bị bắt chọn, không chặn submit; cần bổ sung thì vẫn chọn lý do / ghi Note riêng. Admin, dashboard đếm "cần lý do" theo cùng quy tắc.
- Account 1 MR phụ trách: không đổi, vẫn tự chọn lý do.
- New launch có nút "FC của tôi | Địa bàn chung" như In-market: nhập box cả account × SKU, app chia cho từng MR theo ratio, ai lưu sau thắng, đồng nghiệp không cần submit lại; FC của 1 MR đã duyệt hoặc kỳ đã khoá thì chỉ xem. Ở "FC của tôi", dòng New launch chung có chip "chung" + "nhập giùm".
- Không đổi database (quyền bản 12 đã gồm SKU New launch).
- Dashboard → By account: bỏ cột Channel, MR (và dòng phụ kênh · MR trên điện thoại).
- FC Input: bỏ hàng tab thứ 2 "FC của tôi | Địa bàn chung", thay bằng 1 nút bật / tắt "Địa bàn chung N" cạnh In-market | New launch (điện thoại: chung 1 hàng).

## Phiên bản 4.17 + Database bản 12 (13/11/2026) — FC giùm địa bàn chung

- FC Input của MR có nút **FC của tôi | Địa bàn chung (N)** khi có account × SKU cùng phụ trách với MR khác. Ở "Địa bàn chung": mỗi dòng là cả account, MR nhập số box cả account, app chia cho từng MR theo ratio (làm tròn box, tổng đúng số nhập) và lưu vào FC của từng người. Ai lưu sau thì số đó được dùng; dòng ghi "cập nhật: tên · giờ".
- "FC của tôi" giữ như cũ, dòng địa bàn chung có chip "chung"; đồng nghiệp nhập giùm thì ghi "nhập giùm: tên · giờ". Địa bàn 1 mình: MR tự nhập, tự submit.
- Số đồng nghiệp nhập giùm KHÔNG làm FC của MR thành "có sửa sau submit" (user chốt 13/11). FC của 1 MR đã được duyệt hoặc kỳ đã khoá → ô địa bàn chung chỉ xem.
- `migration_v12.sql`: MR đọc thêm mapping / FC / target / trạng thái submit của đồng nghiệp, chỉ ở account × SKU mình cũng phụ trách; ghi FC giùm ở các dòng đó khi kỳ mở và FC đồng nghiệp chưa duyệt. Đã chạy trên app thật 13/11 (migration `v12_shared_territory_fc`): 17 MR, 15 MR có địa bàn chung, không MR nào thấy dòng ngoài địa bàn chung.
- Dashboard của MR chia tab như RFFM: **Overview** (KPI, việc cần xử lý, chart quý / tháng, New launch) · **By brand** · **By channel** (kênh + type BV) · **By account** · **Tender** (quota thầu các account của MR).
- Bảng New launch By BV: chỉ 1 SKU thì bỏ cột SKU (trùng FC box). Dòng Total / Grand Total luôn hiện ở đáy khung bảng khi cuộn. Top account bỏ cột Kênh, MR.

## Phiên bản 4.16 (13/11/2026) — Bấm tiêu đề cột để sắp xếp

- Mọi bảng (FC Input, Dashboard, New launch, Tender, Admin, chi tiết BV): bấm tiêu đề cột → số lớn → nhỏ (cột chữ A → Z), bấm lần nữa đảo lại. Cột đang sắp có dấu ▼ / ▲.
- Dòng Subtotal, Total team, Grand Total, tiêu đề New launch / Gov–Priv–Clinic đứng yên. Bảng có cấp sắp theo dòng cha, dòng con đi kèm: FC Input sắp theo account (merge code), SKU nằm dưới account; By channel / By type BV sắp theo nhóm.
- Bảng vẽ lại (đổi bộ lọc, Làm mới, nhập FC) vẫn giữ cách sắp đã chọn trong phiên.

## Phiên bản 4.15.3 (13/11/2026) — Bảng Forecast: CVRM → WHC → Grand Total, New launch để riêng

- Bảng Forecast (Overview) và file Excel tải về: brand CVRM → Total CVRM → brand WHC → Total WHC → Grand Total. Grand Total chỉ gồm sản phẩm in-market.
- New launch (Firialta, Qlaira) nằm dưới Grand Total, có dòng header lặp lại, không cộng vào tổng, không có %Ach / growth (ghi "–"). Excel: Grand Total dùng SUBTOTAL (bỏ qua 2 dòng Total team).

## Phiên bản 4.15.2 (13/11/2026) — Bảng Tender theo thuật ngữ file Tender Data, bỏ mã KH khỏi bảng

- Tender: Quota → Winning Quota, Còn lại → Remaining Quota, Đang /tháng → Đã dùng TB /th, Cần /tháng → Cần dùng /th (để utilize hết trước hạn thầu, RR = 1), Dự kiến hết → Est. hết quota ("sau hạn thầu" khi không hết), FC còn lại → FC remain, ◇ Dự kiến → ◇ Upcoming Quota. Chip FC Input: "Remaining 7,837 · RR 1.2". Tên BV đậm, SKU ngắn (Xa20, Adalat LA 30) bên dưới.
- Mọi bảng xem (FC Input, Dashboard, New launch, Tender, chi tiết BV, Risk): chỉ ghi tên BV, mã KH xem khi rê chuột vào tên. Bảng Admin và file Excel giữ mã KH.
- % FC → %Contri (By channel, By type BV, Top account).
- Brand theo bảng giá (brand công ty): file account / target của team ghi nhóm "OC" thì app vẫn tách Yasmin, Yaz. Brand lạ không còn bị gán mặc định team CVRM ở bảng Forecast. App thật 13/11: 614 dòng WHC đổi OC → Yasmin / Yaz; Target FY OC (3,605,009,943, đang nằm nhầm ở CVRM) tách theo tỷ lệ target Q4'26: Yasmin 2,872,248,198 · Yaz 732,761,745 (team WHC).

## Database bản 11 (13/11/2026) — Cả team cùng vào không bị đơ

- Load test (database test riêng, dữ liệu cỡ team thật, server giới hạn 1 nhân CPU): với bản 10, 20 MR đăng nhập cùng lúc phải chờ 17–18 s mới tải xong, có request lỗi 504; 20 MR mở bằng trình duyệt thật thì 5 người không vào được. Nguyên nhân: điều kiện quyền (RLS) `is_admin()`, `is_member()` được tính lại cho từng dòng dữ liệu.
- `migration_v11.sql`: tính các hàm quyền 1 lần cho mỗi truy vấn, kiểm tra "dòng của MR" bằng danh sách mapping của MR. **Không đổi quyền**: đã so số dòng + checksum từng bảng của 22 tài khoản test, giống hệt bản 10; MR vẫn không ghi được dòng của MR khác, không ghi khi kỳ đã khoá.
- Kết quả: 20 MR cùng đăng nhập 1.3 s, 40 MR 2–2.6 s, 80 MR 3.6–4.6 s, 150 MR 7.5–9.4 s, không lỗi. Lưu FC p50 ~60 ms ở 20 người. Trên Supabase thật, 1 lần tải dữ liệu của MR nhiều dòng nhất: 920 ms → 14 ms (thời gian database).
- Đã chạy trên app thật 13/11/2026 (migration `v11_rls_fast`). Cài mới: `schema.sql` đã gồm bản 11.

## Nâng cấp từ bản 11 (đang chạy)

1. Supabase → **SQL Editor** → dán toàn bộ `migration_v12.sql` → **Run**. Kết quả cuối file: `db_version = 12`.

## Nâng cấp từ bản 10 (đang chạy)

1. Supabase → **SQL Editor** → dán toàn bộ `migration_v11.sql` → **Run**. Kết quả cuối file: `db_version = 11`. Không đổi dữ liệu, không đổi quyền.

## Phiên bản 4.15.1 (13/11/2026) — Bảng dashboard trên điện thoại dọc

- Cột tên dính bên trái (Account, MR) chỉ chiếm tối đa ~40% màn hình, tên dài xuống dòng → thấy được các cột số khi vuốt ngang.
- Top account, By account: cột Kênh / Type BV / MR chuyển xuống dòng phụ dưới tên account. By MR: trạng thái submit nằm dưới tên MR. Máy tính giữ nguyên.
- Top account: "Xem theo" và 2 nút Type BV / Kênh luôn chung 1 hàng.

## Phiên bản 4.15 (13/11/2026) — Số tiền ghi kèm "tr"

- **FC Input** (từng MR, Cả team, desktop và điện thoại): mọi số tiền ghi kèm "tr" (VD 424tr) để không nhầm với box: các quý, QTD, Target, FC, dòng account, dòng merge, Subtotal. Cột tháng và TB 2Q vẫn là box; thẻ điện thoại ghi "TB 2Q: 12 box/th". Tiêu đề cột "FC (tr)" đổi thành "FC", bỏ "Đơn vị: tr VND" dưới bảng.
- **New launch** (FC Input và dashboard): FC tiền ghi kèm "tr" cạnh cột FC (box); bỏ "mã gốc", "merge … · n mã" như FC Input.
- **Dashboard → Rủi ro:** thẻ account (Target, FC, TB 2Q, Gap) và nội dung copy ghi kèm "tr". Admin → bảng target chưa khớp: cột Target ghi kèm "tr".
- Bảng dashboard chỉ có tiền (By channel, By MR, By account, Top account, Forecast, chi tiết BV) giữ nguyên, đơn vị ghi ở tiêu đề. Excel giữ nguyên (số tiền đủ VND).

## Phiên bản 4.14 (13/11/2026) — Tender quota, gọn nhãn

- **Tender quota** (cần chạy `migration_v10.sql`): admin nạp file **Tender Data** export ở Admin → Kỳ & nạp dữ liệu (thay toàn bộ, chỉ giữ mã KH có trên app, ngày số liệu lấy theo tên file).
  - Mỗi gói: quota, hiệu lực, đã dùng, còn lại, RR (% quota đã dùng / % thời gian thầu), cần / tháng để dùng hết trước hạn (RR = 1), tốc độ hiện tại, tháng dự kiến hết quota. Mã × SKU cộng các gói còn hiệu lực.
  - Trạng thái: Out of quota · Hết hạn thầu · Hết trước hạn (RR > 1) · Sắp hết hạn (≤ 90 ngày) · RR < 0.8 · Ổn.
  - **FC Input:** chip "Quota còn … · RR …" ở dòng SKU có thầu. FC các tháng còn mở > (quota còn lại + ◇ dự kiến hiệu lực trong quý) × ratio → cờ "FC vượt quota", phải chọn lý do mới submit.
  - **◇ Quota dự kiến:** MR nhập cho account của mình (thầu mới, MSBS 30%, gia hạn: số box, tháng hiệu lực, ghi chú), admin nhập cho mọi account và bấm "Đã có trong file" khi file Tender có gói đó. Hiện ◇ ở chip, bảng Tender, file Excel.
  - **Dashboard:** tab Tender (RFFM / admin) và thẻ Tender quota ở Dashboard của MR: thẻ đếm theo trạng thái, bảng mã × SKU (còn lại, RR, cần / tháng, dự kiến hết, FC còn lại quý, RR sau FC, ◇), bấm dòng xem từng gói. Excel có sheet Tender quota.
- **Gọn nhãn:** bỏ "mã gốc", "merge …", "n mã", type BV cạnh mã KH ở FC Input; bỏ "(merge code)" trong cảnh báo; bỏ các dòng giải thích dưới bảng By channel, By type BV, Forecast, Top account, By account, New launch; chi tiết BV chỉ ghi các mã KH.

## Phiên bản 4.13 (13/11/2026) — Giá theo kênh, dashboard MR mới, Top account

- **Giá / box theo kênh** (cần chạy `migration_v9.sql`): mỗi SKU có Giá chung + giá riêng Tender / Self-pay / Clinic (để trống = Giá chung). FC (VND) = box × giá của kênh account.
  - Kênh giá: Tender (Khoa Dược BV công) · Self-pay (NTBV, BV tư) · Clinic (phòng khám, phòng mạch mua qua sub-dis). NT phòng khám, chuỗi PK mua trực tiếp (raw: Customer Local Group 2 = Clinic Pharmacy / Clinic Phar Dept) tính giá Self-pay vì raw cho thấy họ mua giá BV.
  - Admin → Thành viên & giá: bảng Giá chung / Tender / Self-pay / Clinic, dưới mỗi ô là giá phổ biến nhất trong raw quý đang FC + quý trước (% số dòng). Nút **Lấy giá theo raw** điền sẵn, xem lại rồi Lưu.
  - Giá đã nạp (raw Q3 + Q4'26 đến 09–10/11): CVRM 1 giá cho mọi kênh. WHC: Clinic thấp hơn BV ở Visanne (1,066,330 vs 1,122,453), Mirena (2,487,351 vs 2,540,843); cao hơn ở Yaz (196,190 vs 191,120), Yasmin (174,286 vs 172,800). Account có giá khác giá kênh để admin xem riêng.
  - Excel: FC Input thêm cột **Kênh giá**; sheet SKUs có cột Giá chung · Tender · Self-pay · Clinic, công thức FC (value) lấy giá theo cột Kênh giá. File mẫu bảng giá có thêm 3 cột giá kênh; nạp file thiếu cột kênh thì giữ giá kênh cũ.
- **Dashboard MR:** thêm 3 thẻ việc cần xử lý (account dưới target, FC cao hơn TB 2Q, chưa nhập FC / chưa có đơn). By account theo merge code, lọc Tất cả / BV công / BV tư / Clinic, có cột Type BV, kênh, % FC, Gr vs LYSP, Gr vs quý trước, rủi ro; bấm account mở chi tiết BV (phần của MR theo ratio). Thêm bảng By type BV cạnh By channel.
- **Dashboard RFFM:** Overview bỏ bảng By brand cũ (đã có bảng Forecast theo brand). Tab mới **Top account**: xem theo Type BV (BV công / BV tư / Clinic, có target, %Ach, gap, rủi ro) hoặc theo kênh (Tender / Self-pay / Clinic, account BV công tách mã Khoa Dược và mã NTBV); mỗi nhóm có thẻ FC, % FC, số account chiếm 80% FC, top account; bảng xếp theo FC / target / gap / growth. Chi tiết BV không chia MR nữa: mỗi brand 1 dòng (cộng mọi MR), thêm Gr vs LYSP, Gr vs quý trước.

## Phiên bản 4.12 (13/11/2026) — Type BV + kênh theo raw, New launch theo merge code

- **Type BV** (BV công / BV tư / Clinic) và **kênh** (Tender / Self-pay / Clinic) lấy theo Customer Local Group 1 Desc (hoặc Channel_name nếu raw không có cột này), Group 2, Group 3:
  - Clinic: Sub-dis clinics, Clinic Pharmacy (phòng khám, PKĐK) → kênh Clinic.
  - BV tư (Private entities) → kênh Self-pay (100%).
  - BV công (GOV'T. ENTITIES): Khoa Dược (VN:PharmacyDepartmnt, PMC Center) → Tender; Nhà thuốc BV (VN:Service Pharmacy) → Self-pay.
  - Mã chưa có trong raw: mã NTBV / mã phụ lấy type của mã gốc merge code (mã gốc chưa có thì lấy từ mã NTBV cùng account); còn lại đoán theo tên (PK / PM / Phòng khám → Clinic, Nhà thuốc → Self-pay, Khoa Dược → Tender). NTBV nằm trong merge code của BV nhưng raw ghi Sub-dis clinics (vd NT BV FV, NT BV ĐK Nhà Bè) tính theo BV, kênh Self-pay.
  - Kênh theo raw đè lên cột Tender/Self-pay của file account; Admin → Phân bổ account chỉ cho chọn tay khi mã chưa có trong raw.
- **Dashboard Overview:** By channel tách từng brand (sales 4 quý, QTD, FC, % FC, Gr vs LYSP, Gr vs quý trước), không %Ach vì target giao theo account. Bảng mới **By type BV** (có target, %Ach) tách brand.
- **FC Input:** chip kênh Tender / NTBV / Self-pay / Clinic theo raw, ghi type BV cạnh mã KH.
- **Excel:** FC Input thêm cột Type BV, cột Tender/Self-pay có thêm Clinic; 2 sheet pivot mới RFFM_By Channel, RFFM_By Type BV (kênh / type × brand).
- **New launch:** BV gộp theo merge code (dòng merge → mã Tender (gốc) → mã NTBV → SKU; điện thoại: khung merge chứa thẻ từng mã), tổng merge cập nhật khi nhập. Dashboard New launch By BV cũng theo merge code. Gov / Priv / Clinic ở New launch đổi tên thành **Type BV** cho khỏi lẫn với kênh.
- Raw nạp lần sau tự cập nhật danh mục khách hàng (log ghi số mã theo type và kênh). Không cần migration.

## Phiên bản 4.11 (12/11/2026) — Bảng Forecast theo brand, sửa file Excel, gọn Dashboard

- **Sửa lỗi file Excel xuất từ Dashboard:** Excel báo file hỏng, sau khi sửa thì 5 sheet pivot (RFFM_By Brand, RFFM_By Account, RFFM_By MR, MR_By Brand, MR_By Account) trống. Nguyên nhân: thư viện ExcelJS ghi thẻ thiết lập in trước thẻ outline ở các sheet này, sai thứ tự chuẩn của Excel (LibreOffice / Google Sheets bỏ qua nên không thấy). Các sheet pivot giờ in theo tỉ lệ 70% thay cho "vừa 1 trang ngang"; file đã kiểm tra theo schema chuẩn của Excel.
- **Overview → bảng Forecast Q4-2026 theo brand** (theo mẫu báo cáo RFFM; chọn Cả 2 team để có đủ CVRM + WHC): Act. Q4'25 · Act. FY25 · QTD · YTD Q3'26 · Target Q4'26 (gồm phần chưa giao MR) · Target FY26 · từng tháng (Act. / Act. + FC / FC) · %Ach FC Q4 · Gr vs Q4'25 · %Ach FC FY (= (YTD + FC Q4) / Target FY) · Gr vs FY25. Có New launch (Firialta, Qlaira). Nút **⬇ Excel** tải riêng bảng này (số VND, công thức %, dòng Grand Total) để đưa vào báo cáo. Admin bấm **Nhập Target FY** để nhập target năm theo brand (lưu ở bảng targets, kỳ `2026FY`, không cần chạy migration).
- **FC Input:** tên app "FC Sale Team HCM". Không submit được khi còn dòng cần lý do **hoặc** dòng có sales / target chưa nhập FC (không có đơn thì nhập 0); app tự lọc ra các dòng đó. New launch xếp BV theo kênh Gov → Priv → Clinic, mỗi kênh có dòng tiêu đề.
- **Dashboard:** Overview đưa bảng Forecast, By brand, By channel lên đầu; bỏ dòng "Cách đọc". By MR bỏ cột Gap vs target, FC vs TB 2Q, Account rủi ro, Gap ở các account; thêm Gr vs quý trước. Chi tiết account: theo brand (không theo SKU), cột Kênh BHYT / Self-pay; account merge có dòng tổng brand (target, %Ach) rồi từng kênh.

## Phiên bản 4.10 (12/11/2026) — Merge code: tính theo account Bayer

Bayer giao target theo account (merge code), không theo kênh. App gộp mã Khoa Dược (tender / BHYT) và mã NTBV của cùng một BV thành 1 merge code theo cách của Commex: mã Khoa Dược là merge code, mã NTBV / dịch vụ gộp vào.

- **FC Input:** mỗi account 1 dòng merge code (target, FC, %Ach, growth của cả account) → bên dưới là dòng mã Tender (mã gốc) rồi mã NTBV → các SKU. MR vẫn nhập FC theo từng mã như cũ.
- **Target, %Ach, growth, cảnh báo lệch TB 2Q, "chưa nhập"** tính theo MR × merge code × SKU (cộng các mã). Số hiện ở dòng SKU của mã gốc, dòng mã còn lại ghi "·". Cảnh báo và lý do chỉ cần 1 lần ở dòng mã gốc, có ghi "(merge code)". Chuyển FC giữa Tender và NTBV không còn bị cảnh báo sai.
- **Cả team, Dashboard (By account, Risk), chi tiết account, Excel** (cột Merge Code · Merge Name ở FC Input, RFFM_By Account / MR_By Account gộp theo merge code, Risk accounts có cột các mã KH) đều theo merge code.
- **Admin → Kỳ & nạp dữ liệu → Merge code:** nạp file *Mapping Channel* của Commex (Customer Code · Merge Code2 · Merge Name 1) hoặc file tải từ nút *File mẫu* (Merge Code · Merge Name · Customer Code · Customer Name · Nguồn · Ghi chú). Nạp = thay toàn bộ danh sách. Muốn sửa: tải file mẫu (là danh sách đang dùng), sửa, nạp lại.
- **DB bản 8** (`migration_v8.sql`): bảng `cust_merge` (thành viên đọc, chỉ admin ghi).

## Phiên bản 4.9.1 (12/11/2026) — Phân bổ New launch

- **Admin → Phân bổ account** có cả dòng New launch: lọc "New launch", sửa MR / ratio / kênh Gov · Priv · Clinic từng dòng, cảnh báo khi tổng ratio ≠ 1.
- New launch: BV chưa có FC xếp theo quy mô In-market của account (target / TB 2Q), account lớn lên trước.

## Phiên bản 4.9 (12/11/2026) — New launch: Firialta (CVRM), Qlaira (WHC)

- **FC Input → New launch** (nút In-market / New launch cạnh tiêu đề): FC cho sản phẩm chưa có target. MR tự thêm BV / phòng khám (chọn trong danh mục khách hàng, hoặc gõ tên BV mới, app tạo mã tạm `NEW-…`), chọn SKU, nhập box theo tháng như In-market. Không tính %Ach, không cờ rủi ro; FC New launch vẫn nằm trong bản submit của MR. Admin thêm BV cho MR bất kỳ ở Cả team.
- **Kênh Gov / Priv / Clinic** từng BV: tự lấy theo raw sales (Customer Local Group 3 Desc: GOV'T → Gov · Private → Priv; Channel_name hoặc Group 2 có "clinic" → Clinic), MR đổi được.
- **Dashboard → New launch** (RFFM / Admin): tổng FC, By channel (tiền, box, BV có FC, kênh × SKU), By month (tr VND), By MR (bấm tên mở FC New launch của MR đó), By BV / phòng khám (lọc kênh, tìm). MR có thẻ New launch ở Dashboard của tôi.
- **Excel:** thêm sheet *New launch* (từng dòng) và *New launch_Summary* (by channel / MR / SKU). Demand plan SKU gồm cả SKU New launch; các sheet In-market không lẫn New launch.
- **Admin → Thành viên & giá:** cột New launch. SKU New launch chưa có giá vẫn lưu được (FC chỉ có box). File Bảng giá nhận thêm cột "New launch" (x / 1 / có).
- Nạp danh sách account "Thay toàn bộ": giữ dòng New launch MR đã thêm (file không có SKU đó) và giữ kênh MR đã chọn.
- **DB bản 7** (`migration_v7.sql`): cột `prices.launch`, `mapping.segment`, bảng `customers`; MR chỉ thêm / đổi kênh / xoá BV New launch của chính mình, khi kỳ còn mở và chưa được duyệt.

## Phiên bản 4.8.2 (12/11/2026) — Dashboard By MR: bảng theo brand + growth

- Bảng "%Ach FC by MR × SKU" đổi thành **By MR × brand**: mỗi brand (và cột Tổng) có 3 cột %Ach FC · Gr LYSP · Gr quý trước. Gr = FC quý FC so với sales cùng kỳ năm trước / sales quý trước. Brand xếp theo target. Rê chuột vào ô để xem số FC, target, sales so sánh.

## Phiên bản 4.8.1 (11/11/2026) — Rà giao diện lượt 2

- **Laptop 1280–1366:** bảng FC Input vừa màn hình, không cuộn ngang (lề ô, cột Note, Lý do gọn lại ở khổ này).
- **Admin:** tab con (Kỳ & nạp dữ liệu, FC lịch sử, Account thiếu, Phân bổ, Thành viên & giá) dùng cùng kiểu tab với Dashboard; trên điện thoại vuốt ngang thay vì 4 hàng nút. Ô nhập, ô chọn trong bảng Phân bổ / Thành viên / Giá bo góc, cùng kiểu app; nút Xóa từng dòng nhạt, đỏ khi rê chuột. Form Kỳ FC trên điện thoại 1 cột.
- **Dashboard trên điện thoại:** 3 ô lọc + nút Excel còn 2 hàng; thẻ FC đứng đầu, Target và Act. QTD chung 1 hàng.
- **FC Input Cả team trên điện thoại:** ghi chú Cả team còn 1 dòng.
- **Chung:** viền focus rõ khi dùng bàn phím; tôn trọng chế độ giảm chuyển động; màn hình đăng nhập không dính mép trên điện thoại.

## Phiên bản 4.8 (11/11/2026) — Giao diện gọn, dễ nhập hơn

- **FC Input gọn:** các thẻ KPI gom thành 1 dải (Target · FC + %Ach · Act. QTD vs phasing · Growth · Việc cần xử lý). Bấm **Chi tiết** để mở lại thẻ đầy đủ và 3 tháng; app nhớ lựa chọn trên từng máy. Bấm "N dòng cần lý do" / "dòng có lịch sử chưa nhập" để lọc ngay các dòng đó. Bảng nhập lên ngay màn hình đầu (máy tính: ô nhập đầu tiên từ y≈870 lên ≈460).
- **Bảng nhập:** mặc định ẩn 3 quý cũ (LYSP … Q-2), giữ quý gần nhất, QTD, Target, TB 2Q; nút "Hiện Q4'25–Q2'26" mở lại. Màn hình 1440 không còn cuộn ngang, thấy cột Note. **Enter / ↓** xuống ô cùng tháng ở dòng dưới, **Shift+Enter / ↑** lên dòng trên; vào ô là chọn sẵn số cũ để gõ đè; dòng đang nhập được tô sáng.
- **Điện thoại:** header 2 hàng (tên ngắn "FC Sale", chip ngày gói 1 hàng); nút Submit / Duyệt / Trả lại nằm ở thanh cố định đáy màn hình; thanh lọc 2 hàng; ô nhập đầu tiên nằm trong màn hình đầu (trước đây phải cuộn khoảng 2 màn hình). Dashboard: 2 ô lọc chung 1 hàng.
- **Chung:** nhãn nhóm KPI không viết hoa toàn bộ; màu chữ chính đổi sang navy đậm cho hợp màu app; form Admin → Kỳ FC & quy tắc xếp theo ô, nút chọn file đồng bộ kiểu nút của app; thẻ Admin không còn kéo giãn khoảng trống. Tooltip trên điện thoại chỉ hiện khi chạm, không còn treo ở góc màn hình.
- Không đổi chức năng, số liệu, tên cột. Test mới: `test_ui48.py`.

## Phiên bản 4.7.1 (11/11/2026) — FC Input xếp account từ lớn đến bé

- FC Input (từng MR và Cả team, máy tính và điện thoại): account xếp từ lớn đến bé, SKU trong account cũng vậy. Quy mô = số lớn hơn giữa target quý FC và TB sales 2 quý gần nhất, nên thứ tự đứng yên trong quý, không nhảy khi MR nhập FC. Account mới chưa có target, chưa có sales nằm cuối.

## Phiên bản 4.7 (11/11/2026) — 2 team: CVRM và WHC

- **Ô Team ở header** (CVRM / WHC / Cả 2 team) cho người xem được cả 2 team (ADMIN, RFFM để Team = Cả 2 team). Áp cho FC Input, Dashboard, Admin; app nhớ lựa chọn trên từng máy. MR chỉ thấy team của mình, không có ô Team.
- **2 ô nạp raw sales** ở Admin → Kỳ & nạp dữ liệu: "Raw sales CVRM" và "Raw sales WHC". Mỗi ô chỉ lấy SKU của team đó, chỉ thay sales của team đó, lưu ngày dữ liệu riêng và tự trừ sales vào FC của đúng team.
- **Ngày dữ liệu riêng từng team**: tháng đã chốt / đang chạy, "FC từ ngày …", phasing tính theo ngày dữ liệu của team. Cả 2 team: mỗi dòng theo team của nó; header ghi "Sales CVRM dd/mm · WHC dd/mm"; nhãn chung lấy ngày sớm hơn; phasing bình quân theo quy mô sales từng team. Xem 1 MR thì theo team của MR đó.
- **Nạp giá, account, target, file FC, FC lịch sử theo Team đang chọn ở header**: chỉ thay dữ liệu của team đó ("Thay toàn bộ" account chỉ xoá dòng của team đó; target chỉ thay target của team đó). Đang chọn Cả 2 team thì các ô này khoá, nhắc chọn 1 team.
- **Thành viên & giá**: thêm cột Team (MR: CVRM / WHC; ADMIN, RFFM: Cả 2 team). Dán danh sách từ Excel nhận thêm cột Team. Bảng giá có cột Team cho từng SKU.
- **Kỳ FC, deadline, khoá nhập, quy tắc cảnh báo dùng chung 2 team.** REP Group trong raw khai riêng từng team (mặc định CVRM, WHC).
- Excel xuất theo team đang chọn (FC_Sale_WHC_HCM_…, FC_Sale_CVRM_WHC_HCM_… khi xem Cả 2 team).
- **Cần làm 1 lần:** Supabase → SQL Editor → dán toàn bộ `migration_v6.sql` → Run (database của team đã chạy). Dữ liệu đang có thành CVRM, ADMIN / RFFM thành Cả 2 team.

## Phiên bản 4.6 (11/11/2026) — Tăng tốc tải và vẽ

- **Làm mới / mở app nhanh hơn ~3 lần**: kiểm tra cấu trúc database 1 lần mỗi phiên (trước: 6 request nối tiếp mỗi lần tải); bảng lớn (raw sales ~3,900 dòng) tải các trang 1000 dòng song song, xếp theo khoá chính nên không trùng / sót dòng. Đo với độ trễ ~110 ms mỗi request: Làm mới 1.4 s → 0.5 s.
- **Thư viện Excel (~0.9 MB) chỉ tải khi cần** (nạp file, tải file mẫu): mở app không phải chờ tải thư viện.
- **FC Input · Cả team**: vẽ trước 50 account lớn nhất (theo target); nút "Xem thêm" / "Hiện tất cả" nối tiếp vào bảng, giữ vị trí cuộn. Subtotal, KPI vẫn tính đủ mọi dòng theo bộ lọc; đổi bộ lọc / tìm kiếm thì quay về 50 account đầu. Điện thoại: vẽ Cả team 0.7 s → 0.35 s.
- Dữ liệu hiện tại nhỏ so với gói Free: database 13 MB / 500 MB; mỗi lần admin tải ~1 MB, MR tải ít hơn nhiều.
- Không đổi dữ liệu, không cần chạy SQL.

## Phiên bản 4.5 (11/11/2026) — Tự trừ sales mới vào FC; TB 2Q

- **Tự trừ sales mới vào FC, giữ FC quý từng dòng**: Admin nạp raw sales mới (Admin → 3. Raw sales, ô "Tự trừ sales mới vào FC của team" tick sẵn) → app giữ nguyên FC quý (box) của từng dòng MR đã nhập, phần chênh tự dời sang tháng còn lại. MR không phải sửa lại nếu tình hình đặt hàng không đổi.
  - Trong tháng đang chạy, sales chưa vượt FC tháng: như cũ, FC cả tháng giữ nguyên, phần "FC từ ngày …" tự giảm theo đơn mới lên.
  - Sales tháng vượt FC tháng (đơn tháng sau lên sớm, hoặc tháng chốt cao hơn FC): trừ vào tháng còn lại gần nhất, vd Nov vượt FC 30 box → Dec −30. Tháng đang chạy không xuống dưới đơn đã lên, tháng tới không xuống dưới 0; vượt cả FC quý thì FC quý tăng theo sales.
  - Tháng chốt thấp hơn FC (đơn trễ sang tháng sau): phần thiếu cộng vào tháng còn lại gần nhất, vd Nov chốt thấp hơn FC 20 box → Dec +20. Đơn mất thật thì MR sửa lại.
  - Dòng chưa nhập FC, dòng có người sửa đúng lúc nạp: để nguyên. File có ngày dữ liệu cũ hơn bản đang có, hoặc sales quý thấp hơn bản đang có quá 3% (file thiếu dữ liệu): không dời, log ghi lý do.
  - MR thấy dấu **↻** dưới SKU (rê chuột / chạm để xem các lần dời), dòng ghi chú đầu trang và bộ lọc "Tự dời theo sales"; sửa số tháng của dòng đó thì dấu mất. Cả team: dấu ↻ ở dòng account × SKU.
  - Không tính là "có sửa sau submit"; trạng thái submit / duyệt giữ nguyên. Lịch sử FC (`fc_history`) ghi `src = auto`. Log nạp ghi số dòng, số MR, số box dời theo tháng.
- **TB 2Q** thay Est. 2Q trên Dashboard RFFM / Admin: TB sales quý của 2 quý gần nhất, cùng mốc với cảnh báo "FC lệch TB 2Q" ở FC Input. Tín hiệu "FC > TB 2Q", "Target > TB 2Q" và cột "FC vs TB 2Q" dùng mốc này.
- Bỏ số gợi ý mờ trong ô nhập FC; nút "Điền theo TB 2Q" vẫn giữ.
- **Cần làm 1 lần:** Supabase → SQL Editor → dán toàn bộ `migration_v5.sql` → Run (database của team đã chạy). Chưa chạy thì app vẫn dùng bình thường, chỉ chưa tự trừ sales vào FC; Admin thấy dòng nhắc màu vàng.

## Phiên bản 4.4 (11/11/2026) — Admin sửa số ở Cả team; sửa xoay ngang trên iPhone

- **Cả team, admin sửa số tổng**: ô tháng (tháng đang chạy: FC từ ngày sau ngày dữ liệu; tháng tới: FC cả tháng) cho admin nhập số box tổng của account × SKU. App chia cho từng MR theo tỷ trọng ratio, làm tròn box mà tổng vẫn đúng số nhập (vd 1000 box, ratio 0.2 / 0.5 / 0.3 → 200 / 500 / 300; 3 MR × 0.33 → 334 / 333 / 333), ghi đè số tháng đó của từng MR và tự lưu. Tháng đang chạy: phần đã lên của từng MR giữ nguyên, chỉ chia phần FC còn lại. RFFM xem Cả team vẫn chỉ xem.
- Sửa ở Cả team là sửa FC của từng MR: MR đã submit sẽ hiện "có sửa sau submit".
- **iPhone xoay ngang**: Safari không tự phóng to chữ nữa (text-size-adjust); cột Account / SKU xuống dòng, trên màn hình nhỏ rộng 180–220px; màn hình thấp (≤ 520px) thì header không dính, bảng cao gần hết màn hình.

## Phiên bản 4.3 (11/11/2026) — FC Input: Cả team, Subtotal; sửa header mờ trên iPhone

- **Cả team** (RFFM / Admin): ô MR ở tab FC Input thêm lựa chọn "Cả team". Số các MR cộng lại theo account × SKU, ra full sale account (không chia ratio). Dòng nhiều MR hiện tên MR + ratio; bấm tên để mở FC của MR đó. Chỉ xem; nhập, submit, duyệt vẫn ở từng MR.
- **Địa bàn**: ở Cả team, ô "Địa bàn" chọn 1 MR → các account × SKU MR đó giữ, số đủ của mọi MR (full sale địa bàn). Ô tìm kiếm nhận tên account, mã KH, SKU, tên MR. Chọn từng MR ở ô trên thì số vẫn theo ratio của MR đó.
- **Subtotal** ở đầu bảng, theo bộ lọc đang chọn: Act. 4 quý, QTD, Target, FC từng tháng (tr), FC quý, %Ach, Gr vs LYSP, Gr vs quý trước, số dòng cần lý do. Dính ngay dưới tiêu đề khi cuộn; trên điện thoại là thanh dính đầu danh sách. Gõ FC là Subtotal và dòng account tự cập nhật.
- **Header mờ trên iPhone (iOS 26)**: iOS 26 bỏ `theme-color`, lấy màu status bar từ phần tử fixed ở mép trên trang, không có thì phủ lớp mờ theo màu nền xám. Thêm dải navy cố định sau status bar để status bar lấy màu navy.

## Phiên bản 4.2 (11/11/2026) — Thuật ngữ & thông số Bayer

Toàn bộ chữ trên app (FC Input, Dashboard MR / RFFM / Admin, Admin, file Excel xuất) dùng cách gọi của team và file Target Allocation / FC Sale:
- **Số**: thập phân dấu chấm, nghìn dấu phẩy (1.3 · 28.64 tỷ · 1,852 tr). Ngày dd/mm/yyyy, giờ 24h.
- **Chỉ số**: %Ach FC · %Ach QTD · Gr vs LYSP · Gr vs Q3'26 · Gap vs target · Act. / Act. QTD · FC remain · TB 2Q (box/tháng).
- **Phasing** thay "mốc mùa vụ": %Ach QTD so với phần sales quý thường đạt tới ngày dữ liệu (vd 32% tới 09/11).
- **Est. 2Q** thay "Nhịp 2Q": Act. QTD + TB sales quý của 2 quý gần nhất × phần quý còn lại theo phasing. Không gọi là run rate vì run rate dùng cho quota thầu.
- **Kênh**: Khoa Dược (tender), NTBV (self-pay), Other; xếp theo thứ tự này. Dữ liệu gốc vẫn là Tender / Self-pay / Other.
- **Trạng thái**: Chưa submit · Đã submit, chờ duyệt · Đã duyệt · Trả lại. Nút Submit FC / Submit lại. Ghi chú → Note.
- **Lý do điều chỉnh FC**: Thầu mới / first order · Out of quota / gap thầu · MSBS 30% / stock up quota (mới) · Tồn kho BV cao / sell-out chậm · Vượt quỹ BHYT / khoá thuốc · Gx / đối thủ gain share · Listing mới / BS mới kê toa · BS ngưng kê / BS nghỉ · Thay đổi ratio / phân bổ account · Khác (ghi rõ ở Note). Lý do đã chọn ở bản cũ tự đổi sang nhãn mới (database và file Excel cũ).
- **Dashboard RFFM/Admin**: tab Overview · By MR · By account · Risk & issue; nhóm issue Thầu / quota, Tồn kho, Vượt quỹ BHYT / khoá thuốc, Gx / đối thủ, NTBV / self-pay, HCP / listing; SKU viết gọn Xa20 · Xa15 · Xa10 · Xa2.5 · Adalat LA 30; Sales ratio dạng 0.6. Bridge target → FC ghi rõ phần bù từ account vượt target và từ account không có target.
- **Excel xuất**: cột theo mẫu team (Act. sales Qn'yy, %Ach QTD, %Ach FC, % Growth, Note); sheet Tracking submit và Risk accounts (thay Tiến độ nộp, BV rủi ro). File xuất từ bản cũ vẫn nạp lại được.
- Không cần chạy SQL.

## Phiên bản 4.1 (11/11/2026) — Dashboard RFFM / Admin nhiều góc nhìn

Dashboard của RFFM/Admin chia 4 tab, dùng chung bộ lọc MR / Brand / Kênh:
- **Tổng quan**: KPI; 4 thẻ cần chú ý (BV rủi ro cao, MR thiếu target, FC cần kiểm tra, vấn đề MR ghi nhận); cầu nối Target → FC (vượt ở BV nào, thiếu ở BV nào, FC ở BV không có target); FC vs target theo MR; theo quý, theo tháng, brand, kênh.
- **Theo MR**: bảng MR thêm % đạt QTD theo mốc mùa vụ, FC so với nhịp bán, số BV rủi ro, phần thiếu ở các BV (không bù trừ BV vượt); duyệt / trả lại tại đây; heatmap % đạt target MR × SKU.
- **Theo bệnh viện**: ma trận quy mô × % đạt (tô vùng BV trọng điểm dưới target), mức độ tập trung (bao nhiêu BV tạo 80% target), bảng BV có nhịp 2Q, FC vs nhịp, mức rủi ro, ghi chú; bấm BV để xem chi tiết từng SKU, xu hướng 5 quý, ghi chú của MR.
- **Rủi ro & vấn đề**: danh sách BV theo mức Cao / Trung bình / Theo dõi kèm tín hiệu (thiếu target, FC cao hơn nhịp, chưa có đơn, ngưng đơn, chưa nhập FC, giảm vs cùng kỳ) và ghi chú MR; nhóm vấn đề tự gom từ lý do + từ khóa trong ghi chú (thầu/quota, tồn kho, BHYT, đối thủ/generic, đặt hàng/công nợ, BS/listing); nút copy tóm tắt cho họp.
- **Mốc mùa vụ**: đơn BV dồn cuối quý (TB các quý gần nhất: tháng 1 ≈ 22%, tháng 2 ≈ 33%, tháng 3 ≈ 45% doanh số quý), nên % đạt QTD so với phần doanh số thường đạt tới ngày dữ liệu, không so với % thời gian đã qua.
- **Nhịp 2Q** = thực tế tới ngày dữ liệu + TB doanh số quý của 2 quý gần nhất × phần quý còn lại theo mùa vụ: mức BV sẽ đạt nếu mua như 2 quý gần nhất, dùng để kiểm tra FC.
- File Excel xuất thêm sheet **BV rủi ro** (mức, tín hiệu, nhóm vấn đề, ghi chú MR).
- MR vẫn chỉ thấy dashboard của mình. Không cần chạy SQL.

## Phiên bản 4.0 (10/11/2026) — MR chỉ xem số của mình

- **MR**: Dashboard chỉ còn số của mình ("Dashboard của tôi"): bỏ ô chọn MR, biểu đồ và bảng theo MR, tiến độ nộp cả team; thêm ô Trạng thái FC của mình.
- **RFFM, Admin**: xem cả team như cũ.
- Chặn ở database (`migration_v4.sql`): MR chỉ đọc được account, sales, target, FC, trạng thái nộp, bản chốt của chính mình. Bảng giá, kỳ FC, danh sách thành viên vẫn đọc chung.
- Đề xuất account: vẫn gợi ý mã + tên khách hàng (không kèm doanh số).
- Cảnh báo "Ratio≠100%" chỉ hiện với RFFM/Admin (MR không thấy phần của MR khác nên không tự kiểm được).
- Bảng Theo brand / kênh bỏ dòng toàn số 0.
- Siết quyền gọi hàm theo Security Advisor của Supabase: người chưa đăng nhập không gọi được hàm nào, hàm trigger chỉ chạy qua trigger.
- **Cần làm 1 lần:** Supabase → SQL Editor → dán toàn bộ `migration_v4.sql` → Run. Chưa chạy thì Admin thấy dòng nhắc màu vàng; giao diện MR vẫn ẩn số team nhưng MR còn đọc được qua API.

## Phiên bản 3.5 (10/11/2026) — FC theo ngày dữ liệu, bỏ "ước đạt"

- **Tháng đã chốt** (đã có thực tế cả tháng): FC khóa bằng thực tế, không nhập.
- **Tháng đang chạy**: MR chỉ nhập FC từ ngày sau ngày dữ liệu (vd dữ liệu đến 09/11 → nhập từ 10/11). Số nhỏ bên trái ô là đơn đã lên, app cộng sẵn. Database vẫn lưu FC cả tháng (= đã lên + phần còn lại), nên khi nạp raw mới, phần "còn lại" tự giảm theo đơn vừa lên.
- **Tháng tới**: FC cả tháng.
- **FC quý** = thực tế tháng đã chốt + đơn đã lên tháng đang chạy + FC phần còn lại. Bỏ hẳn "ước đạt cuối quý" (thẻ, cột, biểu đồ, file Excel) và bảng độ chính xác FC trên Dashboard.
- Biểu đồ quý / tháng dạng cột chồng: xanh = thực tế / đơn đã lên, cam = FC còn lại.
- Excel xuất: tháng đã chốt ghi thực tế (xám), tháng đang chạy tách 2 cột "đã lên đến dd/mm" và "FC từ dd/mm" (ô nhập); nạp lại vào app tự cộng phần đã lên.
- Nạp file FC Sale của team: tháng đã chốt bỏ qua số trong file (giữ khóa theo thực tế).

## Phiên bản 3.4 (10/11/2026) — đọc file FC Sale của team, xuất Excel theo mẫu

**Nạp FC từ file Excel của team (Admin → Kỳ & nạp dữ liệu → 5)**
- Nhận file FC Sale của team (`.xlsm`, sheet **FC Sale**) và file xuất từ app (sheet **FC Input**). Đọc 3 cột FC tháng (box) + Note/Note2, ghép theo MR × Cust Code × SKU.
- Kiểm tra quý của file (theo tên cột `FC Oct (box)`, `Target Q4'26`…): sai quý thì chặn.
- Tên REP khác tên trong app (vd "Hoang Phan" ↔ "Phan Cong Huy Hoang"): app tự đoán, hỏi lại và nhớ cho lần sau.
- Dòng FC trống / toàn 0: mặc định không ghi đè. Dòng toàn 0 có Note: ghi FC = 0 kèm ghi chú. Số box lẻ: làm tròn.
- Tùy chọn *Đồng bộ phân bổ account theo file* (mặc định bật): tạo dòng account × SKU còn thiếu, Sales ratio theo file, MR khác đang giữ cùng account × SKU về 0%.
- Tùy chọn *File là bản chốt*: dòng file để trống / toàn 0 thì xóa FC đang có trong app.
- Luôn hỏi xác nhận trước khi ghi (số dòng, tổng FC, MR đã nộp/duyệt bị thay số).

**Xuất Excel theo mẫu của team (Dashboard → Xuất Excel)**
- Sheet **FC Input**: cột giống sheet FC Sale (8 quý thực tế, target, FC tháng box, FC value, % đạt, % tăng trưởng, Note…), dòng tổng theo bộ lọc, cột nhập FC tô vàng. Sửa FC trong file rồi nạp lại được vào app.
- 5 sheet tổng hợp như pivot của mẫu: **RFFM_By Brand, RFFM_By Account, RFFM_By MR, MR_By Brand, MR_By Account**, có %Ach QTD, %Ach FC, % tăng trưởng; nhóm dòng mở/thu gọn; số là công thức SUMIFS trỏ về FC Input nên sửa FC trong Excel thì tự tính lại.
- Thêm sheet Tiến độ nộp, Demand plan SKU, SKUs (bảng giá cho công thức).
- Thư viện ExcelJS 4.4.0 tải từ jsDelivr khi bấm xuất.

## Phiên bản 3.3 (10/11/2026) — icon trên màn hình chính

- iPhone: Safari → nút Chia sẻ → **Thêm vào MH chính**. Icon `icons/apple-touch-icon.png`, tên dưới icon "FC CVRM", mở toàn màn hình như app (thanh trạng thái phủ màu navy, nội dung tránh tai thỏ).
- Android: Chrome → menu ⋮ → **Thêm vào màn hình chính / Cài đặt ứng dụng** (dùng `manifest.webmanifest`, icon 192/512 + bản maskable).
- Icon tab trình duyệt: `icons/favicon-32.png`.
- Mở từ màn hình chính là phiên riêng: lần đầu cần đăng nhập lại.

## Phiên bản 3.2 (10/11/2026) — nút Làm mới

- Nút **↻ Làm mới** trên thanh đầu trang (kèm giờ tải dữ liệu gần nhất): lưu nốt ô đang gõ rồi tải số mới nhất. Giữ nguyên tab, bộ lọc, vị trí cuộn.
- Quay lại tab app sau từ 1 phút trở lên: app tự làm mới (trừ tab Admin, khi đang mở hộp thoại, hoặc khi có ô lưu lỗi).
- Có ô lưu lỗi (mất mạng) mà bấm Làm mới: app hỏi lại trước để không mất số.

## Phiên bản 3.1 (10/11/2026) — cách hiển thị số

| Loại số | Cách hiển thị | Màu |
|---|---|---|
| % đạt target | Thanh tiến độ + số % (trong bảng: nhãn tròn có thanh nhỏ). Không dùng mũi tên. | Xanh ≥100% · vàng 80–99% · đỏ <80% |
| % đạt QTD | Như trên, thêm vạch đen = mốc tiến độ thời gian của quý | Màu so với mốc tiến độ, không so với 100% |
| Tăng trưởng (vs LYSP, vs quý trước) | Mũi tên + dấu: ↑ +14% / ↓ −22% | Xanh tăng · đỏ giảm |
| Thiếu / vượt target | −2.047 / +164 (triệu VND), thẻ ghi "còn thiếu… / vượt…" | Đỏ thiếu · xanh vượt |
| Độ chính xác FC | Nhãn viền | Xanh ≥85% · vàng 70–84% · đỏ <70% |
| Bias (FC lệch) | Số có dấu, màu trung tính | Cam khi lệch >10% |

- Thẻ KPI chia 2 nhóm: **So với target** (nền vàng nhạt) và **Tăng trưởng FC** (nền xanh nhạt). Cột trong bảng tô cùng màu nhóm.
- Thẻ KPI ở tab FC cập nhật ngay khi MR gõ số.

## Phiên bản 3 (10/11/2026)

**Target theo MR từ file Target Allocation của Bayer**
- Nạp nguyên file (ví dụ `2026Q4_Hospital_HCM_Target_Allocation_Send_Back_-_v2.xlsx`). App đọc sheet **Account**: REP · Cus. Code · Account · Product Name · Final Target · Volume Target. Các BU khác tự bỏ qua theo bảng giá SKU.
- Target gắn thẳng vào dòng MR × account × SKU, không chia theo Sales ratio. Account chia nhiều MR thì mỗi MR nhận đúng phần của mình.
- Tên REP trong file không khớp MR trong app (ví dụ `HCM Vacant 1`): app hỏi giao cho MR nào hoặc để "chưa giao MR". Lựa chọn được nhớ cho lần nạp sau.
- Tự tạo dòng FC cho MR có target nhưng chưa có dòng. Tùy chọn cập nhật Sales ratio theo tỷ trọng target.
- Kiểm tra kỳ theo tên file: nạp nhầm file của quý khác thì app chặn lại.
- Dashboard ghi rõ phần target chưa giao MR. Tab Account thiếu liệt kê target chưa có dòng FC.

## Phiên bản 2 (10/11/2026)

**Quy trình forecast**
- **Theo tháng:** actual từng tháng trong quý, ghi rõ tháng đã chốt / đang chạy / chưa tới, kèm ngày dữ liệu sales mới nhất (ví dụ "Sales đến 09/11").
- **Ước đạt cuối quý (Latest Estimate) và gap so với target:**
  - Tháng đã chốt lấy thực tế.
  - Tháng đang chạy lấy max(MTD, FC).
  - Tháng còn lại lấy FC.
- **Gợi ý FC:** trung bình box/tháng của 2 quý gần nhất, hiện mờ trong ô nhập. Nút **Điền theo gợi ý** điền sẵn cho các dòng chưa nhập.
- **Forecast theo ngoại lệ:**
  - Dòng có FC lệch quá 50% so với trung bình 2 quý (và từ 20 triệu/quý) bị gắn cờ, MR phải chọn lý do mới nộp được.
  - Có 9 lý do chuẩn: thầu, tồn kho, BHYT, đối thủ, listing mới, …
  - Ngưỡng % và ngưỡng giá trị chỉnh được trong Admin.
- **Quy trình duyệt:**
  - Trạng thái đi theo thứ tự: Chưa nộp → Đã nộp → Đã duyệt / Bị trả lại (có ghi chú).
  - RFFM/Admin duyệt hoặc trả lại. Sau khi duyệt, MR không sửa được nữa, trừ khi được mở lại.
  - App đánh dấu "có sửa sau nộp" nếu MR chỉnh sau khi đã nộp.
- **Độ chính xác FC:**
  - Mỗi quý chốt một bản FC, cuối quý so với thực tế.
  - Công thức: Độ chính xác = 1 − Σ|FC − thực tế| / Σ thực tế, tính ở mức account × SKU; Bias = FC / thực tế − 1.
  - Dòng có sales mà không FC được tính là FC = 0 (nhu cầu bị bỏ sót).
- **Đề xuất account/SKU:** MR đề xuất account mới, SKU mới (ví dụ sản phẩm sắp launch) hoặc account chuyển về mình. MR nhập FC được ngay, admin duyệt để thành dòng chính thức.

**Dashboard**
- Các chỉ số chính: Target, FC, Ước đạt, QTD, growth, tiến độ nộp/duyệt.
- Biểu đồ FC vs Target theo MR, biểu đồ theo quý và theo tháng.
- Bảng theo MR: kèm nút duyệt / trả lại.
- Bảng theo account: sắp xếp theo gap, target, mức giảm.
- Bảng theo brand / kênh.
- Bảng độ chính xác FC theo MR.
- Nút **Copy nhắc nộp FC**: tạo sẵn đoạn tin nhắn danh sách chưa nộp / bị trả lại để dán vào Teams/Zalo.
- **Xuất Excel** (RFFM/Admin), gồm các sheet:
  - FC Input (đủ cột tháng, ước đạt, lý do, người sửa)
  - Tổng hợp MR
  - **Demand plan SKU** (box theo tháng, cho supply chain).

## Vai trò

| Vai trò | Làm được |
|---|---|
| MR | Nhập FC account của mình, chọn lý do, nộp, đề xuất account/SKU, thêm BV / phòng khám New launch. Chỉ xem dashboard và số của mình. |
| CFO (MR được tick) | Như MR, thêm tab Dashboard → FC tuần: nhật ký nộp FC tuần và số FC theo brand (lúc Submit) của MR cùng team. Không xem số account của MR khác. |
| RFFM | Xem FC và dashboard cả team, duyệt / trả lại / mở lại, xuất Excel. Không sửa số. |
| ADMIN | Toàn quyền: nạp dữ liệu, đổi kỳ, khóa kỳ, chốt bản FC, phân bổ account, thành viên. |

Phân quyền chặn ở database (Row Level Security), đã test trên Postgres 16 + PostgREST:
- MR chỉ đọc được số của mình (bản 4): account, sales, target, FC, trạng thái nộp.
- MR không tự duyệt được, không ghi được dòng của MR khác, không sửa được sau khi đã duyệt hoặc khi kỳ đã khóa.
- New launch (bản 7): MR chỉ thêm / đổi kênh / xoá dòng SKU New launch của chính mình; không tự thêm được dòng SKU có target (vẫn qua Đề xuất account).
- Merge code (bản 8): mọi thành viên đọc được, chỉ admin nạp / sửa.
- RFFM không ghi được FC.
- Người ngoài danh sách team đọc 0 dòng.
- Mọi thay đổi FC đều được ghi vào `fc_history` (lần app tự trừ sales vào FC ghi `src = auto`, chỉ admin chạy được).

## Nâng cấp từ bản 7 (đang chạy)

1. Supabase → **SQL Editor** → dán toàn bộ `migration_v8.sql` → **Run**. Kết quả cuối file: `db_version = 8`. Không đổi dữ liệu đang có.
2. Admin → Kỳ & nạp dữ liệu → **Merge code**: nạp file Mapping Channel của Commex hoặc file merge đã rà.

## Nâng cấp từ bản 6 (đang chạy)

1. Supabase → **SQL Editor** → dán toàn bộ `migration_v7.sql` → **Run**. Kết quả cuối file: `db_version = 7`. Không đổi dữ liệu đang có.
2. Admin → **Thành viên & giá**: tick **New launch** cho Qlaira; thêm 2 SKU Firialta đúng tên trong raw (chưa có giá thì để trống), tick New launch → Lưu.
3. Admin → Kỳ & nạp dữ liệu: nạp lại **Raw sales** từng team để app có danh mục khách hàng và tự điền kênh Gov / Priv / Clinic.
4. Làm tiếp phần Nâng cấp từ bản 7.

## Nâng cấp từ bản 5 (đang chạy)

Supabase → **SQL Editor** → dán toàn bộ `migration_v6.sql` → **Run**. Dữ liệu đang có thành team CVRM, ADMIN / RFFM xem cả 2 team. Kết quả cuối file: `db_version = 6`, danh sách team. Sau đó làm tiếp phần Nâng cấp từ bản 6.

## Nâng cấp từ bản 4 (đang chạy)

Supabase → **SQL Editor** → dán toàn bộ `migration_v5.sql` → **Run** (kết quả `db_version = 5`, `cot_moi = 2`), rồi chạy tiếp `migration_v6.sql`, `migration_v7.sql`, `migration_v8.sql`.

## Nâng cấp từ bản 3 (đang chạy)

Supabase → **SQL Editor** → dán toàn bộ `migration_v4.sql` → **Run** (kết quả cuối file: 8 dòng `scoped read` + 3 dòng `member read`), rồi chạy tiếp `migration_v5.sql`, `migration_v6.sql`, `migration_v7.sql`, `migration_v8.sql`. Không đổi dữ liệu, không cần nạp lại gì.

## Nâng cấp từ bản 1 hoặc 2 (đang chạy)

1. Supabase → **SQL Editor** → dán toàn bộ `migration_v3.sql` (đã gồm bản 2) → **Run**, sau đó chạy tiếp `migration_v4.sql`, `migration_v5.sql`, `migration_v6.sql`, `migration_v7.sql`, `migration_v8.sql`. Chạy lại nhiều lần không sao. Bước này giữ nguyên thành viên, giá, account, target, FC đã nhập và trạng thái nộp.
2. Mở app, Ctrl+Shift+R. Nếu còn thấy màn hình "Cần nâng cấp database" thì kiểm tra lại bước 1.
3. Vào Admin → Kỳ & nạp dữ liệu → **nạp lại Raw sales** (bản 2+ lưu sales theo tháng + số box) và **nạp file Target Allocation** của Bayer.
4. Vào Admin → FC lịch sử & chốt kỳ → nạp `3_FC_lich_su_Q3_2026.xlsx` để có ngay độ chính xác FC Q3'26.

## Cài mới

1. Tạo project Supabase (region Singapore).
2. **SQL Editor:** chạy `schema.sql`, nhớ sửa email + tên admin ở cuối file.
3. **Authentication → Providers → Email:** tắt *Allow new users to sign up*.
4. **Authentication → Users → Add user:** tạo tài khoản cho email admin, tick Auto Confirm.
5. **Project Settings → API:** copy Project URL + publishable (anon) key, dán vào `window.FC_CONFIG` trong `index.html`.
6. Đẩy `index.html` lên repo, bật **Settings → Pages** (branch `main`, `/ (root)`).
7. Quay lại Supabase → **Authentication → URL Configuration**, đặt Site URL = link GitHub Pages.

**Lưu ý:**
- Tuyệt đối không đưa *secret / service_role key* vào code.
- Email có sẵn của Supabase chỉ gửi được 2 email/giờ, nên admin tạo tài khoản kèm mật khẩu tạm trong Supabase. Lần đầu đăng nhập, người dùng phải đổi mật khẩu.

## Nạp dữ liệu (Admin → Kỳ & nạp dữ liệu)

Nạp theo thứ tự. Mỗi mục có nút *File mẫu*, và app tự dò cột theo tên tiêu đề. Chọn Team (CVRM hoặc WHC) ở header trước khi nạp giá, account, target, file FC: dữ liệu ghi cho team đó, không đụng team kia.

1. **Bảng giá & SKU:** Brand · SKU · Giá/box (VND) · New launch (tuỳ chọn: x cho SKU chưa có target)
2. **Danh sách account × SKU × MR:** REP Name · Cust Code · Cust Name · Brand · SKU · Sales ratio · Kênh. Nhận được cả sheet FC Input của file Excel v2.
3. **Raw sales** (mỗi team 1 ô: CVRM, WHC): file export Power BI để nguyên. App lưu theo tháng và tự lấy ngày hóa đơn mới nhất. Tick sẵn "Tự trừ sales mới vào FC": giữ FC quý từng dòng, phần sales vượt / thấp hơn FC tháng tự dời sang tháng còn lại (bản 4.5). Mỗi lần nạp, app cập nhật danh mục khách hàng và kênh Gov / Priv / Clinic dùng cho New launch (bản 4.9).
4. **Target:** file Target Allocation của Bayer (sheet Account, có cột REP: target theo MR), hoặc file đơn giản Cust Code · SKU · Target quý FC (VND) (chia theo Sales ratio)
5. **Merge code:** file Mapping Channel của Commex hoặc file mẫu (Merge Code · Merge Name · Customer Code). Nạp = thay toàn bộ.
6. **FC lịch sử** (tab FC lịch sử & chốt kỳ): Kỳ (vd 2026Q3) · REP Name · Cust Code · SKU · Sales ratio · FC tháng 1–3 (box)

## Quy trình mỗi quý

1. **Admin mở kỳ:** Admin → Kỳ & nạp dữ liệu → đổi Năm/Quý + hạn nộp → Lưu. App hỏi có chốt bản FC kỳ cũ không, chọn **Đồng ý**.
2. **Admin nạp dữ liệu:** raw sales mới nhất và target. Xem tab **Account thiếu** và **Phân bổ account → Đề xuất chờ duyệt**.
3. **MR nhập FC:** dùng *Điền theo gợi ý* rồi chỉnh, chọn lý do cho dòng gắn cờ, rồi **Nộp FC**.
4. **RFFM duyệt:** duyệt / trả lại ở Dashboard → Theo MR. Dùng **Copy nhắc nộp FC** để nhắc người chưa nộp.
5. **Trong quý:** nạp raw sales mỗi tuần. App tự trừ sales mới vào FC (giữ FC quý); MR chỉ sửa dòng có thay đổi về đặt hàng (xem dấu ↻). Theo dõi %Ach, gap vs target trên Dashboard.
6. **Hết hạn:** tick **Khóa nhập** → **Chốt bản FC** → **Xuất Excel** (sheet Demand plan gửi supply chain).

## Backlog (đề xuất các bản sau)

| Ưu tiên | Hạng mục | Lý do |
|---|---|---|
| Cao | Rolling forecast 2 quý (quý này + quý sau) | Supply chain cần tầm nhìn 3–6 tháng để đặt hàng nhập khẩu |
| Cao | Theo dõi thầu: số lượng trúng thầu còn lại, ngày hết hạn thầu theo BV × SKU | Dự báo kênh bệnh viện phụ thuộc thầu; FC nên bị chặn trên bởi quota thầu |
| Cao | Module launch Firialta: danh sách BV mục tiêu, trạng thái listing/HĐT, đường uptake | Sản phẩm mới không có lịch sử nên gợi ý thống kê không dùng được |
| Trung bình | Tồn kho tại BV / nhà phân phối (sell-in vs sell-out) | Tránh FC cao khi BV còn tồn nhiều |
| Trung bình | Phạm vi RFFM theo nhóm MR, phân quyền MR chỉ xem tổng của người khác | Khi team lớn hơn hoặc có nhiều RFFM |
| Trung bình | Lịch sử chỉnh sửa từng dòng ngay trên app (đọc từ fc_history) | Giải trình khi FC thay đổi lớn |
| Thấp | Đăng nhập Bayer SSO (Entra ID), nhắc nộp qua email/Teams | Cần IT hỗ trợ |
| Thấp | Tự lấy raw sales từ Power BI thay vì upload tay | Cần quyền API/dataset |
