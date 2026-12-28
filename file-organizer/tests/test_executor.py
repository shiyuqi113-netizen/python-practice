
from organizer.planner import plan_by_extension
from organizer.executor import execute_plan
import pytest

def test_execute_moves(tmp_path):
    src = tmp_path / "a.jpg"
    src.write_text("x")
    dst = tmp_path / "图片" / "a.jpg"
    moved, skipped, failed = execute_plan([(src, dst)])
    assert moved == 1 and skipped == 0 and failed == 0
    assert dst.exists() and not src.exists()

def test_execute_skips_existing(tmp_path):
    src = tmp_path / "a.jpg"
    src.write_text("x")
    dst = tmp_path / "图片" / "a.jpg"
    dst.parent.mkdir()
    dst.write_text("old")
    moved, skipped,failed = execute_plan([(src, dst)])
    assert moved == 0 and skipped == 1 and failed == 0
    assert src.exists()            # 源文件没动
    assert dst.read_text() == "old"  # 目标不被覆盖

def test_missing_folder(tmp_path):
    with pytest.raises(FileNotFoundError):
        plan_by_extension(tmp_path / "nope")