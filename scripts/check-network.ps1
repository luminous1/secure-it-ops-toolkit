# Basic network connectivity check
Test-NetConnection 8.8.8.8 -Port 53
Resolve-DnsName microsoft.com
Get-NetIPConfiguration
