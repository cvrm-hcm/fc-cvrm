# DESIGN.md — FC Sale Team HCM

Nguồn: template BindWise (dashboard sản phẩm) + palette pastel đã duyệt ở mockup.
Mọi màn hình, mọi chart, mọi bảng phải theo file này. Thêm component mới thì thêm vào đây trước.

## 1. Nguyên tắc
- Nền xám xanh rất nhạt, card trắng bo lớn, không viền đậm, không đổ bóng nặng.
- Một màu nhấn duy nhất: navy. Đỏ chỉ dùng cho số âm / quá hạn, không dùng làm màu trang trí.
- Số là nhân vật chính: số lớn, đơn vị nhỏ màu nhạt bên cạnh, chú thích nhỏ bên dưới.
- Icon nét mảnh đặt trong vòng tròn. Nút, chip, thẻ lọc đều là viên thuốc (pill).
- Bảng là "tile trắng trong card": header đổ nền lavender (xem §5 Bảng), không tô màu riêng từng nhóm cột, dòng ngăn bằng đường mảnh.
- Chart dùng chung 3 màu dữ liệu + 1 màu target. Không dùng cam / xanh dương đậm cũ.

## 2. Token
| Token | Giá trị | Dùng cho |
|---|---|---|
| `--bg` | `#eef2f8` | nền trang, sidebar |
| `--card` | `#ffffff` | card cấp 1 |
| `--tile` | `#f4f6fa` | tile số, khối bên trong card |
| `--line` | `#e6eaf1` | viền tile/bảng |
| `--line2` | `#eef1f6` | đường ngăn dòng |
| `--ink` | `#16223a` | chữ chính, số |
| `--ink2` | `#4a5f86` | nhãn, chữ phụ |
| `--ink3` | `#5f6b84` | chú thích, chữ phụ nhỏ (4.50: đậm hơn để đạt tương phản AA 5.3:1 trên trắng) |
| `--acc` | `#284a84` | màu nhấn duy nhất (nav active, nút chính, cột đang chọn) |
| `--c-act` | `#1b3157` | dữ liệu chính: sales thực tế, FC (bar ngang) |
| `--c-fc` | `#8fb0e3` | FC còn lại / dự kiến |
| `--c-ly` | `#c9d8ee` | cùng kỳ / quá khứ |
| `--c-tgt` | `#d6479a` | target (vạch hồng) |
| `--good` | `#1f7a45` | tăng / đạt |
| `--mid` | `#c98a12` | gần đạt (thanh, chấm); chữ gần đạt dùng `--mid-ink #6f4700` |
| `--bad` | `#b3261e` | giảm / không đạt / quá hạn |
| Peach | bg `#fdf1e4`, nút `#f6c58f`, chữ `#4a2e0b` | card việc cần xử lý loại cảnh báo |
| Lavender | bg `#e9f0fb`, nút `#8fb0e3`, chữ `#10284f` | card việc cần xử lý loại thông tin |

Radius: card 24 · tile 18 · bảng 16 · input 12 · nút/chip 999 · icon tròn 50%.
Bóng: chỉ popup/modal `0 16px 48px rgba(27,49,87,.18)`. Card không bóng.

## 3. Chữ (Be Vietnam Pro)
| Vai | Cỡ / đậm |
|---|---|
| Tiêu đề card | 22px / 600, letter-spacing -0.3 |
| Tiêu đề trang (h2) | 24px / 600 |
| Tiêu đề khối trong card | 16px / 600 |
| Số lớn trong tile (cấp 1: tile tổng quan, KPI Tender / Listing / Risk / FC tuần) | 30px / 600, -0.6, kèm đơn vị 14px `--ink2`; điện thoại 20px |
| Số cấp 2 (dải KPI FC Input, thẻ việc cần xử lý, bộ lọc số) | 22px / 600; điện thoại 18px |
| Số hero (growth tổng quan) | 48px / 700 |
Chỉ 2 cấp số + hero. Không đặt cỡ số riêng cho từng tab.
| Nhãn tile | 14px / 400 `--ink2` |
| Thân | 14px |
| Header bảng | 12px / 600 `#34476b` trên nền lavender (§5) |
| Chú thích | 12.5px `--ink3` |
Số luôn `tabular-nums`.

