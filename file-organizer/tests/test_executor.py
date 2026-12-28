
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

def test_execute_mixed(tmp_path):
    a = tmp_path / "a.jpg"
    a.write_text("x")
    b = tmp_path / "b.txt"
    b.write_text("y")
    dst_a = tmp_path / "图片" / "a.jpg"        # 目标不存在 → 应移动
    dst_b = tmp_path / "文档" / "b.txt"
    dst_b.parent.mkdir()
    dst_b.write_text("old")                    # 目标已存在 → 应跳过

    moved, skipped, failed = execute_plan([(a, dst_a), (b, dst_b)])

    assert (moved, skipped, failed) == (1, 1, 0)
    assert dst_a.exists() and not a.exists()      # 移走了
    assert b.exists() and dst_b.read_text() == "old"  # 跳过，原封不动