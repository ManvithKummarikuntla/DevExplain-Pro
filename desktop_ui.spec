# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['app\\desktop_ui.py'],
    pathex=[],
    binaries=[],
    datas=[('app/assets', 'app/assets'), ('app/dl_models', 'app/dl_models'), ('app/ui', 'app/ui'), ('app/security', 'app/security'), ('app/config', 'app/config'), ('app/core', 'app/core')],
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
    name='desktop_ui',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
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
    name='desktop_ui',
)
