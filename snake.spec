# -*- mode: python ; coding: utf-8 -*-
"""PyInstaller 配置：把贪吃蛇游戏打包成单 exe。

由 build_exe.bat 调用。要点：
- turtle/tkinter 是 Python 标准库,PyInstaller 自动识别,但需确保 tcl/tk 数据文件被打包
  (PyInstaller 对 tkinter 有内置 hook,通常自动处理;若 exe 运行报 tkinter 缺失,
   见 INSTALL.md Q1,需用含 tcl/tk 的官方 Python 打包)
- assets/snake_bg.jpg 背景图必须打进 exe(datas 声明)
- main.py 作为入口,但 main.py 用相对路径定位项目根,打包后需用 sys.executable 推断
"""

import os

block_cipher = None

# 项目源码目录(spec 文件位于离线包根,源码在 ./snake_game_project)
PROJECT_DIR = 'snake_game_project'

# 收集 assets 目录(背景图等资源),打包进 exe 后路径为 assets/xxx
datas = []
assets_dir = os.path.join(PROJECT_DIR, 'assets')
if os.path.isdir(assets_dir):
    datas.append((assets_dir, 'assets'))

a = Analysis(
    [os.path.join(PROJECT_DIR, 'main.py')],
    pathex=[PROJECT_DIR],
    binaries=[],
    datas=datas,
    hiddenimports=[
        # turtle 内部依赖,显式声明避免遗漏
        'turtle',
        'tkinter',
        'tkinter.dialog',
        # PIL(Pillow)的 ImageTk 在 PyInstaller 下偶尔需显式声明
        'PIL.ImageTk',
        'PIL.Image',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        # 排除无关大模块,减小体积
        'pytest',
        'unittest',
        'pydoc',
        'doctest',
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='snake_game',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,           # UPX 压缩,减小体积(若无 UPX 则自动跳过)
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,        # 保留控制台窗口:死亡死因日志打印在这里,便于排查
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