## 3b. Đơn vị tiền (4.50, user chốt 06/12/2026)
- Số tổng (tile, hero, dòng mô tả, chuỗi copy gửi Zalo / họp): ≥ 1 tỷ ghi **tỷ** 1 số lẻ (47.4 tỷ), dưới 1 tỷ ghi **tr** (538 tr). Hàm `big` (chữ) / `bigU` (HTML, đơn vị nhỏ, rê chuột thấy VND đủ).
- Bảng chi tiết: **tr** cho mọi ô (`trU`), ghi "Đơn vị: tr VND" dưới bảng.
- VND đầy đủ chỉ ở tooltip, Excel, màn Thưởng (số tiền thưởng).
- Không trộn 2 kiểu trong cùng 1 khối.

## 4. Khung
- **Sidebar (≥1181px)**: tên app 19/700. Mỗi mục = vòng tròn icon 42px nền trắng viền `--line` + nhãn 15px `--ink2`. Active: vòng tròn tô `--acc`, icon trắng, nhãn `--acc` 600. Không tô cả hàng. Badge đỏ nhỏ cạnh nhãn. Cuối sidebar: thẻ Hạn FC tuần (tile trắng).
- **761–1180px**: sidebar 88px, chỉ vòng tròn + nhãn nhỏ dưới. Header 1 dòng: ô tìm thu thành nút kính lúp, ẩn tên / vai trò cạnh avatar.
- **Sidebar ≥1181px**: nhãn căn trái thẳng hàng, badge cùng dòng sau nhãn.
- **Header**: nền trong suốt. Chip kỳ/team = pill viền `--line` nền trắng. Ô tìm = icon kính lúp + chữ, nền trắng pill. Bên phải: nút tròn 40px viền (làm mới), chuông tròn có chấm đỏ, avatar tròn 40 + tên 14/600 + vai trò 12 `--ink3` + mũi tên xuống.
- **Điện thoại (≤760px)**: thanh tab đáy trắng, icon 22 + nhãn 11; active = icon trong vòng tròn `--acc` 30px.

## 5. Component
**Card**: nền trắng, radius 24, padding 22–24, không viền. Header card: tiêu đề trái, bên phải là bộ lọc dạng chữ có mũi tên (select không viền) hoặc nút pill viền "Xem ↗".

**Tile số**: nền `--tile`, radius 18, padding 16–18. Dòng 1: nhãn + `↗` góc phải (nếu bấm được). Dòng 2: số lớn + đơn vị. Dòng 3: 1–2 cặp nhãn/giá trị nhỏ, có chấm màu khi là chuỗi dữ liệu.

**Nút**
- Mặc định: pill viền 1px `#c9d3e3`, nền trắng, chữ `--ink`, cao 36.
- Chính: pill nền `--acc`, chữ trắng.
- Mềm (trong card việc): pill full-width nền peach / lavender theo loại card.
- Nguy hiểm: pill viền, chữ `--bad`.

**Chip / tab con / bộ lọc**: pill. Thường: chữ `--ink2`, nền trong. Active: nền trắng, viền 1.5px `--acc`, chữ `--acc` 600. Trên nền trắng của card thì thường = nền `--tile`.

**Ô "Việc cần xử lý" ở FC Input**: tile nền peach `#fdf1e4`, nhãn `#4a2e0b`, dòng việc màu `#8a3a12`, icon cảnh báo đỏ. Trên điện thoại nút Chi tiết nằm trong ô này.

**Card việc cần xử lý** (giống "News & Updates"): nền peach hoặc lavender, radius 20, icon trong vòng tròn trắng 40px, tiêu đề 15/600, mô tả 13px, nút mềm full-width dưới cùng.

**Hoạt động gần đây**: avatar tròn 40 chữ tắt nền `--tile`, tên 15/600, vai trò 12 `--ink3`, thời gian phải `--ink3`, mô tả 14. Ngăn bằng `--line2`.

**Bảng**: bọc trong khung trắng viền `--line` radius 16. Header `th` đổ nền lavender `#e9f0fb`, chữ 12px/600 `#34476b`, gạch dưới `#d5e0f2` (dễ nhận biết header); không tô màu riêng từng nhóm cột (phân biệt bằng chữ phụ). Dòng ngăn `--line2`. Dòng nhóm (account, kênh) nền `--tile` 600. Dòng tổng nền `#e9eef7` 700. Hover dòng `#f7f9fc`.

