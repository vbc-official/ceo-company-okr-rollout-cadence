<#
.SYNOPSIS
PowerShell runner for standalone skill repository ceo-company-okr-rollout-cadence.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ceo-company-okr-rollout-cadence'
)

$ErrorActionPreference = 'Stop'
$SkillId = '477'
$SkillSlug = 'ceo-company-okr-rollout-cadence'
$RepoUrl = 'https://github.com/vbc-official/ceo-company-okr-rollout-cadence.git'

$RequiredInputs = @(
    @{ Field = 'Định hướng chiến lược năm (OGSM/Kế hoạch năm)'; Detail = 'Các ưu tiên chiến lược của năm làm đầu vào cho OKR quý.' },
    @{ Field = 'Cơ cấu tổ chức & Danh sách các nhóm'; Detail = 'Các khối, phòng ban, nhóm dự án liên chức năng và người đứng đầu từng đơn vị.' },
    @{ Field = 'Hiện trạng cơ chế lương thưởng'; Detail = 'Cách tính thưởng quý/năm hiện tại để thiết kế ranh giới hợp lý giữa OKR và đánh giá lương.' },
    @{ Field = 'Công cụ theo dõi dự kiến'; Detail = 'Bảng tính tập trung hoặc phần mềm quản trị OKR để cập nhật tiến độ công khai.' }
)
$Checklist = @(
    'Tài liệu Hướng dẫn triển khai OKR nội bộ (OKR Playbook) dài 3-5 trang.',
    'Bộ OKR cấp Công ty và các phòng ban cho quý hiện tại đã được rà soát chuẩn hóa.',
    'Mẫu biên bản Check-in hàng tuần (Confidence level + Blockers + Priorities).',
    'Bảng chấm điểm OKR cuối quý và báo cáo bài học kinh nghiệm (Retrospective).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Triển khai hệ thống mục tiêu OKR toàn công ty và nhịp kiểm tra quý'
            Category = 'Chiến lược CEO, Quản trị & Khởi nghiệp'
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
