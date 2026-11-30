# DESIGN.md — FC Sale Team HCM

Nguồn: template BindWise (dashboard sản phẩm) + palette pastel đã duyệt ở mockup.
Mọi màn hình, mọi chart, mọi bảng phải theo file này. Thêm component mới thì thêm vào đây trước.

## 1. Nguyên tắc
- Nền xám xanh rất nhạt, card trắng bo lớn, không viền đậm, không đổ bóng nặng.
- Một màu nhấn duy nhất: navy. Đỏ chỉ dùng cho số âm / quá hạn, không dùng làm màu trang trí.
- Số là nhân vật chính: số lớn, đơn vị nhỏ màu nhạt bên cạnh, chú thích nhỏ bên dưới.
- Icon nét mảnh đặt trong vòng tròn. Nút, chip, thẻ lọc đều là viên thuốc (pill).
- Bảng là "tile trắng trong card": header chữ xám, không tô màu cột, dòng ngăn bằng đường mảnh.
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
| `--ink3` | `#8792a8` | chú thích, header bảng |
| `--acc` | `#284a84` | màu nhấn duy nhất (nav active, nút chính, cột đang chọn) |
| `--c-act` | `#1b3157` | dữ liệu chính: sales thực tế, FC (bar ngang) |
| `--c-fc` | `#8fb0e3` | FC còn lại / dự kiến |
| `--c-ly` | `#c9d8ee` | cùng kỳ / quá khứ |
| `--c-tgt` | `#d6479a` | target (vạch hồng) |
| `--good` | `#1f7a45` | tăng / đạt |
| `--mid` | `#9a5b00` | gần đạt |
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
| Số lớn trong tile | 32px / 600, -0.8, kèm đơn vị 14px `--ink2` |
| Số hero | 48px / 700 |
| Nhãn tile | 14px / 400 `--ink2` |
| Thân | 14px |
| Header bảng | 12px / 500 `--ink3` |
| Chú thích | 12.5px `--ink3` |
Số luôn `tabular-nums`.

## 4. Khung
- **Sidebar (≥1181px)**: tên app 19/700. Mỗi mục = vòng tròn icon 42px nền trắng viền `--line` + nhãn 15px `--ink2`. Active: vòng tròn tô `--acc`, icon trắng, nhãn `--acc` 600. Không tô cả hàng. Badge đỏ nhỏ cạnh nhãn. Cuối sidebar: thẻ Hạn FC tuần (tile trắng).
- **761–1180px**: sidebar 88px, chỉ vòng tròn + nhãn nhỏ dưới.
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

**Card việc cần xử lý** (giống "News & Updates"): nền peach hoặc lavender, radius 20, icon trong vòng tròn trắng 40px, tiêu đề 15/600, mô tả 13px, nút mềm full-width dưới cùng.

**Hoạt động gần đây**: avatar tròn 40 chữ tắt nền `--tile`, tên 15/600, vai trò 12 `--ink3`, thời gian phải `--ink3`, mô tả 14. Ngăn bằng `--line2`.

**Bảng**: bọc trong khung trắng viền `--line` radius 16. Header `th` đổ nền lavender `#e9f0fb`, chữ 12px/600 `#34476b`, gạch dưới `#d5e0f2` (dễ nhận biết header); không tô màu riêng từng nhóm cột (phân biệt bằng chữ phụ). Dòng ngăn `--line2`. Dòng nhóm (account, kênh) nền `--tile` 600. Dòng tổng nền `#e9eef7` 700. Hover dòng `#f7f9fc`.

**Ô nhập trong bảng**: nền trắng, viền 1px `#d5dceb`, radius 10, focus viền `--acc` + vòng 3px `#dbe5f5`. Ô đã khoá: nền `--tile`, không viền.

**Badge số**: Growth = chữ màu + mũi tên, không nền. %Ach = thanh mảnh 4px + số (màu good/mid/bad). Trạng thái = pill nền nhạt chữ đậm cùng tông.

**Thông báo / banner**: radius 16, không viền, nền peach (cảnh báo) hoặc lavender (thông tin).

**Modal / popup**: nền trắng, radius 24, bóng popup.

