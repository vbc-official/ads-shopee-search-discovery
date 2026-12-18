# Tối ưu Shopee Ads tìm kiếm từ khóa và quảng cáo khám phá

> **Nhóm chuyên môn:** Quảng cáo Trả phí Đa kênh (Paid Ads & Growth) | **Kho độc lập:** `vbc-official/ads-shopee-search-discovery` | **Giấy phép:** MIT

Thiết lập và tối ưu Shopee Ads (Quảng cáo Tìm kiếm sản phẩm, Tìm kiếm Shop và Quảng cáo Khám phá) theo cấu trúc từ khóa chính xác/mở rộng, kiểm soát ACOS/ROAS và tối ưu trang sản phẩm tăng tỷ lệ chuyển đổi.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Tối ưu Shopee Ads tìm kiếm từ khóa và quảng cáo khám phá** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Gian hàng Shopee cần đẩy doanh số SKU mới, chiếm vị trí top tìm kiếm từ khóa ngành hoặc bứt phá doanh thu trong các ngày Double Day (9.9, 10.10, 11.11, 12.12).
- Chạy Shopee Ads nhưng chi phí quảng cáo chiếm tỷ trọng quá cao (CIR/ACOS vượt biên lợi nhuận) mà đơn hàng không tăng tương xứng.
- Phân vân giữa việc chạy đấu thầu Tự động (GMV Max trên Shopee) hay đấu thầu Thủ công kiểm soát từng từ khóa.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `ads-shopee-search-discovery` để thực hiện: Tối ưu Shopee Ads tìm kiếm từ khóa và quảng cáo khám phá."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Tối ưu Shopee Ads tìm kiếm từ khóa và quảng cáo khám phá."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Tối ưu Shopee Ads tìm kiếm từ khóa và quảng cáo khám phá."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Hệ thống Shopee Ads: Product Search Ads (Tìm kiếm sản phẩm), Shop Search Ads (Tìm kiếm Shop - yêu cầu Shop Yêu thích/Mall), Discovery Ads (Khám phá tại Gợi ý hôm nay & Có thể bạn cũng thích).
- Cơ chế xếp hạng Shopee Ads: Điểm chất lượng (Chất lượng sản phẩm, Lịch sử CTR/CR, Đánh giá sao, Tỷ lệ phản hồi chat) x Giá thầu CPC.
- Các chỉ số chuẩn sàn TMĐT: CIR (Cost-to-Income Ratio = Chi phí Ads / GMV Ads) và ROAS (GMV Ads / Chi phí Ads).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin SKU & Biên lợi nhuận** | Giá bán, giá vốn, phí cố định + phí thanh toán + gói Freeship Xtra/Voucher Xtra để tính CIR tối đa cho phép. |
| **Trạng thái hiển thị sản phẩm** | Ảnh bìa (khung khuyến mãi), tiêu đề chuẩn SEO, số lượng đã bán và điểm đánh giá sao hiện tại. |
| **Bộ từ khóa ngành & Đối thủ** | Từ khóa chính, từ khóa ngách (long-tail) và mức giá thầu gợi ý trên Shopee Seller Center. |
| **Lịch sử Shopee Ads (nếu có)** | Báo cáo từ khóa 14-30 ngày gần nhất (Impressions, Clicks, CTR, Conversions, GMV, CIR). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin SKU & Biên lợi nhuận": "<Giá bán, giá vốn, phí cố định + phí thanh toán +>",
  "Trạng thái hiển thị sản phẩm": "<Ảnh bìa (khung khuyến mãi), tiêu đề chuẩn SEO, s>",
  "Bộ từ khóa ngành & Đối thủ": "<Từ khóa chính, từ khóa ngách (long-tail) và mức >",
  "Lịch sử Shopee Ads (nếu có)": "<Báo cáo từ khóa 14-30 ngày gần nhất (Impressions>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Chuẩn hóa Listing sản phẩm trước khi đốt tiền chạy Ads
  - Tối ưu Ảnh bìa đầu tiên: rõ sản phẩm, chèn badge USP/Quà tặng/Freeship nổi bật nhưng không rối mắt để kéo CTR >= 2%-3%.
  - Đảm bảo sản phẩm đã có ít nhất 5-10 đánh giá 5 sao kèm ảnh thật và chuẩn hóa tên sản phẩm chứa từ khóa tìm kiếm chính.

