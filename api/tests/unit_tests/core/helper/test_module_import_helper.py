import os
import tempfile
from types import ModuleType

import pytest

from core.helper.module_import_helper import (
    get_subclasses_from_module,
    import_module_from_source,
    load_single_subclass_from_source,
)


def test_import_module_from_source():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write("VALUE = 42\n")
        f.flush()
        try:
            mod = import_module_from_source(module_name="test_temp_module_42", py_file_path=f.name)
            assert isinstance(mod, ModuleType)
            assert mod.VALUE == 42
        finally:
            os.unlink(f.name)


def test_import_module_invalid_path():
    with pytest.raises((FileNotFoundError, Exception)):
        import_module_from_source(module_name="nonexistent_mod_xyz", py_file_path="/nonexistent/path.py")


def test_get_subclasses_from_module():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write(
            "class Base:\n    pass\n\n"
            "class Child(Base):\n    pass\n\n"
            "class GrandChild(Child):\n    pass\n"
        )
        f.flush()
        try:
            mod = import_module_from_source(module_name="test_subclass_mod", py_file_path=f.name)
            base = mod.Base
            subclasses = get_subclasses_from_module(mod, base)
            names = {cls.__name__ for cls in subclasses}
            assert "Child" in names
            assert "GrandChild" in names
            assert "Base" not in names
        finally:
            os.unlink(f.name)


def test_get_subclasses_empty():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write("class Unrelated:\n    pass\n")
        f.flush()
        try:
            mod = import_module_from_source(module_name="test_no_subclass_empty", py_file_path=f.name)

            class SomeBase:
                pass

            subclasses = get_subclasses_from_module(mod, SomeBase)
            assert subclasses == []
        finally:
            os.unlink(f.name)


def test_load_single_subclass_from_source_success():
    import sys as _sys

    base_mod_name = "test_base_for_single_subclass"
    # Write a base module and register it in sys.modules
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, dir="/tmp") as base_f:
        base_f.write("class MyBase:\n    pass\n")
        base_f.flush()
        base_path = base_f.name

    # Write a child module that imports the shared base from sys.modules
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, dir="/tmp") as child_f:
        child_f.write(
            f"import sys\n"
            f"MyBase = sys.modules['{base_mod_name}'].MyBase\n"
            f"class OnlyChild(MyBase):\n    pass\n"
        )
        child_f.flush()
        child_path = child_f.name

    try:
        # Load and register the base module
        base_mod = import_module_from_source(module_name=base_mod_name, py_file_path=base_path)
        parent_type = base_mod.MyBase

        child_mod_name = "test_child_single_" + os.path.basename(child_path).replace(".py", "")
        cls = load_single_subclass_from_source(
            module_name=child_mod_name,
            script_path=child_path,
            parent_type=parent_type,
        )
        assert cls.__name__ == "OnlyChild"
    finally:
        os.unlink(base_path)
        os.unlink(child_path)
        _sys.modules.pop(base_mod_name, None)


def test_load_single_subclass_no_match():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write("class Unrelated:\n    pass\n")
        f.flush()
        try:

            class IsolatedBase:
                pass

            with pytest.raises(Exception, match="Missing subclass"):
                load_single_subclass_from_source(
                    module_name="test_no_match_mod_" + os.path.basename(f.name).replace(".py", ""),
                    script_path=f.name,
                    parent_type=IsolatedBase,
                )
        finally:
            os.unlink(f.name)
