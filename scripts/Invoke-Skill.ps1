<#
.SYNOPSIS
PowerShell runner for standalone skill repository ads-shopee-search-discovery.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ads-shopee-search-discovery'
)

$ErrorActionPreference = 'Stop'
$SkillId = '136'
$SkillSlug = 'ads-shopee-search-discovery'
$RepoUrl = 'https://github.com/vbc-official/ads-shopee-search-discovery.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin SKU & Biên lợi nhuận'; Detail = 'Giá bán, giá vốn, phí cố định + phí thanh toán + gói Freeship Xtra/Voucher Xtra để tính CIR tối đa cho phép.' },
    @{ Field = 'Trạng thái hiển thị sản phẩm'; Detail = 'Ảnh bìa (khung khuyến mãi), tiêu đề chuẩn SEO, số lượng đã bán và điểm đánh giá sao hiện tại.' },
    @{ Field = 'Bộ từ khóa ngành & Đối thủ'; Detail = 'Từ khóa chính, từ khóa ngách (long-tail) và mức giá thầu gợi ý trên Shopee Seller Center.' },
    @{ Field = 'Lịch sử Shopee Ads (nếu có)'; Detail = 'Báo cáo từ khóa 14-30 ngày gần nhất (Impressions, Clicks, CTR, Conversions, GMV, CIR).' }
)
$Checklist = @(
    'Bảng tính CIR hòa vốn và ROAS mục tiêu chi tiết sau khi trừ toàn bộ phí sàn Shopee.',
    'Danh sách bộ từ khóa phân tầng (Exact Match High-Intent vs Broad Match Discovery) kèm giá thầu khởi điểm.',
    'Checklist tối ưu trang sản phẩm (Ảnh bìa, Tiêu đề, Đánh giá, Voucher) trước khi bật Ads.',
    'Quy trình lọc từ khóa đốt tiền và điều chỉnh giá thầu chuẩn bị cho ngày Double Day.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Tối ưu Shopee Ads tìm kiếm từ khóa và quảng cáo khám phá'
            Category = 'Quảng cáo Trả phí Đa kênh (Paid Ads & Growth)'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
