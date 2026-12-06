# -*- mode: python ; coding: utf-8 -*-


import os

_py = __import__('sys').base_prefix
_tcl = os.path.join(_py, 'tcl')
def _tree_data(root, prefix):
    out = []
    for base, _, files in os.walk(root):
        for name in files:
            src = os.path.join(base, name)
            rel = os.path.relpath(src, root)
            out.append((src, os.path.join(prefix, os.path.dirname(rel))))
    return out

a = Analysis(
    ['mmdvm_updater.py'],
    pathex=[os.path.join(_py, 'Lib')],
    datas=[
        ('CSV', 'CSV'), ('brand_templates.db', '.'),
        ('brand_database.py', '.'), ('call_sign_province_mapper.py', '.'),
        ('p2p_sync.py', '.'),
        *_tree_data(os.path.join(_tcl, 'tcl8.6'), 'tcl/tcl8.6'),
        *_tree_data(os.path.join(_tcl, 'tk8.6'), 'tcl/tk8.6'),
        (os.path.join(_py, 'Lib', 'tkinter'), 'tkinter'),
    ],
    binaries=[
        (os.path.join(_py, 'DLLs', '_tkinter.pyd'), '.'),
        (os.path.join(_py, 'DLLs', 'tcl86t.dll'), '.'),
        (os.path.join(_py, 'DLLs', 'tk86t.dll'), '.'),
    ],
    hiddenimports=['http.cookies', 'tkinter', 'tkinter.ttk', 'tkinter.messagebox'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=['tk_runtime_hook.py'],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='mmdvm_updater',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['icon.ico'],
)
