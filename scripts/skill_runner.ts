import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
  "id": "136",
  "slug": "ads-shopee-search-discovery",
  "title": "Tối ưu Shopee Ads tìm kiếm từ khóa và quảng cáo khám phá",
  "description": "Thiết lập và tối ưu Shopee Ads (Quảng cáo Tìm kiếm sản phẩm, Tìm kiếm Shop và Quảng cáo Khám phá) theo cấu trúc từ khóa chính xác/mở rộng, kiểm soát ACOS/ROAS và tối ưu trang sản phẩm tăng tỷ lệ chuyển đổi.",
  "category": "Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin SKU & Biên lợi nhuận",
      "detail": "Giá bán, giá vốn, phí cố định + phí thanh toán + gói Freeship Xtra/Voucher Xtra để tính CIR tối đa cho phép."
    },
    {
      "field": "Trạng thái hiển thị sản phẩm",
      "detail": "Ảnh bìa (khung khuyến mãi), tiêu đề chuẩn SEO, số lượng đã bán và điểm đánh giá sao hiện tại."
    },
    {
      "field": "Bộ từ khóa ngành & Đối thủ",
      "detail": "Từ khóa chính, từ khóa ngách (long-tail) và mức giá thầu gợi ý trên Shopee Seller Center."
    },
    {
      "field": "Lịch sử Shopee Ads (nếu có)",
      "detail": "Báo cáo từ khóa 14-30 ngày gần nhất (Impressions, Clicks, CTR, Conversions, GMV, CIR)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Chuẩn hóa Listing sản phẩm trước khi đốt tiền chạy Ads",
      "actions": [
        "Tối ưu Ảnh bìa đầu tiên: rõ sản phẩm, chèn badge USP/Quà tặng/Freeship nổi bật nhưng không rối mắt để kéo CTR >= 2%-3%.",
        "Đảm bảo sản phẩm đã có ít nhất 5-10 đánh giá 5 sao kèm ảnh thật và chuẩn hóa tên sản phẩm chứa từ khóa tìm kiếm chính."
      ]
    },
    {
      "stepTitle": "Tính toán CIR hòa vốn và đặt mục tiêu ROAS",
      "actions": [
        "Tính CIR tối đa (Break-even CIR) = Biên lợi nhuận gộp trước quảng cáo (%). Ví dụ: lãi gộp sau phí sàn là 25% -> CIR hòa vốn = 25% (tương đương ROAS = 4.0).",
        "Đặt CIR mục tiêu an toàn (thường bằng 60%-75% CIR hòa vốn) để đảm bảo có lợi nhuận ròng hoặc chủ động chấp nhận hòa vốn cho SKU phễu."
      ]
    },
    {
      "stepTitle": "Thiết lập Quảng cáo Tìm kiếm Thủ công theo 2 lớp từ khóa",
      "actions": [
        "Nhóm từ khóa Ngách/Ý định cao (Long-tail, 3-5 từ): dùng khớp Chính xác (Exact Match) với giá thầu cạnh tranh để ăn đơn chuyển đổi cao, CIR thấp.",
        "Nhóm từ khóa Ngành rộng (Short-tail, 1-2 từ): dùng khớp Mở rộng (Broad Match) với giá thầu thấp hơn để lấy lưu lượng, sau đó lọc từ khóa sinh đơn chuyển sang Exact."
      ]
    },
    {
      "stepTitle": "Vận hành Quảng cáo Khám phá (Discovery Ads) và Shop Ads",
      "actions": [
        "Bật Discovery Ads cho các SKU đã có lượng bán tốt và ảnh bìa bắt mắt; đặt giá thầu thấp hơn Search Ads 30%-40% và theo dõi riêng tại vị trí 'Có thể bạn cũng thích'.",
        "Nếu là Shop Mall/Yêu thích, chạy thêm Shop Search Ads bằng từ khóa tên thương hiệu để bảo vệ khách hàng khỏi bị đối thủ cướp traffic."
      ]
    },
    {
      "stepTitle": "Tối ưu hàng tuần và chiến thuật ngày Sale lớn (Mega Day)",
      "actions": [
        "Cắt hoặc hạ thầu 30%-50% các từ khóa đã nhận >= 80-100 clicks nhưng 0 đơn hàng và CIR vượt xa ngưỡng hòa vốn.",
        "Trước ngày Sale lớn 3 ngày: tăng ngân sách và giá thầu 20%-30% cho các từ khóa Winning để giữ top vị trí khi lưu lượng tìm kiếm tăng đột biến."
      ]
    }
  ],
  "rules": [
    "CIR (Cost-to-Income Ratio) = (Chi phí quảng cáo / Doanh thu từ quảng cáo) * 100%. (CIR = 1 / ROAS).",
    "Break-even ROAS = 1 / (% Lợi nhuận gộp sau giá vốn và toàn bộ phí sàn Shopee).",
    "Ngưỡng lọc từ khóa lỗ: Clicks >= (1 / Tỷ lệ chuyển đổi trung bình của Shop) * 2 mà vẫn chưa phát sinh 1 đơn hàng."
  ],
  "pitfalls": [
    "Bật Quảng cáo Tự động cho hàng loạt SKU mới chưa có đánh giá sao nào, dẫn đến CTR thấp và giá thầu bị đẩy lên rất đắt.",
    "Đặt tất cả từ khóa ở chế độ Mở rộng (Broad) với giá thầu tối đa gợi ý của sàn, làm tiền chảy hết vào các từ khóa chung chung không ra đơn.",
    "Quên tính phí Freeship Xtra, Voucher Xtra và thuế vào công thức CIR hòa vốn nên tưởng ROAS 4 là lãi nhưng thực tế đang lỗ."
  ],
  "checklist": [
    "Bảng tính CIR hòa vốn và ROAS mục tiêu chi tiết sau khi trừ toàn bộ phí sàn Shopee.",
    "Danh sách bộ từ khóa phân tầng (Exact Match High-Intent vs Broad Match Discovery) kèm giá thầu khởi điểm.",
    "Checklist tối ưu trang sản phẩm (Ảnh bìa, Tiêu đề, Đánh giá, Voucher) trước khi bật Ads.",
    "Quy trình lọc từ khóa đốt tiền và điều chỉnh giá thầu chuẩn bị cho ngày Double Day."
  ]
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
