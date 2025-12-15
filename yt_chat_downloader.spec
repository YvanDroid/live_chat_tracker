# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['yt_chat_downloader.py'],
    pathex=[],
    binaries=[],
    datas=[('C:\\Users\\YvanD\\AppData\\Local\\Programs\\Python\\Python310\\Lib\\site-packages\\chat_downloader\\formatting\\custom_formats.json', 'chat_downloader\\formatting\\'),('README.txt','.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='yt_chat_downloader',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='yt_chat_downloader',
)
