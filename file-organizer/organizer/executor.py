import shutil
from pathlib import Path
import logging

logger = logging.getLogger(__name__)
def execute_plan(plan):
    success = 0
    skip = 0
    failed = 0
    for src,dst in plan:
        src = Path(src)
        dst = Path(dst)
        if dst.exists():
            skip += 1
            logger.info(f"跳过：目标{dst}已存在")
            continue
        dst.parent.mkdir(parents=True,exist_ok=True)
        try:
            shutil.move(str(src),str(dst))
            success += 1
            logger.info(f"移动成功：{src} ->{dst}")
        except OSError as e:
            failed += 1
            logger.error("移动失败：%s：%s", src, e)
    return success,skip,failed
        