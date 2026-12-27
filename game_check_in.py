import requests
import datetime
from log import log_message

# 获取游戏签到请求头
def getgameheaders(token):
    gameheaders = {
        "Host": "api.kurobbs.com",
        "Accept": "application/json, text/plain, */*",
        "devcode": "2fba3859fe9bfe9099f2696b8648c2c6",
        "source": "h5",
        "Accept-Encoding": "gzip",
        "token": token,
        "version": "1.0.9",
        "versioncode": "1090",
        "osversion": "h5",
        "countrycode": "CN",
        "model": "2211133C",
        "lang": "zh-Hans",
        "ip": "10.0.2.233",
        "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
        "User-Agent": "okhttp/3.10.0"
    }
    return gameheaders




# 获取签到奖品
def getsignprize(gameheaders, gameId,serverId,roleId, userId):
    urlqueryRecord = "https://api.kurobbs.com/encourage/signIn/queryRecordV2"
    headers = gameheaders
    datasign = {
        "gameId": gameId,
        "serverId": serverId,
        "roleId": roleId,
        "userId": userId
    }
    response = requests.post(urlqueryRecord, headers=headers, data=datasign)
    # 检查响应状态码
    if response.status_code != 200:
        return f"奖励查询失败（HTTP {response.status_code}）"
    response_data = response.json()
    # 检查响应中的 code
    if response_data.get("code") != 200:
        return f"奖励查询失败（{response_data.get('msg', '未知错误')}）"
    data = response_data["data"]
    if isinstance(data, list):
        today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=8)).strftime("%Y-%m-%d")
        today_rewards = [r for r in data if str(r.get("sigInDate", "")).startswith(today)]
        if today_rewards:
            return "、".join(f"{r.get('goodsName', '?')} x{r.get('goodsNum', '?')}" for r in today_rewards)
    return "今日奖励记录暂未返回"

# 鸣潮签到
def mingchaosignin(gameheaders, wwroleId, userId, month):
    urlsignin = "https://api.kurobbs.com/encourage/signIn/v2"
    headers = gameheaders

    datasign = {
        "gameId": "3",
        "serverId": "76402e5b20be2c39f095a152090afddc",
        "roleId": wwroleId,
        "userId": userId,
        "reqMonth": month
    }
    response = requests.post(urlsignin, headers=headers, data=datasign)
    # 检查响应状态码
    if response.status_code != 200:
        return f"签到失败（HTTP {response.status_code}）"
    response_data = response.json()
    # 检查响应中的 code
    code = response_data.get("code")
    if code not in (200, 1511):
        return f"签到失败：{response_data.get('msg', '未知错误')}"
    status = "签到成功" if code == 200 else "今日已签到"
    reward = getsignprize(gameheaders, 3, "76402e5b20be2c39f095a152090afddc", wwroleId, userId)
    return f"{status}；奖励：{reward}"
    
#战双签到
def zhanshuangsignin(eeeroleId, userId, month,gameheaders):
    url = "https://api.kurobbs.com/encourage/signIn/v2"
    headers = gameheaders
    data = {
        'gameId': 2,
        'serverId': 1000,
        'roleId': eeeroleId,
        'userId': userId,
        'reqMonth': month
    }
    response = requests.post(url, headers=headers, data=data)
    # 检查响应状态码
    if response.status_code != 200:
        return f"签到失败（HTTP {response.status_code}）"
    response_data = response.json()
    # 检查响应中的 code
    code = response_data.get("code")
    if code not in (200, 1511):
        return f"签到失败：{response_data.get('msg', '未知错误')}"
    status = "签到成功" if code == 200 else "今日已签到"
    reward = getsignprize(gameheaders, 2, 1000, eeeroleId, userId)
    return f"{status}；奖励：{reward}"






    
def ww_game_check_in(token, wwroleId, userId, month):
    log_message("开始鸣潮签到")
    gameheaders = getgameheaders(token)
    result = mingchaosignin(gameheaders, wwroleId, userId, month)
    log_message("鸣潮：" + result)
    return result

def eee_game_check_in(token, eeeroleId, userId, month):
    log_message("开始战双签到")
    gameheaders = getgameheaders(token)
    result = zhanshuangsignin(eeeroleId, userId, month, gameheaders)
    log_message("战双：" + result)
    return result