## 6. Chart
- **Cột dọc** (theo tháng / theo quý): cột rộng 26–30, bo trên tròn 999, khe giữa cột 6–10. Act = `--c-act`, FC còn lại = `--c-fc` xếp chồng trên Act, cùng kỳ = `--c-ly` đứng cạnh. Target = vạch ngang hồng `--c-tgt` 2px, nhãn hồng. Nhãn trục = pill nhỏ; kỳ hiện tại = pill tô `--acc` chữ trắng, cột kỳ hiện tại có nền gradient nhạt `--tile` phía sau. Không kẻ lưới, chỉ 1 đường đáy `--line`.
- **Bar ngang** (theo brand / MR / kênh): nhãn căn phải bên trái, giá trị nhỏ phía trên thanh, thanh 10px bo tròn `--c-act` trên nền `#eef1f6`, target = vạch dọc hồng, bên phải là % hoặc số phụ. Gần đạt tô `--mid`, không đạt tô `--bad` chỉ khi bar thể hiện %Ach.
- **Waterfall (bridge)**: cùng kiểu bar ngang: Target `--c-ly`, vượt `--good`, gap `--bad`, FC `--c-act`.
- Chú thích (legend): chấm tròn 9px + chữ 12.5 `--ink2`.
- Tooltip: nền `--ink`, chữ trắng, radius 10.

## 6b. Điện thoại (≤760px) — theo mẫu SellRecord
Mỗi màn hình: 1 header · 1 lưới số · 1 hàng chip lọc · 1 danh sách card. Chi tiết mở trang riêng.
- **Header 1 hàng**: tên app trái; phải là nút tròn kính lúp (bấm mới hiện ô tìm), chuông, avatar. Dòng phụ nhỏ bên dưới: kỳ · team · ngày sales (chữ trơn, ngăn bằng chấm). Nút Làm mới nằm trong menu avatar.
- **Lưới KPI 2×2**: các ô cao bằng nhau, nhãn nhỏ, số 19px + đơn vị, 1 dòng ngữ cảnh. Ô "Việc cần xử lý" chiếm cả hàng.
- **Chip lọc cuộn ngang**: Cần làm (nền peach khi > 0) · Chưa nhập · Cần lý do · Lệch TB 2Q · Dòng có số · Tất cả. Không dùng select xếp chồng.
- **Card danh sách**: tên đậm 15px + dòng phụ xám; bên phải pill trạng thái (đỏ cần lý do / cam chưa nhập / xanh đã nhập) + số FC + %Ach; nút tròn mũi tên để thu gọn. Account đã xong tự thu gọn khi có > 3 account.
- **Pill trạng thái**: chấm / nền nhạt + chữ ngắn. Chi tiết dài (giờ, "có sửa sau submit") ẩn trên điện thoại, chỉ còn "· đã sửa".
- **Nút giữa thanh tab (FAB)**: tròn 50px nền `--acc`, viền trắng 4px, nhãn dưới. FC Input = Submit, Listing = Thêm BV; tab khác không có. Không dùng thanh Submit cố định khi đã có FAB.
- **Trang chi tiết**: modal chi tiết account / lịch sử listing mở full màn hình, header dính trên cùng với nút tròn quay lại.
- **Timeline**: vòng tròn 22px nối bằng đường 1.5px; bước đã qua tô `--acc` có dấu ✓ và ngày bên phải; bước kế tiếp viền `--acc` có quầng nhạt.
- **Line chart** (FC qua các tuần): đường `--acc` 2.5px, chấm trắng viền, điểm cuối tô đặc + bong bóng giá trị; target vạch hồng đứt; lưới đứt rất mờ.

## 7. Kiểm tra trước khi deploy
- Chụp desktop 1440 + điện thoại 390 (is_mobile) cho: Dashboard (mọi sub-tab), FC Input (MR, admin), Listing, Tools, Admin, popup chi tiết account.
- Header bảng cùng 1 nền lavender. Không còn: header tô màu khác nhau theo nhóm cột, cột cam/xanh dương cũ, dòng Total nền xanh lá, viền trái màu ở thẻ, nút vuông góc, hàng nav tô cả khối.
