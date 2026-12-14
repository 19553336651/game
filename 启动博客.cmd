@echo off
cd /d "%~dp0"
set ASTRO_TELEMETRY_DISABLED=1
if not exist "node_modules\astro\astro.js" (
  call npm.cmd ci
  if errorlevel 1 (
    pause
    exit /b 1
  )
)
node node_modules\astro\astro.js dev --open
if errorlevel 1 pause
