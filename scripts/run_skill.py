#!/usr/bin/env python3
"""Python runner and input validator for ads-shopee-search-discovery."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
