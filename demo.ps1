# demo.ps1 -- see urlclean in action. Run from the repo root:
#   .\demo.ps1
# Uses `uv run urlclean` (no pipx shim needed). --no-clipboard is used
# everywhere except the last example, so output is deterministic.

$env:Path = "$env:USERPROFILE\.local\bin;$env:Path"
Set-Location $PSScriptRoot

function Show-Demo {
    param([string]$Title, [string]$Before, [scriptblock]$Run)
    Write-Host ""
    Write-Host "=== $Title ===" -ForegroundColor Cyan
    Write-Host "  before: $Before"
    Write-Host "  after:  " -NoNewline
    & $Run
}

Show-Demo "1. Basic utm_* strip" `
    "https://example.com/p?utm_source=x&keep=1" `
    { uv run urlclean --no-clipboard "https://example.com/p?utm_source=x&keep=1" }

Show-Demo "2. All default trackers (fbclid, gclid, si, mc_*, _branch_*)" `
    "https://example.com/?fbclid=1&gclid=2&si=3&mc_cid=4&_branch_match_id=5&id=6" `
    { uv run urlclean --no-clipboard "https://example.com/?fbclid=1&gclid=2&si=3&mc_cid=4&_branch_match_id=5&id=6" }

Show-Demo "3. Case-insensitive: UTM_SOURCE / FBCLID" `
    "https://example.com/?UTM_SOURCE=x&FBCLID=y&id=1" `
    { uv run urlclean --no-clipboard "https://example.com/?UTM_SOURCE=x&FBCLID=y&id=1" }

Show-Demo "4. Fragment + real params preserved" `
    "https://example.com/p?utm_source=x&id=1#section" `
    { uv run urlclean --no-clipboard "https://example.com/p?utm_source=x&id=1#section" }

Show-Demo "5. --keep whitelists one utm_* param" `
    "https://example.com/?utm_source=x&utm_medium=y&id=1  (--keep utm_source)" `
    { uv run urlclean --no-clipboard --keep utm_source "https://example.com/?utm_source=x&utm_medium=y&id=1" }

Show-Demo "6. --rule strips custom params (regex search)" `
    "https://example.com/?ref_a=1&myTrackId=2&id=3  (--rule ^ref_ --rule track)" `
    { uv run urlclean --no-clipboard --rule "^ref_" --rule "track" "https://example.com/?ref_a=1&myTrackId=2&id=3" }

Write-Host ""
Write-Host "=== 7. stdin mode: pipe several URLs, one per line ===" -ForegroundColor Cyan
Write-Host "  before: (2 lines piped in)"
@(
    "https://example.com/?utm_source=x&id=1"
    "https://example.com/?fbclid=y&id=2"
) | uv run urlclean

Show-Demo "8. Non-URL input passes through unchanged" `
    "not a url" `
    { uv run urlclean --no-clipboard "not a url" }

Show-Demo "9. Already-clean URL is unchanged" `
    "https://example.com/p?id=1&name=foo" `
    { uv run urlclean --no-clipboard "https://example.com/p?id=1&name=foo" }

Show-Demo "10. Unicode param values are re-encoded" `
    "https://example.com/?q=café&utm_source=x" `
    { uv run urlclean --no-clipboard "https://example.com/?q=café&utm_source=x" }

Write-Host ""
Write-Host "=== 11. Clipboard (single positional URL, no --no-clipboard) ===" -ForegroundColor Cyan
Write-Host "  before: https://example.com/p?utm_source=x&keep=1"
Write-Host "  after:  " -NoNewline
uv run urlclean "https://example.com/p?utm_source=x&keep=1"
Write-Host "  (cleaned URL also copied to the clipboard -- paste it anywhere to check)"

Write-Host ""
Write-Host "Done." -ForegroundColor Green

