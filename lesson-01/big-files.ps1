# Innovzy - Lesson 01: lists the 10 largest files over 100 MB in your Downloads folder.
# It only reads file names and sizes. It does not change or delete anything.
$folder = "$env:USERPROFILE\Downloads"
Get-ChildItem $folder -Recurse -File -ErrorAction SilentlyContinue |
  Where-Object { $_.Length -gt 100MB } |
  Sort-Object Length -Descending |
  Select-Object -First 10 Name,
    @{N="MB"; E={[math]::Round($_.Length/1MB,2)}}
