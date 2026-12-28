import argparse
from organizer.planner import plan_by_extension

def main():
    parser = argparse.ArgumentParser(prog="organizer", description="按扩展名或日期整理文件")
    parser.add_argument("folder", help="要整理的文件夹")
    parser.add_argument("--by", choices=["extension", "date"], default="extension")
    parser.add_argument("--apply", action="store_true", help="不加就只预览")
    args = parser.parse_args()
    plan = plan_by_extension(args.folder)
    for src, dst in plan:
        print(f"{src.name}  ->  {dst}")
    print(f"共 {len(plan)} 个文件")

if __name__ == "__main__":
    main()