**Ô nhập trong bảng**: nền trắng, viền 1px `#d5dceb`, radius 10, focus viền `--acc` + vòng 3px `#dbe5f5`. Ô đã khoá: nền `--tile`, không viền.

**Badge số**: Growth = chữ màu + mũi tên, không nền. %Ach = thanh mảnh 4px + số (màu good/mid/bad). Trạng thái = pill nền nhạt chữ đậm cùng tông.

**Thông báo / banner**: radius 16, không viền, nền peach (cảnh báo) hoặc lavender (thông tin).

**Modal / popup**: nền trắng, radius 24, bóng popup. Không bật toast đè lên modal; số thứ tự (dòng 1/12) ghi trong tiêu đề modal.

**Lỗi lưu**: dải cố định nền `#fdecea`, viền `#f1b5ae`, chữ `#7d1f1f`, radius 16, nút Thử lại. Máy tính: đáy màn hình; điện thoại: ngay trên thanh tab. Giữ đến khi lưu lại được.

**Trạng thái listing** (thang navy theo tiến độ): chưa bắt đầu `#dfe4ec` · bắt đầu `--c-ly` · chờ `--c-fc` · đang xử lý `#3d5f99` chữ trắng · đã listing `--good` · từ chối `#c9524a`.

**Phân nhóm BV (New launch)**: Gov `#2f4f8f` · Priv `#0e8a7d` · Clinic `#8a5cc4` (nền nhạt cùng tông). Chỉ dùng ở tab New launch.

**Nút**: cao 36 (`.btn`), nút nhỏ trong bảng 30 (`.btn.sm`). Pill trạng thái chữ tối thiểu 12px.

**Bảng FC Input (máy tính)**: Lý do và Note chung 1 cột "Lý do · Note" (select trên, Note dưới); 1280–1480 tiêu đề Gr xuống 2 dòng; bảng không cuộn ngang ở 1280–1440.

**Bỏ duyệt / trả lại (4.53, user chốt 06/12/2026)**: FC chỉ còn 2 trạng thái: Chưa nộp (xám) · Đã nộp hh:mm (xanh `#e3f3ea` / `#1f7a45`); đã sửa sau khi nộp thì chip peach "đã sửa sau khi nộp". Không có nút Duyệt / Trả lại / Mở lại. Trong ô chọn MR: ○ = chưa nộp FC tuần (tuần trước trễ hoặc còn < 24 giờ tới hạn).

**FC tuần (4.53)**: 1 trang trả lời 3 câu của RFFM: ai nộp đúng giờ, FC đổi bao nhiêu so với mốc tuần trước, đổi ở MR / brand / account nào.
- Mốc tuần = FC chốt **17:00 ngày hạn**. Δ = số tuần này (chốt 17:00, hoặc số hiện tại nếu chưa tới 17:00) − chốt 17:00 tuần trước. Tuần đầu quý: "–".
- Thứ tự: chip tuần → 4 KPI (Nộp đúng giờ · Trễ / chưa nộp · FC chốt + %Ach + gap · Δ vs chốt trước, tách sửa số / sales khác) → tên MR trễ (giờ nộp, + số phút) / chưa nộp → chip lọc (Tất cả · FC giảm · Trễ/chưa nộp · Dưới 90%) → bảng MR → Δ theo brand (gập được) → Account đổi số (gập được) → chart FC qua các tuần.
- Bảng MR: Chốt trước · Chốt này · Δ (dòng dưới Δ%) · Sửa số · %Ach · Brand đổi nhiều nhất · Cả quý đúng/trễ/không. Mặc định sắp Δ tăng dần (giảm nhiều lên đầu); ▸ mở brand + account đổi số. Δ |v| < 0.5 tr hiện "0" xám.
- Nút: Copy Zalo (tin nhắn nhóm), Copy slide (TSV tr VND), Excel (MR · MR×brand · Brand · Account).

**Bảng By MR (4.53)**: chỉ số hiện tại vs target (Target · FC · %Ach FC · %Ach QTD · Gr · FY · Nhập FC), mặc định sắp %Ach QTD tăng dần, không còn trạng thái / Δ / nút duyệt. Điện thoại: thẻ từng MR (tên, FC, %Ach, Gr LYSP, %Ach QTD).

