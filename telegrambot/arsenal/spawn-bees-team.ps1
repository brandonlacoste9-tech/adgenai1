# Bee's Tech Team - OpenClaw Multi-Agent Installer
# Spawns both the Sales Agent and the Research Agent.

$TargetDir = Join-Path $env:USERPROFILE ".openclaw\workspace\skills"
if (-not (Test-Path $TargetDir)) {
    New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
}

$Skills = @("bees_ai_solutions", "bees_researcher")

foreach ($SkillName in $Skills) {
    Write-Host "🚀 Spawning agent: $SkillName..." -ForegroundColor Cyan
    $Source = (Get-Item -Path ".\openclaw\skills\$SkillName").FullName
    $Target = Join-Path $TargetDir $SkillName

    if (Test-Path $Target) {
        Remove-Item -Path $Target -Recurse -Force
    }
    
    Copy-Item -Path $Source -Destination $Target -Recurse
    Write-Host "✅ Agent $SkillName is now online at $Target" -ForegroundColor Green
}

Write-Host "`n✨ Your Multi-Agent Team is ready!" -ForegroundColor Yellow
Write-Host "🔔 Run 'openclaw gateway restart' to see them in action." -ForegroundColor Green
