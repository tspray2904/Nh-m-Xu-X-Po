@echo off
chcp 65001 > nul
title HỆ THỐNG QUẢN LÝ SÂN PICKLEBALL 50B NGUYỄN DU
cls
echo ===================================================================
echo   HỆ THỐNG QUẢN LÝ & KINH DOANH SÂN PICKLEBALL 50B NGUYỄN DU
echo ===================================================================
echo.
echo [1/2] Đang kiểm tra thư viện Python...
python -c "import flask" 2>nul
if %errorlevel% neq 0 (
    echo     Thư viện Flask chưa cài đặt. Đang tự động cài: pip install flask...
    pip install flask
)
echo.
echo [2/2] Đang khởi động Web Server...
echo.
echo     Mở trình duyệt truy cập: http://127.0.0.1:5000
echo     Bấm CTRL + C trong cửa sổ này nếu muốn dừng server.
echo ===================================================================
echo.
cd /d "%~dp0web_demo"
python app.py
pause
