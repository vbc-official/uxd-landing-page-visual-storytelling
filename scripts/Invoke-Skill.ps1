<#
.SYNOPSIS
PowerShell runner for standalone skill repository uxd-landing-page-visual-storytelling.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/uxd-landing-page-visual-storytelling'
)

$ErrorActionPreference = 'Stop'
$SkillId = '293'
$SkillSlug = 'uxd-landing-page-visual-storytelling'
$RepoUrl = 'https://github.com/vbc-official/uxd-landing-page-visual-storytelling.git'

$RequiredInputs = @(
    @{ Field = 'Target Audience & Pain Point'; Detail = 'Primary visitor persona, their current alternative, and top desired outcome.' },
    @{ Field = 'Primary & Secondary CTAs'; Detail = 'Main conversion goal (Start free trial, Book demo) and low-friction fallback (Watch 2-min demo).' },
    @{ Field = 'Proof Assets'; Detail = 'Customer logos, quantified metrics, case studies, G2/review badges, or security certifications.' },
    @{ Field = 'Visual Assets'; Detail = 'Product screenshots, short looping demos, or architectural diagrams.' }
)
$Checklist = @(
    'Full-page narrative wireframe from Hero to Closing CTA with section-by-section goals.',
    'Above-the-fold copy & visual composition passing the 5-second clarity check on 1280x720 and 375x812.',
    'Proof placement map pairing logos, metrics, and attributed testimonials with conversion points.',
    'Performance & asset checklist (hero image LCP optimization, legible UI crops, zero auto-playing noisy video).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Structuring Above-the-Fold Hero Sections and Proof Hierarchy'
            Category = 'UI/UX & Design Systems'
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
