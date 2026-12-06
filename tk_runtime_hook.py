import os
import sys

_base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
_tk_pkg = os.path.join(_base, 'tkinter')
if os.path.isdir(_tk_pkg) and _tk_pkg not in sys.path:
    sys.path.insert(0, _base)
_tcl_library = os.path.join(_base, 'tcl', 'tcl8.6')
_tk_library = os.path.join(_base, 'tcl', 'tk8.6')
if os.path.isdir(_tcl_library):
    os.environ['TCL_LIBRARY'] = _tcl_library
if os.path.isdir(_tk_library):
    os.environ['TK_LIBRARY'] = _tk_library
