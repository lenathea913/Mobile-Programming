@echo off
setlocal
title Aplikasi Catatan Cloud - LKM 12
cd /d "%~dp0"

echo ============================================================
echo   Aplikasi Catatan Kuliah Cloud - LKM 12
echo   Ryan Athallah Subekti / 240605110150
echo ============================================================
echo.

where flutter >nul 2>nul
if errorlevel 1 goto tanpa_flutter

echo [1/2] Menyiapkan dependensi...
call flutter pub get
if errorlevel 1 goto gagal_pubget

echo.
echo [2/2] Menjalankan aplikasi di Chrome...
echo.
echo   Setelah Chrome terbuka, biarkan jendela ini tetap hidup.
echo   Tekan q di jendela ini untuk menghentikan aplikasi.
echo.
call flutter run -d chrome

echo.
echo Aplikasi sudah berhenti.
pause
exit /b 0

:tanpa_flutter
echo [ERROR] Flutter tidak ditemukan di PATH.
echo.
echo Pastikan Flutter SDK sudah terpasang, lalu cek dengan:
echo   flutter doctor
echo.
pause
exit /b 1

:gagal_pubget
echo.
echo [ERROR] "flutter pub get" gagal.
echo Periksa koneksi internet, lalu jalankan file ini lagi.
echo.
pause
exit /b 1
