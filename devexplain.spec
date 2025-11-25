# -*- mode: python -*-

import os

block_cipher = None

# Project root
project_root = os.path.abspath(os.path.dirname(__file__))

# Bundle models
datas = [
    (os.path.join(project_root, "models"), "models"),
    (os.path.join(project_root, "data"), "data"),
]

# Bundle entire app/
datas.append((os.path.join(project_root, "app"), "app"))

a = Analysis(
    ['app/desktop_ui.py'],
    pathex=[project_root],
    binaries=[],
    datas=datas,
    hiddenimports=[
        "tensorflow",
        "sklearn",
        "joblib",
        "numpy",
        "pandas",
        "regex",
        "requests",
    ],
    hookspath=[],
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='DevExplainPro',
    debug=False,
    strip=False,
    upx=False,
    console=False,   # MAKE IT WINDOWS APP
)

coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name='DevExplainPro'
)
