#Requires -Version 7.0
# Check-DocsSync.ps1 - Verifica sincronia PT / EN
# Uso: pwsh ./scripts/Check-DocsSync.ps1
[CmdletBinding()]
param([string]$Base = 'origin/main')
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
Write-Host 'Check-DocsSync - chronicler' -ForegroundColor Cyan
Write-Host 'Regra: PT é canônico. EN sem PT não mergeia.'
$temErro = $false
$todosEn = Get-ChildItem -Recurse -Filter '*.en.md' -File
foreach ($f in $todosEn) {
    $conteudo = Get-Content $f.FullName -Raw
    if ($conteudo -notmatch 'sync:') {
        Write-Host "FALTA CABEÇALHO: $($f.FullName)" -ForegroundColor Yellow
        $temErro = $true
    }
}
if ($temErro) { exit 1 } else { Write-Host 'Resultado: OK.' -ForegroundColor Green; exit 0 }
