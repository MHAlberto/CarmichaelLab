param(
    [Parameter(Position=0)]
    [string]$Task = "doctor",
    [Parameter(Position=1)]
    [string]$Query = ""
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$env:PATH = "$env:USERPROFILE\.local\bin;$env:USERPROFILE\.cargo\bin;$env:USERPROFILE\.elan\bin;$env:PATH"

function Run-Doctor {
    Write-Output "=== CarmichaelLab Doctor ==="
    foreach ($cmd in @("git","uv","rustc","cargo","elan","lean","lake","pdflatex","bibtex","typst","pdftotext")) {
        $c = Get-Command $cmd -ErrorAction SilentlyContinue
        if ($c) { Write-Output "[OK] $cmd -> $($c.Source)" }
        else { Write-Output "[MISSING] $cmd" }
    }
    $gp = Join-Path $Root "environment\tools\pari\gp64.exe"
    if (Test-Path $gp) { Write-Output "[OK] gp64 -> $gp" } else { Write-Output "[MISSING] gp64" }
    $pdfCount = (Get-ChildItem (Join-Path $Root "literature\pdf") -Filter *.pdf -ErrorAction SilentlyContinue).Count
    Write-Output "Literature PDFs: $pdfCount"
}

function Run-TestPython {
    Push-Location (Join-Path $Root "python")
    try { uv run pytest -v } finally { Pop-Location }
}

function Run-TestRust {
    Push-Location (Join-Path $Root "rust")
    try { cargo test; cargo build --release } finally { Pop-Location }
}

function Run-BenchRust {
    Push-Location (Join-Path $Root "rust")
    try { cargo bench } finally { Pop-Location }
}

function Run-BuildLean {
    Push-Location (Join-Path $Root "lean")
    try {
        lake build
        $bad = Select-String -Path "CarmichaelLab\*.lean" -Pattern '^\s*(axiom\b|[^/-]*\b(sorry|admit)\b)'
        if ($bad) { throw "Forbidden sorry/admit/axiom found in Lean files!" }
        Write-Output "[OK] Lean 4 build succeeded with zero sorry/admit/axiom."
    } finally { Pop-Location }
}

function Run-TestPari {
    $gp = Join-Path $Root "environment\tools\pari\gp64.exe"
    & $gp -q -f (Join-Path $Root "pari\examples.gp")
}

function Run-BuildPaper {
    Push-Location (Join-Path $Root "paper")
    try {
        pdflatex -interaction=nonstopmode main.tex | Out-Null
        bibtex main | Out-Null
        pdflatex -interaction=nonstopmode main.tex | Out-Null
        pdflatex -interaction=nonstopmode main.tex | Out-Null
        if (-not (Test-Path "main.pdf")) { throw "main.pdf not generated" }
        Write-Output "[OK] paper/main.pdf compiled."
    } finally { Pop-Location }
}

switch ($Task) {
    "doctor"      { Run-Doctor }
    "test-python" { Run-TestPython }
    "test-rust"   { Run-TestRust }
    "bench-rust"  { Run-BenchRust }
    "build-lean"  { Run-BuildLean }
    "test-pari"   { Run-TestPari }
    "build-paper" { Run-BuildPaper }
    "search"      { Push-Location (Join-Path $Root "python"); try { uv run clab-search $Query --scope all --max-hits 10 } finally { Pop-Location } }
    "verify-all"  { Run-Doctor; Run-TestPython; Run-TestRust; Run-BuildLean; Run-TestPari; Run-BuildPaper; Write-Output "=== ALL CHECKS PASSED ===" }
    default       { Write-Output "Unknown task: $Task" }
}
