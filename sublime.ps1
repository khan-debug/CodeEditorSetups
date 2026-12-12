# restore-sublime.ps1
$ErrorActionPreference = "Stop"

$RepoUrl   = "https://github.com/khan-debug/VS-Code-Minimal-Setup.git"
$SubPath   = "sublime-text/Packages"
$TargetDir = Join-Path $env:APPDATA "Sublime Text\Packages"
$TempDir   = Join-Path $env:TEMP ("st_restore_" + [guid]::NewGuid().ToString("N"))

try {
    # Stop Sublime Text if running to avoid file locks
    Get-Process -Name "sublime_text" -ErrorAction SilentlyContinue | Stop-Process -Force

    # Sparse-clone only the sublime-text/Packages directory
    git clone --depth 1 --filter=blob:none --sparse $RepoUrl $TempDir | Out-Null
    Push-Location $TempDir
    git sparse-checkout set $SubPath | Out-Null
    Pop-Location

    $SourceDir = Join-Path $TempDir "sublime-text\Packages"
    if (-not (Test-Path $SourceDir)) {
        throw "Source folder not found in repository: $SubPath"
    }

    # Ensure target directory exists and copy files
    New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
    Copy-Item -Path (Join-Path $SourceDir "*") -Destination $TargetDir -Recurse -Force

    Write-Host "Sublime Text Packages restored to: $TargetDir" -ForegroundColor Green
}
finally {
    if (Test-Path $TempDir) {
        Remove-Item -Path $TempDir -Recurse -Force -ErrorAction SilentlyContinue
    }
}
