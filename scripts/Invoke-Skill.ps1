<#
.SYNOPSIS
PowerShell runner for standalone skill repository seo-content-pruning-refresh-playbook.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/seo-content-pruning-refresh-playbook'
)

$ErrorActionPreference = 'Stop'
$SkillId = '308'
$SkillSlug = 'seo-content-pruning-refresh-playbook'
$RepoUrl = 'https://github.com/vbc-official/seo-content-pruning-refresh-playbook.git'

$RequiredInputs = @(
    @{ Field = '12-16 Month Performance Data'; Detail = 'Google Search Console clicks/impressions/position trends and GA4 organic sessions + conversions per URL.' },
    @{ Field = 'Backlink & Authority Metrics'; Detail = 'Referring domains count per URL from Ahrefs, Semrush, or Search Console Links report.' },
    @{ Field = 'URL Publication & Update Dates'; Detail = 'CMS inventory showing publish dates, last modified dates, word counts, and categories.' },
    @{ Field = 'Current Product & Positioning Notes'; Detail = 'Updated features, pricing, screenshots, and deprecated offerings that must be reflected.' }
)
$Checklist = @(
    'Complete URL Audit Matrix with Keep / Refresh / Consolidate / Prune decisions and rationale.',
    '301 redirect and internal-link cleanup map for all consolidated and pruned URLs.',
    'Refresh briefs for top 10-20 high-upside decaying pages.',
    '90-day post-audit tracking dashboard measuring click recovery and indexed-page efficiency.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Auditing Content Decay, Pruning Dead Pages, and Refreshing Winners'
            Category = 'SEO, Content & Copywriting'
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
