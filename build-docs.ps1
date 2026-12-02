$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
New-Item -ItemType Directory -Force -Path docs | Out-Null
$content = (ConvertFrom-Markdown -Path PROJECT-RECORD.md).Html
$html = @"
<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bench &amp; Bolt | Group Customer Studio Plan</title>
<style>
* { box-sizing: border-box; }
body { margin: 0; background: #f5f8fb; color: #193247; font: 1rem/1.65 'Segoe UI', sans-serif; }
main { max-width: 1050px; margin: auto; padding: 32px 24px 72px; }
h1 { font-size: clamp(2.3rem,6vw,3.8rem); line-height:1.15; }
h2 { font-size: 1.8rem; } h3 { margin-top: 2.4rem; font-size: 1.3rem; }
a { color: #15568a; text-underline-offset: 3px; overflow-wrap: anywhere; }
:focus-visible { outline: 3px solid #ac4b00; outline-offset: 3px; }
table { border-collapse: collapse; width: 100%; background: white; font-size: 1rem; }
th,td { text-align: left; border: 1px solid #b9cbd9; padding: 12px; vertical-align: top; }
th { background: #e5eef5; }
@media(max-width:700px) { table { display:block; overflow-x:auto; } main { padding: 20px 16px; } }
</style></head><body><main>
$content
</main></body></html>
"@
Set-Content -Encoding utf8 -Path docs/index.html -Value $html
Set-Content -Path docs/.nojekyll -Value '' -NoNewline
Write-Output 'Built docs/index.html from PROJECT-RECORD.md'
