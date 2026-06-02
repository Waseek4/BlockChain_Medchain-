@echo off
REM ============================================================
REM  One-click fix + run for the PatientRecordContract tests.
REM  Double-click this file, or run it from the hardhat-tests
REM  folder in a terminal:  run-tests.bat
REM ============================================================

cd /d "%~dp0"

echo.
echo [1/4] Removing old/conflicting installs...
if exist node_modules rmdir /s /q node_modules
if exist package-lock.json del /q package-lock.json
if exist artifacts rmdir /s /q artifacts
if exist cache rmdir /s /q cache

echo.
echo [2/4] Installing Hardhat 2 + toolbox (this can take a few minutes)...
call npm install --save-dev hardhat@^2.22 "@nomicfoundation/hardhat-toolbox@^5"
if errorlevel 1 (
  echo.
  echo Standard install hit a conflict. Retrying with --legacy-peer-deps...
  call npm install --save-dev hardhat@^2.22 "@nomicfoundation/hardhat-toolbox@^5" --legacy-peer-deps
)

echo.
echo [3/4] Compiling the contract...
call npx hardhat compile

echo.
echo [4/4] Running the test suite...
call npx hardhat test

echo.
echo ============================================================
echo  Done. Screenshot the test results above for your report.
echo ============================================================
pause
