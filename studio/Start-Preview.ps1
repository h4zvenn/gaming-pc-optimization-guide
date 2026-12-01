$ErrorActionPreference = 'Stop'
Push-Location (Split-Path -Parent $PSScriptRoot)
try {
    if (-not (Get-Command bundle -ErrorAction SilentlyContinue)) {
        throw 'Ruby and Bundler are required. Install Ruby with Devkit and run bundle install.'
    }
    bundle check
    if ($LASTEXITCODE -ne 0) { throw 'Run bundle install in the repository first.' }
    bundle exec jekyll serve --host 127.0.0.1 --port 4000 --watch
    if ($LASTEXITCODE -ne 0) { throw 'Jekyll preview failed.' }
} finally { Pop-Location }
