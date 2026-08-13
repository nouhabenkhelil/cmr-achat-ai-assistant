$ErrorActionPreference = "Stop"

$runId = [guid]::NewGuid().ToString()
python -m pytest --basetemp=".tmp/pytest-$runId" -p no:cacheprovider
exit $LASTEXITCODE
