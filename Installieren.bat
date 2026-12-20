@echo off
rem Einmalig: Python (falls noetig), PyQt5, numpy, onnxruntime (DeepCW) und pyserial fuer die CW-Konsole
setlocal EnableDelayedExpansion
cd /d "%~dp0"
title CW-Konsole - Installation
echo.
echo  CW-Konsole - Installation
echo  =========================
echo.

rem ---- 1. Ein echtes Python suchen (nicht den Platzhalter aus dem Microsoft Store) ----
set "PY="
py -3 --version >nul 2>nul && set "PY=py -3"
if not defined PY (
  python --version >nul 2>nul && set "PY=python"
)
if not defined PY (
  for /d %%D in ("%LOCALAPPDATA%\Programs\Python\Python3*") do (
    if exist "%%D\python.exe" set "PY="%%D\python.exe""
  )
)
if not defined PY (
  for /d %%D in ("%ProgramFiles%\Python3*") do (
    if exist "%%D\python.exe" set "PY="%%D\python.exe""
  )
)
if defined PY goto :python_da

rem ---- 2. Kein Python: von python.org holen und installieren ----
echo  Auf diesem Rechner ist noch kein Python installiert - es wird jetzt mit installiert.
echo  Python 3.12 von python.org, nur fuer diesen Benutzer, ohne Administratorrechte (ca. 27 MB).
echo.
set "PYEXE=%TEMP%\python-3.12.10-amd64.exe"
powershell -NoProfile -ExecutionPolicy Bypass -Command "[Net.ServicePointManager]::SecurityProtocol='Tls12'; Invoke-WebRequest -UseBasicParsing 'https://www.python.org/ftp/python/3.12.10/python-3.12.10-amd64.exe' -OutFile '%PYEXE%'"
if not exist "%PYEXE%" (
  echo.
  echo  Der Download hat nicht geklappt ^(Internet?^). Bitte Python selbst installieren:
  echo  https://www.python.org/downloads/  - Haken "Add python.exe to PATH" setzen.
  echo.
  pause
  exit /b 1
)
echo  Installiere Python ^(dauert ein bis zwei Minuten^) ...
"%PYEXE%" /quiet InstallAllUsers=0 PrependPath=1 Include_launcher=1 Include_pip=1 Include_test=0
del "%PYEXE%" >nul 2>nul
if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" (
  set "PY="%LOCALAPPDATA%\Programs\Python\Python312\python.exe""
) else (
  echo.
  echo  Python liess sich nicht installieren. Bitte selbst installieren:
  echo  https://www.python.org/downloads/  - Haken "Add python.exe to PATH" setzen.
  echo.
  pause
  exit /b 1
)

:python_da
rem ---- 3. Bibliotheken ----
echo  Python gefunden:
%PY% --version
echo.
echo  Installiere PyQt5, numpy und pyserial ...
%PY% -m pip install --user --upgrade --disable-pip-version-check PyQt5 numpy pyserial
if errorlevel 1 (
  echo.
  echo  Die Installation hat nicht geklappt. Bitte die Meldung oben abfotografieren und schicken.
  echo.
  pause
  exit /b 1
)
echo.
echo  Installiere die Web-Ansicht fuer den Reiter QRZ (QRZ.com-Logbuch im Programm) ...
%PY% -m pip install --user --upgrade --disable-pip-version-check PyQtWebEngine
if errorlevel 1 (
  echo  PyQtWebEngine liess sich nicht installieren - die CW-Konsole laeuft trotzdem, der Reiter QRZ oeffnet dann den Browser.
)
echo.
echo  Installiere onnxruntime fuer den zweiten Decoder DeepCW ...
%PY% -m pip install --user --upgrade --disable-pip-version-check onnxruntime
if errorlevel 1 (
  echo  onnxruntime liess sich nicht installieren - die CW-Konsole laeuft trotzdem, nur ohne DeepCW.
)

rem ---- 4. Visual C++ Laufzeit fuer DeepCW (onnxruntime braucht mindestens 14.40) ----
set "VCMINOR=0"
for /f %%V in ('powershell -NoProfile -Command "$f=Get-Item $env:SystemRoot\System32\msvcp140.dll -ErrorAction SilentlyContinue; if ($f) { $f.VersionInfo.FileVersionRaw.Minor } else { 0 }"') do set "VCMINOR=%%V"
echo.
echo  Visual C++ Laufzeit in Windows: 14.%VCMINOR%
if %VCMINOR% GEQ 40 goto :vc_da
echo  Fuer DeepCW wird eine neuere Visual C++ Laufzeit gebraucht (ab 14.40).
choice /C JN /M " Jetzt von Microsoft laden und installieren (Windows fragt nach dem Administratorrecht)"
if errorlevel 2 goto :vc_da
set "VCEXE=%TEMP%\vc_redist.x64.exe"
powershell -NoProfile -ExecutionPolicy Bypass -Command "[Net.ServicePointManager]::SecurityProtocol='Tls12'; Invoke-WebRequest -UseBasicParsing 'https://aka.ms/vs/17/release/vc_redist.x64.exe' -OutFile '%VCEXE%'"
if exist "%VCEXE%" (
  "%VCEXE%" /install /passive /norestart
  del "%VCEXE%" >nul 2>nul
) else (
  echo  Download hat nicht geklappt - die CW-Konsole laeuft trotzdem, nur ohne DeepCW.
)
:vc_da

rem ---- 5. Verknuepfung mit eigenem Symbol auf dem Desktop ----
if exist "%~dp0cw_konsole.ico" (
  powershell -NoProfile -ExecutionPolicy Bypass -Command "$d=[Environment]::GetFolderPath('Desktop'); $s=(New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path $d 'CW-Konsole.lnk')); $s.TargetPath='%~dp0CW-Konsole starten.bat'; $s.WorkingDirectory='%~dp0.'; $s.IconLocation='%~dp0cw_konsole.ico,0'; $s.WindowStyle=7; $s.Description='CW-Konsole'; $s.Save()" && echo  Verknuepfung "CW-Konsole" mit Symbol liegt auf dem Desktop.
)

echo.
echo  Fertig. Jetzt "CW-Konsole" auf dem Desktop doppelklicken.
echo.
pause
