"""
任务名称
name: 库街区签到任务
定时规则
cron: 1 9 * * *
"""
import time
import datetime
import json
from log import log_message
from game_check_in import ww_game_check_in,eee_game_check_in
from bbs_sgin_in import KuroBBS_sign_in
from notify import send_serverchan
import os

# FILE_PATH = os.path.dirname(os.path.abspath(__file__))
# DATA_PATH = FILE_PATH + '/config/data.json'

def sign_in():
    now = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)
    month = now.strftime("%m")

    # 从JSON文件中读取数据
    # with open(DATA_PATH, 'r', encoding="utf-8-sig") as f:
    #     data = json.load(f)

    
    # 从数据中获取用户数据列表
    users = json.loads(os.getenv("CONFIGS"))
    # checkpush = data['push']
    report_lines = [f"日期：{now.strftime('%Y-%m-%d')}"]
    for user in users:
        name = user['name']
        wwroleId = user['wwroleId']
        eeeroleId = user['eeeroleId']
        tokenraw = user['tokenraw']
        userId = user['userId']
        devcode = user['devCode']
        distinct_id = user['distinct_id']

        log_message(name+"开始签到")
        # 鸣潮签到
        if wwroleId != "":
            report_lines.append("鸣潮：" + ww_game_check_in(tokenraw, wwroleId, userId, month))
        # 战双签到
        if eeeroleId != "":
            report_lines.append("战双：" + eee_game_check_in(tokenraw, eeeroleId, userId, month))
        time.sleep(1)

        # 库街区签到
        report_lines.append(KuroBBS_sign_in(tokenraw, devcode, distinct_id))
        log_message(name+"签到结束")
        log_message("=====================================")

    send_serverchan(f"库街区自动签到 {now.strftime('%Y-%m-%d')}", "\n\n".join(report_lines))

if __name__ == "__main__":
    try:
        sign_in()
    except Exception as exc:  # noqa: BLE001
        send_serverchan("库街区自动签到任务失败", f"执行出错：{type(exc).__name__}，请查看 GitHub Actions 日志")
        raise
