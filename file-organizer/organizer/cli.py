import argparse
from organizer.planner import plan_by_extension,plan_by_date
from organizer.executor import execute_plan
from pathlib import Path
import logging
import sys




def main():
    logging.basicConfig(
        filename="organizer.log",
        level=logging.INFO,
        encoding="utf-8",
        format="%(asctime)s %(levelname)s %(message)s"
    )
    parser = argparse.ArgumentParser(prog="organizer", description="按扩展名或日期整理文件")
    parser.add_argument("folder", help="要整理的文件夹")
    parser.add_argument("--by", choices=["extension", "date"], default="extension")
    parser.add_argument("--apply", action="store_true", help="不加就只预览")
    args = parser.parse_args()
    folder = Path(args.folder)
    if not folder.is_dir():
        print(f"目录不存在：{folder}")
        sys.exit(1)
    if args.by == "date":
        plan = plan_by_date(args.folder)
    else:
        plan = plan_by_extension(args.folder)
    if args.apply:
        moved,skipped,failed = execute_plan(plan)
        print(f"完成：移动 {moved} 个，跳过 {skipped} 个；失败：{failed} 个")
    else:
        for src, dst in plan:
            print(f"{src.name}  ->  {dst}")
        print(f"共 {len(plan)} 个文件")

if __name__ == "__main__":
    main()