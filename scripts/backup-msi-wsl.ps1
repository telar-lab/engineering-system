<#
.SYNOPSIS
Creates an access-restricted WSL backup archive for the MSI self-hosted CI host.

.DESCRIPTION
Run from a non-elevated PowerShell 5.1+ session after confirming that no job is
active on the MSI runners. The script refuses to run while an msi-wsl-* runner
reports busy, restricts the destination directory ACL to the current user,
SYSTEM and Administrators, exports the WSL distribution with wsl.exe, and writes
a SHA-256 checksum file.

The archive contains runner credentials and other host data. It is a local,
restricted backup and must never be committed, attached to an Issue/PR, or
uploaded to a public location. A restore must not boot a second copy of the
distribution while runner services are enabled (duplicate runner identity).

.PARAMETER VerifyOnly
Verifies an existing archive against its .sha256 file without exporting.

.EXAMPLE
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\backup-msi-wsl.ps1

.EXAMPLE
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\backup-msi-wsl.ps1 -VerifyOnly
#>
[CmdletBinding()]
param(
    [string]$Distro = 'Ubuntu',
    [string]$BackupRoot = 'D:\WSL-Backups',
    [ValidateSet('tar.gz', 'tar', 'tar.xz')]
    [string]$Format = 'tar.gz',
    [int]$MinFreeGB = 15,
    [switch]$Overwrite,
    [switch]$SkipBusyCheck,
    [switch]$SkipSanitizedBundleCopy,
    [switch]$VerifyOnly
)

$ErrorActionPreference = 'Stop'
$stamp = Get-Date -Format 'yyyy-MM-dd'
$dayDir = Join-Path $BackupRoot $stamp
$archiveName = "$Distro-$stamp.$Format"
$archive = Join-Path $dayDir $archiveName
$hashFile = "$archive.sha256"

if ($VerifyOnly) {
    if (-not (Test-Path -LiteralPath $archive)) { throw "Archive not found: $archive" }
    if (-not (Test-Path -LiteralPath $hashFile)) { throw "Checksum file not found: $hashFile" }
    $expected = ((Get-Content -LiteralPath $hashFile -Raw).Trim() -split '\s+')[0].ToLowerInvariant()
    $actual = (Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($expected -ne $actual) {
        throw "Checksum mismatch for $archive (expected $expected, actual $actual)"
    }
    $size = (Get-Item -LiteralPath $archive).Length
    Write-Output "VERIFY OK: $archive bytes=$size sha256=$actual"
    exit 0
}

if (-not (Get-Command wsl.exe -ErrorAction SilentlyContinue)) {
    throw 'wsl.exe was not found on PATH.'
}

if (-not $SkipBusyCheck) {
    if (-not (Get-Command gh.exe -ErrorAction SilentlyContinue)) {
        throw 'gh.exe was not found; use -SkipBusyCheck only after manually proving all MSI runners are idle.'
    }
    $repos = @('engineering-system', 'otragh', 'hossein-mahdavi-services', 'sania-elevator-platform')
    foreach ($repo in $repos) {
        $json = & gh.exe api "repos/telar-lab/$repo/actions/runners" 2>$null
        if ($LASTEXITCODE -ne 0) {
            throw "Could not query runners for $repo; aborting backup."
        }
        $data = $json | ConvertFrom-Json
        foreach ($runner in $data.runners) {
            if ($runner.name -like 'msi-wsl-*' -and $runner.busy) {
                throw "Runner $($runner.name) is busy; wait for the job to finish before backing up."
            }
        }
    }
}

if (-not (Test-Path -LiteralPath $dayDir)) {
    New-Item -ItemType Directory -Force -Path $dayDir | Out-Null
}

# Least-privilege local ACL. The parent directory may still be world-readable;
# this explicit ACL on the dated directory is inherited by new archive files.
& icacls.exe $dayDir /inheritance:r /grant:r "$($env:USERNAME):(OI)(CI)F" 'SYSTEM:(OI)(CI)F' 'Administrators:(OI)(CI)F' | Out-Null
if ($LASTEXITCODE -ne 0) {
    throw "Failed to set restrictive ACL on $dayDir"
}

$root = [IO.Path]::GetPathRoot((Resolve-Path -LiteralPath $dayDir).Path)
$drive = New-Object IO.DriveInfo($root)
$freeGB = [math]::Round($drive.AvailableFreeSpace / 1GB, 1)
if ($freeGB -lt $MinFreeGB) {
    throw "Only $freeGB GB free on $root; at least $MinFreeGB GB is required."
}

if ((Test-Path -LiteralPath $archive) -and -not $Overwrite) {
    throw "Archive already exists: $archive. Use -Overwrite or verify the existing file."
}
if (Test-Path -LiteralPath $archive) {
    Remove-Item -LiteralPath $archive -Force
    Remove-Item -LiteralPath $hashFile -Force -ErrorAction SilentlyContinue
}

if (-not $SkipSanitizedBundleCopy) {
    $sanitizedSource = Join-Path $env:USERPROFILE "Backups\telar-msi-infra\$stamp"
    if (Test-Path -LiteralPath $sanitizedSource) {
        $sanitizedTarget = Join-Path $dayDir 'sanitized-config'
        if (-not (Test-Path -LiteralPath $sanitizedTarget)) {
            New-Item -ItemType Directory -Force -Path $sanitizedTarget | Out-Null
        }
        Copy-Item -Path (Join-Path $sanitizedSource '*') -Destination $sanitizedTarget -Recurse -Force
    }
}

$readme = @"
MSI WSL backup - $stamp

Archive: $archiveName
Format: $Format
Source distribution: $Distro
Checksum file: $archiveName.sha256

SECURITY: This archive contains WSL host data including runner credentials.
Keep it on access-restricted local storage. Never commit, upload, attach or share it.
Restore safety: do not boot a restored copy while the original runners are active;
duplicate runner registrations/services can conflict. See the MSI CI runner runbook.
"@
Set-Content -LiteralPath (Join-Path $dayDir 'README.txt') -Value $readme -Encoding UTF8

$started = Get-Date
$timer = [Diagnostics.Stopwatch]::StartNew()
$logPath = Join-Path $dayDir "export-$stamp.log"
& wsl.exe --export $Distro $archive --format $Format *> $logPath
$exportRc = $LASTEXITCODE
$timer.Stop()
if ($exportRc -ne 0) {
    if (Test-Path -LiteralPath $archive) {
        Remove-Item -LiteralPath $archive -Force -ErrorAction SilentlyContinue
    }
    if (Test-Path -LiteralPath $hashFile) {
        Remove-Item -LiteralPath $hashFile -Force -ErrorAction SilentlyContinue
    }
    throw "wsl --export failed with exit code $exportRc; partial archive removed; see $logPath"
}
if (-not (Test-Path -LiteralPath $archive)) {
    throw "wsl --export returned success but $archive is missing."
}

$hash = (Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash.ToLowerInvariant()
"$hash *$archiveName" | Set-Content -LiteralPath $hashFile -Encoding ASCII
$size = (Get-Item -LiteralPath $archive).Length

Write-Output "BACKUP OK"
Write-Output "archive=$archive"
Write-Output "bytes=$size"
Write-Output "sha256=$hash"
Write-Output "elapsed_seconds=$([math]::Round($timer.Elapsed.TotalSeconds, 1))"
Write-Output "started=$($started.ToString('yyyy-MM-dd HH:mm:ss'))"
Write-Output 'Next: run this script with -VerifyOnly, then follow the non-destructive restore drill in the runbook.'
