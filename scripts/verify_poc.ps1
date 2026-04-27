param(
    [string]$EmbeddingProvider = "local",
    [switch]$RebuildIndex
)

$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
$python = Join-Path $repoRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $python)) {
    $python = "python"
}

$argsList = @(
    (Join-Path $repoRoot "scripts\verify_poc.py"),
    "--embedding-provider",
    $EmbeddingProvider,
    "--pretty"
)
if ($RebuildIndex) {
    $argsList += "--rebuild-index"
}

& $python @argsList
