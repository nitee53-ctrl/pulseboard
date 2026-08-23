$ErrorActionPreference = "Stop"

$vercel = Get-Command vercel.cmd -ErrorAction SilentlyContinue
if ($vercel) {
    & $vercel.Source --prod
    exit $LASTEXITCODE
}

$npx = Get-Command npx.cmd -ErrorAction SilentlyContinue
if (-not $npx) {
    $nodeRoot = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\OpenJS.NodeJS.LTS*" -Directory -ErrorAction SilentlyContinue |
        Get-ChildItem -Directory -Filter "node-v*-win-x64" -ErrorAction SilentlyContinue |
        Select-Object -First 1
    if ($nodeRoot) {
        $npx = Get-Item (Join-Path $nodeRoot.FullName "npx.cmd") -ErrorAction SilentlyContinue
    }
}

if (-not $npx) {
    throw "Vercel CLI is unavailable. Install Node.js, then run: npm.cmd install -g vercel"
}

& $npx.FullName --yes vercel --prod
exit $LASTEXITCODE