**Kênh New launch**: Tender `#2f4f8f` · Self-pay `#0e8a7d` · Clinic `#8a5cc4` · chưa gán `#b8c0cf`. Thẻ "Theo kênh × tháng": cột chồng theo tháng bên trái, bảng kênh → SKU bên phải, nút đổi Box / tr VND.

**Hộp thoại**: role dialog, Esc đóng (trừ hộp bắt chọn), Tab không ra ngoài, đóng thì trả focus.

## 6. Chart
- **Cột dọc** (theo tháng / theo quý): cột rộng 26–30, bo trên tròn 999, khe giữa cột 6–10. Act = `--c-act`, FC còn lại = `--c-fc` xếp chồng trên Act, cùng kỳ = `--c-ly` đứng cạnh. Target = vạch ngang hồng `--c-tgt` 2px, nhãn hồng. Nhãn trục = pill nhỏ; kỳ hiện tại = pill tô `--acc` chữ trắng, cột kỳ hiện tại có nền gradient nhạt `--tile` phía sau. Không kẻ lưới, chỉ 1 đường đáy `--line`.
- **Bar ngang** (theo brand / MR / kênh): nhãn căn phải bên trái, giá trị nhỏ phía trên thanh, thanh 10px bo tròn `--c-act` trên nền `#eef1f6`, target = vạch dọc hồng, bên phải là % hoặc số phụ. Gần đạt tô `--mid`, không đạt tô `--bad` chỉ khi bar thể hiện %Ach.
- **Waterfall (bridge)**: cùng kiểu bar ngang: Target `--c-ly`, vượt `--good`, gap `--bad`, FC `--c-act`.
- Chú thích (legend): chấm tròn 9px + chữ 12.5 `--ink2`.
- Tooltip: nền `--ink`, chữ trắng, radius 10.

## 6b. Điện thoại (≤760px) — theo mẫu SellRecord
Mỗi màn hình: 1 header · 1 lưới số · 1 hàng chip lọc · 1 danh sách card. Chi tiết mở trang riêng.
- **Header 1 hàng**: tên app trái; phải là nút tròn kính lúp (bấm mới hiện ô tìm), chuông, avatar. Dòng phụ nhỏ bên dưới: kỳ · team · ngày sales (chữ trơn, ngăn bằng chấm). Nút Làm mới nằm trong menu avatar.
- **Lưới KPI**: FC + Act. QTD 2 ô cạnh nhau, số 20px + đơn vị, 1 dòng ngữ cảnh; Target / Growth vào "Chi tiết" (đã có ở thanh Subtotal). Ô "Việc cần xử lý" chiếm cả hàng, nút Chi tiết nằm trong ô. Bảng trên điện thoại có bóng mờ mép phải khi còn cột.
- **Điện thoại xoay ngang / màn cảm ứng thấp (≤520px cao)**: ô nhập 16px, nút ≥40px, bảng không cuộn lồng trong khung, menu trái chừa tai thỏ.
- **Chip lọc cuộn ngang**: Cần làm (nền peach khi > 0) · Chưa nhập · Cần lý do · Lệch TB 2Q · Dòng có số · Tất cả. Không dùng select xếp chồng.
- **Card danh sách**: tên đậm 15px + dòng phụ xám; bên phải pill trạng thái (đỏ cần lý do / cam chưa nhập / xanh đã nhập) + số FC + %Ach; nút tròn mũi tên để thu gọn. Account đã xong tự thu gọn khi có > 3 account.
- **Pill trạng thái**: chấm / nền nhạt + chữ ngắn. Chi tiết dài (giờ, "có sửa sau submit") ẩn trên điện thoại, chỉ còn "· đã sửa".
- **Nút giữa thanh tab (FAB)**: tròn 50px nền `--acc`, viền trắng 4px, nhãn dưới. FC Input = Submit, Listing = Thêm BV; tab khác không có. Không dùng thanh Submit cố định khi đã có FAB.
- **Trang chi tiết**: modal chi tiết account / lịch sử listing mở full màn hình, header dính trên cùng với nút tròn quay lại.
- **Timeline**: vòng tròn 22px nối bằng đường 1.5px; bước đã qua tô `--acc` có dấu ✓ và ngày bên phải; bước kế tiếp viền `--acc` có quầng nhạt.
- **Line chart** (FC qua các tuần, 4.88): đường cong 3px `--acc`, chọn 1 brand thì theo `BR_DOT`; nền gradient 22% → 0; không chấm giữa, điểm cuối tô đặc + bong bóng giá trị; chạm hiện vạch dọc + số tuần + chênh so tuần trước; target vạch hồng đứt; lưới đứt rất mờ. Vẽ dần 0.95 giây, chỉ khi mở tab / đổi brand.
- **Chuyển động (4.88)**: 0.28–0.32 giây, `cubic-bezier(.22,1,.36,1)`, chỉ chạy khi người dùng bấm; luôn tắt theo prefers-reduced-motion.