### Bước 2: Tính toán CIR hòa vốn và đặt mục tiêu ROAS
  - Tính CIR tối đa (Break-even CIR) = Biên lợi nhuận gộp trước quảng cáo (%). Ví dụ: lãi gộp sau phí sàn là 25% -> CIR hòa vốn = 25% (tương đương ROAS = 4.0).
  - Đặt CIR mục tiêu an toàn (thường bằng 60%-75% CIR hòa vốn) để đảm bảo có lợi nhuận ròng hoặc chủ động chấp nhận hòa vốn cho SKU phễu.

### Bước 3: Thiết lập Quảng cáo Tìm kiếm Thủ công theo 2 lớp từ khóa
  - Nhóm từ khóa Ngách/Ý định cao (Long-tail, 3-5 từ): dùng khớp Chính xác (Exact Match) với giá thầu cạnh tranh để ăn đơn chuyển đổi cao, CIR thấp.
  - Nhóm từ khóa Ngành rộng (Short-tail, 1-2 từ): dùng khớp Mở rộng (Broad Match) với giá thầu thấp hơn để lấy lưu lượng, sau đó lọc từ khóa sinh đơn chuyển sang Exact.

### Bước 4: Vận hành Quảng cáo Khám phá (Discovery Ads) và Shop Ads
  - Bật Discovery Ads cho các SKU đã có lượng bán tốt và ảnh bìa bắt mắt; đặt giá thầu thấp hơn Search Ads 30%-40% và theo dõi riêng tại vị trí 'Có thể bạn cũng thích'.
  - Nếu là Shop Mall/Yêu thích, chạy thêm Shop Search Ads bằng từ khóa tên thương hiệu để bảo vệ khách hàng khỏi bị đối thủ cướp traffic.

### Bước 5: Tối ưu hàng tuần và chiến thuật ngày Sale lớn (Mega Day)
  - Cắt hoặc hạ thầu 30%-50% các từ khóa đã nhận >= 80-100 clicks nhưng 0 đơn hàng và CIR vượt xa ngưỡng hòa vốn.
  - Trước ngày Sale lớn 3 ngày: tăng ngân sách và giá thầu 20%-30% cho các từ khóa Winning để giữ top vị trí khi lưu lượng tìm kiếm tăng đột biến.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- CIR (Cost-to-Income Ratio) = (Chi phí quảng cáo / Doanh thu từ quảng cáo) * 100%. (CIR = 1 / ROAS).
- Break-even ROAS = 1 / (% Lợi nhuận gộp sau giá vốn và toàn bộ phí sàn Shopee).
- Ngưỡng lọc từ khóa lỗ: Clicks >= (1 / Tỷ lệ chuyển đổi trung bình của Shop) * 2 mà vẫn chưa phát sinh 1 đơn hàng.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Bật Quảng cáo Tự động cho hàng loạt SKU mới chưa có đánh giá sao nào, dẫn đến CTR thấp và giá thầu bị đẩy lên rất đắt.
- [!] Đặt tất cả từ khóa ở chế độ Mở rộng (Broad) với giá thầu tối đa gợi ý của sàn, làm tiền chảy hết vào các từ khóa chung chung không ra đơn.
- [!] Quên tính phí Freeship Xtra, Voucher Xtra và thuế vào công thức CIR hòa vốn nên tưởng ROAS 4 là lãi nhưng thực tế đang lỗ.

### Checklist đầu ra bắt buộc
- [ ] Bảng tính CIR hòa vốn và ROAS mục tiêu chi tiết sau khi trừ toàn bộ phí sàn Shopee.
- [ ] Danh sách bộ từ khóa phân tầng (Exact Match High-Intent vs Broad Match Discovery) kèm giá thầu khởi điểm.
- [ ] Checklist tối ưu trang sản phẩm (Ảnh bìa, Tiêu đề, Đánh giá, Voucher) trước khi bật Ads.
- [ ] Quy trình lọc từ khóa đốt tiền và điều chỉnh giá thầu chuẩn bị cho ngày Double Day.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/ads-shopee-search-discovery.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\ads-shopee-search-discovery` (Windows) hoặc `~/.gemini/config/plugins/ads-shopee-search-discovery` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/ads-shopee-search-discovery/` vào `.agents/skills/ads-shopee-search-discovery` hoặc `.claude/skills/ads-shopee-search-discovery`.

### Cấu trúc tệp trong Repository
```text
ads-shopee-search-discovery/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/ads-shopee-search-discovery/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
