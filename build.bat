@echo off
REM ساخت فایل exe ویندوزی از app.py
REM اجرا: دوبار کلیک یا در Command Prompt بنویسید: build.bat

python -m pip install --upgrade pyinstaller || goto :error

python -m PyInstaller --onefile --windowed --name MyApp app.py || goto :error

echo.
echo ساخته شد: dist\MyApp.exe
pause
exit /b 0

:error
echo.
echo خطا در ساخت برنامه. مطمئن شوید Python نصب است و به PATH اضافه شده.
pause
exit /b 1
