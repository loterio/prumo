$ErrorActionPreference = 'Stop'
$interpretador = Get-Command python -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
if ($interpretador) {
    & $interpretador.Source -X utf8 "$PSScriptRoot/instalar.py" @args
} else {
    & py -3 -X utf8 "$PSScriptRoot/instalar.py" @args
}
exit $LASTEXITCODE
