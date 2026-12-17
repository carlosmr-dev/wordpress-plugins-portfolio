param([string]$Downloads = 'C:\Users\Carlosmr\Downloads')
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression.FileSystem
$collectionRoot = Split-Path -Parent $PSScriptRoot
$repoRoot = Join-Path $collectionRoot 'repos'
$originalRoot = Join-Path $collectionRoot 'originals'
$catalog = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'plugins.json') -Raw | ConvertFrom-Json
foreach ($plugin in $catalog) {
    $slug = $plugin.slug
    $archive = Join-Path $Downloads "$slug.zip"
    if (-not (Test-Path -LiteralPath $archive)) { Write-Output "Pendiente: $slug"; continue }
    $archiveObject = [IO.Compression.ZipFile]::OpenRead($archive)
    try {
        foreach ($entry in $archiveObject.Entries) {
            $entryName = $entry.FullName.Replace('\','/')
            if (-not $entryName.StartsWith("$slug/", [StringComparison]::Ordinal) -or $entryName -match '(^|/)\.\.(/|$)|:' ) {
                throw "Entrada ZIP inesperada en ${slug}: $entryName"
            }
        }
    } finally { $archiveObject.Dispose() }
    $destination = Join-Path $repoRoot $slug
    $phpFiles = @(Get-ChildItem -LiteralPath $destination -Filter '*.php' -Recurse -ErrorAction SilentlyContinue)
    if ($phpFiles.Count -gt 0) { Write-Output "Ya recuperado, sin sobrescribir: $slug"; continue }
    Copy-Item -LiteralPath $archive -Destination (Join-Path $originalRoot "$slug.zip")
    Expand-Archive -LiteralPath $archive -DestinationPath $repoRoot -Force
    Write-Output "Recuperado: $slug"
}
Get-ChildItem -LiteralPath $originalRoot -Filter '*.zip' | ForEach-Object {
    $hash = Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256
    [pscustomobject]@{file=$_.Name;bytes=$_.Length;sha256=$hash.Hash.ToLowerInvariant()}
} | ConvertTo-Json | Set-Content -LiteralPath (Join-Path $originalRoot 'manifest.json') -Encoding utf8
