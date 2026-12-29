# Windows system health check for IT support
Get-CimInstance Win32_OperatingSystem | Select-Object Caption, Version, LastBootUpTime
Get-PSDrive -PSProvider FileSystem | Select-Object Name, Used, Free
Get-Service | Where-Object Status -eq 'Stopped' | Select-Object -First 20 Name, DisplayName
Get-WinEvent -LogName System -MaxEvents 20 | Where-Object LevelDisplayName -eq 'Error' | Select-Object TimeCreated, Id, Message
