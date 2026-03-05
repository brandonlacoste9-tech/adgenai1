# QWORKS OpenClaw Skill Installer for Windows (PowerShell)
# Installs Bee's AI Solutions to your local OpenClaw gateway.

$SkillSource = (Get-Item -Path ".\openclaw\skills\bees_ai_solutions").FullName
$SkillTargetDir = Join-Path $env:USERPROFILE ".openclaw\skills"
$SkillTarget = Join-Path $SkillTargetDir "bees_ai_solutions"

# Ensure the OpenClaw target directory exists
if (-not (Test-Path $SkillTargetDir)) {
    New-Item -ItemType Directory -Path $SkillTargetDir -Force | Out-Null
    Write-Host "📂 Created OpenClaw skills directory: $SkillTargetDir" -ForegroundColor Green
}

# Clean up existing install if any
if (Test-Path $SkillTarget) {
    Remove-Item -Path $SkillTarget -Recurse -Force
    Write-Host "♻️  Removing old installation..." -ForegroundColor Yellow
}

# Copy the skill
Copy-Item -Path $SkillSource -Destination $SkillTarget -Recurse
Write-Host "✅ Skill 'bees_ai_solutions' installed to: $SkillTarget" -ForegroundColor Green
Write-Host "🚀 Run 'openclaw gateway restart' to apply changes." -ForegroundColor Cyan