## 7. Kiểm tra trước khi deploy
- `test_ui48.py` phải xanh (bảng FC không cuộn ngang 1280–1440, ô nhập đầu tiên trong màn hình đầu).
- Chụp desktop 1440 + 1024 + điện thoại 390 và 844×390 (is_mobile) cho: Dashboard (mọi sub-tab), FC Input (MR, admin), Listing, Tools, Admin, popup chi tiết account.
- Header bảng cùng 1 nền lavender. Không còn: header tô màu khác nhau theo nhóm cột, cột cam/xanh dương cũ, dòng Total nền xanh lá, viền trái màu ở thẻ, nút vuông góc, hàng nav tô cả khối.

**Bảng trên điện thoại (4.53.1, user 07/12/2026)**: dùng bảng thường (cuộn ngang, cột tên dính trái), không chuyển bảng thành thẻ.

## Tên SKU (4.85)
Chấm vuông bo 8px theo brand (`BR_DOT`) + tên gọn 14/600. Quota 11.5px `--ink3`, không nền; đỏ khi hết quota, nâu khi RR cao / sắp hết hạn. Màu brand chỉ dùng cho chấm, không tô chữ hay nền.

## Trình chiếu, nhật ký, tổng kết (4.89)
- Trình chiếu: thẻ trắng bo 18, %Ach 34–70px theo khung nhìn, màu brand chỉ ở thanh. Nhật ký account: chấm 9px theo loại (FC `--acc`, note cam, listing xanh ngọc, thầu tím). Nút Hoàn tác: viên tối `--ink`, trên thanh tab, ẩn khi đang gõ trên điện thoại.

## Dọn giao diện (4.91, thay các quy định bo góc cũ)
- Bo góc: nhãn 6 · nút, ô chọn, tab, chip lọc 10 · ô số, bảng, note 12 · thẻ 16 · hộp thoại 18. Tròn chỉ còn avatar, icon menu và số báo.
- %Ach: `achHtml(a)` / `achMark(a)`, icon tròn 15px (điện thoại 13px), xanh `--good`, cam #c77700, đỏ `--bad`. Không dùng thanh nhỏ trong bảng.
- Danh sách việc: nền trắng, kẻ mảnh, màu chỉ ở icon. Nhãn tín hiệu: chỉ mức Cao viền đỏ.

## Giao diện kính (5.1) — Dashboard, Tools, Admin
- Lớp CSS cuối file, chỉ chạy khi có `body.gz` (bật) và `body.gzs` (tab đang mở thuộc 3 mục trên). Không sửa quy tắc cũ, tắt là về đúng giao diện 5.0.
- **Khối số chính `.hx`**: nền navy `#1e3762 → #284a84 → #35619f`, 1 số 46–52px / 700, thanh 9px trắng, 3 ô `.ovt` nền trắng 12% viền trắng 28%. Chữ màu trên navy: tăng `#a9efc4`, giảm `#ffc4bb`, cần chú ý `#ffdf9a`.
- **Điện thoại**: header + tiêu đề + tab con nằm trên vùng navy, chiều cao do `gzZone()` đo, thẻ đầu đè lên mép. Thẻ trắng đặc.
- **Làm mờ (backdrop-filter)** chỉ ở thanh menu và hộp thoại. Không dùng cho thẻ, bảng, ô nhập (cuộn giật trên máy yếu).
- Màu %Ach giữ nguyên nghĩa; không thêm màu chủ đề.
