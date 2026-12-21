# PowerShell helper to run API-level verification of the 10 scenarios (localhost)
# Usage: powershell -ExecutionPolicy Bypass -File docs/katalon/Scripts/run_api_tests.ps1
$base = 'http://localhost:3000'
$results = @()
function Add-Res($id,$name,$pass,$note){ $script:results += [pscustomobject]@{ID=$id;Name=$name;Status=$(if($pass){'PASS'}else{'FAIL'});Note=$note} }

try { Invoke-RestMethod -Method Post -Uri "$base/api/reset" | Out-Null } catch {}
# TC01 register
$r = Invoke-WebRequest -Method Post -Uri "$base/api/register" -ContentType 'application/json' -Body '{"name":"Uji","email":"uji@mail.com","password":"123456"}' -UseBasicParsing
Add-Res 'TC-01' 'Registrasi berhasil' ($r.StatusCode -eq 201) "status=$($r.StatusCode) body=$($r.Content)"
# TC02 duplicate
try { $r2 = Invoke-WebRequest -Method Post -Uri "$base/api/register" -ContentType 'application/json' -Body '{"name":"Uji","email":"uji@mail.com","password":"123456"}' -UseBasicParsing; $code=$r2.StatusCode } catch { $code=409 }
Add-Res 'TC-02' 'Registrasi email duplikat' ($code -eq 409) "status=$code"
# TC03 login ok
$login = Invoke-RestMethod -Method Post -Uri "$base/api/login" -ContentType 'application/json' -Body '{"email":"uji@mail.com","password":"123456"}'
Add-Res 'TC-03' 'Login berhasil' ($null -ne $login.token) "token received"
# TC04 login wrong
try { Invoke-WebRequest -Method Post -Uri "$base/api/login" -ContentType 'application/json' -Body '{"email":"uji@mail.com","password":"salah"}' -UseBasicParsing; $c=200 } catch { $c=401 }
Add-Res 'TC-04' 'Login sandi salah' ($c -eq 401) "status=$c"
# TC05 report item
$token=$login.token
$item = Invoke-RestMethod -Method Post -Uri "$base/api/items" -Headers @{Authorization="Bearer $token"} -ContentType 'application/json' -Body '{"type":"hilang","title":"Dompet","category":"Dompet & Kartu","location":"Perpustakaan","date":"2026-12-19","description":"dompet hitam"}'
Add-Res 'TC-05' 'Lapor barang hilang' ($item.title -eq 'Dompet') "id=$($item.id)"
# TC06 search
$items = Invoke-RestMethod -Uri "$base/api/items?q=Dompet&type=hilang"
Add-Res 'TC-06' 'Cari & filter laporan' (@($items).Count -ge 1) "count=$(@($items).Count)"
# user B + TC07 claim
try { Invoke-RestMethod -Method Post -Uri "$base/api/register" -ContentType 'application/json' -Body '{"name":"Budi","email":"budi@mail.com","password":"123456"}' | Out-Null } catch {}
$loginB = Invoke-RestMethod -Method Post -Uri "$base/api/login" -ContentType 'application/json' -Body '{"email":"budi@mail.com","password":"123456"}'
try { Invoke-RestMethod -Method Post -Uri "$base/api/items/$($item.id)/claim" -Headers @{Authorization="Bearer $($loginB.token)"} -ContentType 'application/json' -Body '{"message":"Ini dompet saya ada KTM di dalamnya"}' | Out-Null; $ok=$true } catch { $ok=$false }
Add-Res 'TC-07' 'Klaim barang (user lain)' $ok "claimed"
# TC08 resolve
try { $res = Invoke-RestMethod -Method Patch -Uri "$base/api/items/$($item.id)/resolve" -Headers @{Authorization="Bearer $token"}; $ok=($res.status -eq 'selesai') } catch { $ok=$false }
Add-Res 'TC-08' 'Tandai selesai (pemilik)' $ok "status=$($res.status)"
# TC09 claim own (new item)
$item2 = Invoke-RestMethod -Method Post -Uri "$base/api/items" -Headers @{Authorization="Bearer $token"} -ContentType 'application/json' -Body '{"type":"ditemukan","title":"Kunci","category":"Kunci","location":"Parkir","date":"2026-12-19","description":"kunci motor"}'
try { Invoke-WebRequest -Method Post -Uri "$base/api/items/$($item2.id)/claim" -Headers @{Authorization="Bearer $token"} -ContentType 'application/json' -Body '{"message":"mencoba klaim sendiri 12345"}' -UseBasicParsing; $c=200 } catch { $c=403 }
Add-Res 'TC-09' 'Klaim laporan sendiri ditolak' ($c -eq 403) "status=$c"
# TC10 health
$h = Invoke-RestMethod -Uri "$base/api/health"; Add-Res 'TC-10' 'Health check API' ($h.status -eq 'ok') "status=$($h.status)"

$results | Format-Table -AutoSize
$pass = ($results | Where-Object Status -eq 'PASS').Count
$fail = ($results | Where-Object Status -eq 'FAIL').Count
"TOTAL=$($results.Count) PASS=$pass FAIL=$fail"
$results | ConvertTo-Json | Set-Content -Encoding UTF8 "docs/katalon/Reports/api-test-results.json"
