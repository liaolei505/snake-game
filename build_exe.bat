@echo off
chcp 65001 >nul
setlocal

REM ============================================================
REM  贪吃蛇游戏 v1.0.0 - PyInstaller 打包脚本
REM  作用: 把游戏打包成单 exe(双击即跑,无需安装 Python)
REM  用法: 在离线包根目录执行 build_exe.bat
REM  前提: 已装 Python 3.12/3.14 + Pillow(见 INSTALL.md 第三节)
REM ============================================================

echo.
echo === [1/4] 检查 Python 环境 ===
python --version
if errorlevel 1 (
    echo [错误] 未找到 python, 请先安装 Python 3.12 或 3.14(64位, 勾选 tcl/tk)
    pause
    exit /b 1
)

echo.
echo === [2/4] 检查 Pillow ===
python -c "import PIL; print('Pillow', PIL.__version__)" >nul 2>&1
if errorlevel 1 (
    echo [错误] 未安装 Pillow, 先执行离线安装:
    echo     python -m pip install --no-index --find-links wheels\ Pillow
    pause
    exit /b 1
)
python -c "import PIL; print('Pillow', PIL.__version__)"

echo.
echo === [3/4] 检查 PyInstaller(需联网, 仅此一次) ===
python -m PyInstaller --version >nul 2>&1
if errorlevel 1 (
    echo PyInstaller 未安装, 联网安装中...
    python -m pip install pyinstaller
    if errorlevel 1 (
        echo [失败] PyInstaller 安装失败, 请检查网络
        echo 或手动执行: python -m pip install pyinstaller
        pause
        exit /b 1
    )
)
python -m PyInstaller --version

echo.
echo === [4/4] 开始打包(约 1-2 分钟) ===
python -m PyInstaller snake.spec --noconfirm
if errorlevel 1 (
    echo.
    echo [失败] 打包过程出错, 请查看上方错误信息
    pause
    exit /b 1
)

echo.
echo ============================================================
echo  打包完成!
echo  生成的 exe:  dist\snake_game.exe
echo  把这个 exe 拷到任何 Windows 机器, 双击即可运行(无需 Python)
echo ============================================================
echo.
pause
endlocal
