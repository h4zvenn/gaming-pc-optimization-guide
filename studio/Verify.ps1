$ErrorActionPreference = 'Stop'
Push-Location (Split-Path -Parent $PSScriptRoot)
try {
    python -m unittest discover -s studio/tests -v
    if ($LASTEXITCODE -ne 0) { throw 'Storage tests failed.' }
    node studio/tests/test_blocks.cjs
    if ($LASTEXITCODE -ne 0) { throw 'Block tests failed.' }
    foreach ($file in (Get-ChildItem studio -Filter '*.js')) {
        node --check $file.FullName
        if ($LASTEXITCODE -ne 0) { throw "Syntax failed: $file" }
    }
    bundle exec jekyll build --destination _site
    if ($LASTEXITCODE -ne 0) { throw 'Jekyll build failed.' }
    git status --short
    git --no-pager diff --stat HEAD -- site
    Write-Host 'Review tracked and untracked files, then create a content PR. Nothing was staged or published.'
} finally { Pop-Location }
