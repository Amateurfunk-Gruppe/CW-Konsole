@echo off
rem Legt die Verknuepfung "CW-Konsole" mit dem Programmsymbol auf den Desktop.
cd /d "%~dp0"
if not exist "%~dp0cw_konsole.ico" (echo  cw_konsole.ico fehlt im Programmordner. & pause & exit /b 1)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$d=[Environment]::GetFolderPath('Desktop'); $s=(New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path $d 'CW-Konsole.lnk')); $s.TargetPath='%~dp0CW-Konsole starten.bat'; $s.WorkingDirectory='%~dp0.'; $s.IconLocation='%~dp0cw_konsole.ico,0'; $s.WindowStyle=7; $s.Description='CW-Konsole'; $s.Save()"
echo.
echo  Die Verknuepfung "CW-Konsole" mit dem Programmsymbol liegt jetzt auf dem Desktop.
echo.
pause
