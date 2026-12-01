param([Parameter(Mandatory)][string]$Title)
$ErrorActionPreference = 'Stop'
Push-Location (Split-Path -Parent $PSScriptRoot)
try {
    $branch = git branch --show-current
    if ($LASTEXITCODE -ne 0 -or $branch -notmatch '^content/[a-zA-Z0-9._/-]+$') {
        throw 'Use a dedicated content/ branch. Do not publish from main or the Studio development branch.'
    }
    $status = git status --porcelain
    if ($LASTEXITCODE -ne 0 -or $status) { throw 'Review and commit selected files first; working tree must be clean.' }
    & "$PSScriptRoot/Verify.ps1"
    git --no-pager log --oneline origin/main..HEAD
    if ($LASTEXITCODE -ne 0) { throw 'Cannot compare with origin/main.' }
    git --no-pager diff --stat origin/main...HEAD
    if ($LASTEXITCODE -ne 0) { throw 'Cannot compare changes.' }
    if ((Read-Host "Push $branch and open a draft PR? Type PUBLISH") -cne 'PUBLISH') { return }
    git push -u origin $branch
    if ($LASTEXITCODE -ne 0) { throw 'Push failed.' }
    gh pr create --draft --base main --head $branch --title $Title --body 'Content update: review sources, links, screenshots and CI before merge.'
    if ($LASTEXITCODE -ne 0) { throw 'PR creation failed; the branch may already have been pushed.' }
} finally { Pop-Location }
