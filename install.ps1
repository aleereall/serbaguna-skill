param([Parameter(ValueFromRemainingArguments = $true)][string[]]$ArgsForward)
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
& node (Join-Path $ScriptDir "scripts\install-skills.mjs") @ArgsForward
exit $LASTEXITCODE
