@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

echo ==========================================
echo   Лабораторная работа 3 - Titanic ML
echo ==========================================

where py >nul 2>nul
if errorlevel 1 (
    echo [ОШИБКА] Python Launcher (py) не найден.
    echo Установите Python 3.12 или 3.13 и добавьте его в PATH.
    pause
    exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
    echo [1/3] Создание виртуального окружения...
    py -3.12 -m venv .venv
    if errorlevel 1 (
        echo Не удалось создать окружение через Python 3.12.
        echo Попытка использовать версию Python по умолчанию...
        py -m venv .venv
        if errorlevel 1 (
            echo [ОШИБКА] Не удалось создать виртуальное окружение.
            pause
            exit /b 1
        )
    )
)

echo [2/3] Проверка и установка зависимостей...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto error
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto error

if not exist "models\titanic_logistic_regression.joblib" (
    echo [ОШИБКА] Не найден сохранённый файл модели.
    echo Восстановление модели из датасета лабораторной №2...
    ".venv\Scripts\python.exe" train_model.py
    if errorlevel 1 goto error
)

echo [3/3] Запуск приложения...
".venv\Scripts\python.exe" -m desktop.main
if errorlevel 1 goto error
exit /b 0

:error
echo.
echo [ОШИБКА] Приложение не удалось запустить. См. сообщение выше.
pause
exit /b 1
