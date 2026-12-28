from organizer.planner import plan_by_extension,plan_by_date
import os, datetime



def test_plan_extension(tmp_path):
    (tmp_path / "a.jpg").write_text("x")
    (tmp_path / "b.txt").write_text("x")
    (tmp_path / "sub").mkdir()          # 目录 → 应被忽略
    plan = plan_by_extension(tmp_path)
    assert len(plan) == 2
    # 源是文件、目标是 "原目录/类别/文件名"
    names = {src.name for src, dst in plan}
    assert names == {"a.jpg", "b.txt"}

def test_py_goes_to_code_and_empty_dir(tmp_path):
    # 空目录 → 返回空列表
    plan_empty = plan_by_extension(tmp_path)
    assert plan_empty == []

    # 添加 py 文件，目标路径包含 "代码"
    py_file = tmp_path / "demo.py"
    py_file.write_text("print(1)")
    plan = plan_by_extension(tmp_path)
    assert len(plan) == 1
    src, dst = plan[0]
    assert src.name == "demo.py"
    assert "代码" in dst.parts

def test_plan_by_date(tmp_path):
    p = tmp_path / "a.jpg"
    p.write_text("x")
    ts = datetime.datetime(2025, 1, 15).timestamp()
    os.utime(p, (ts, ts))                 # 把修改时间设成 2025-01-15
    plan = plan_by_date(tmp_path)
    assert plan[0][1].parent.name == "2025-01"