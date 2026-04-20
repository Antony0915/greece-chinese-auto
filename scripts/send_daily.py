#!/usr/bin/env python3
"""
希腊华人每日内容推送脚本
每天 09:00 (北京时间) 执行
"""

import os
import requests
import json
from datetime import datetime

# 飞书 Webhook
WEBHOOK = os.environ.get("FEISHU_WEBHOOK")
if not WEBHOOK:
    WEBHOOK = "https://open.feishu.cn/open-apis/bot/v2/hook/0fbf74a0-4edf-476e-a927-7685dff16bbb"

# 根据星期几选择内容
def get_day_of_week():
    # 北京时间 = UTC+8
    import pytz
    tz = pytz.timezone('Asia/Shanghai')
    return datetime.now(tz).weekday()

# 内容模板库
templates = {
    0: {  # 周一
        "type": "早安互动 + 小红书干货",
        "content": """☀️ 早安，希腊！
新的一周开始了～

【今日话题】
{question}

我先来：{answer}

评论区等你～

━━━━━━━━━━━━━━━━

📝 小红书干货
今天适合发布：{note_type}
话题：{topic}"""
    },
    1: {  # 周二
        "type": "午间干货（美食推荐）",
        "content": """🍽️ 午餐时间到！
分享一个在雅典的生活小技巧：

【{theme}】
{content}

大家还有什么私藏？
评论区分享出来，帮到更多人～"""
    },
    2: {  # 周三
        "type": "晚间话题（互动话题）",
        "content": """🌙 今晚聊个话题：

【{topic}】

我先说：{my_share}
评论区等你分享～"""
    },
    3: {  # 周四
        "type": "早安互动 + 小红书避坑指南",
        "content": """☀️ 早安，希腊！

【今日避坑】
{pitfall}

💡 避坑建议：
{advice}

━━━━━━━━━━━━━━━━

📝 小红书避坑指南
今天分享：{pitfall_topic}"""
    },
    4: {  # 周五
        "type": "午间干货 + 周末活动预告",
        "content": """🍽️ 周末前最后一波干货！

【{theme}】
{content}

━━━━━━━━━━━━━━━━

🎉 周末活动预告
{weekend_preview}"""
    },
    5: {  # 周六
        "type": "晚间话题（自由聊天）",
        "content": """🌙 周六愉快！

【今晚自由聊】
{free_topic}

大家周末都怎么安排？
评论区聊聊～"""
    },
    6: {  # 周日
        "type": "本周总结 + 下周预告",
        "content": """📅 本周总结

本周精选话题：
{summary}

━━━━━━━━━━━━━━━━

🔮 下周预告
{next_week_preview}

大家下周见～"""
    }
}

# 内容填充函数
def fill_content(day):
    template = templates[day]

    if day == 0:
        questions = [
            "你们每天早上习惯喝什么？",
            "早餐一般吃什么？",
            "这周有什么计划？"
        ]
        answers = [
            "我早上喜欢来杯希腊咖啡☕",
            "最近爱上了希腊酸奶+蜂蜜",
            "准备去萨罗尼克湾转转"
        ]
        note_types = ["干货分享", "经验笔记", "生活记录"]
        topics = [
            "在希腊如何找到好房源",
            "雅典交通出行全攻略",
            "希腊日常生活成本揭秘"
        ]
        return template["content"].format(
            question=questions[day % 3],
            answer=answers[day % 3],
            note_type=note_types[day % 3],
            topic=topics[day % 3]
        )

    elif day == 1:
        themes = ["租房攻略", "超市推荐", "交通出行"]
        contents = [
            "在雅典租房，这些事你必须知道...\n1. 优先找靠谱中介\n2. 合同要双语版\n3. 押金一般1个月房租",
            "雅典超市对比：\n• Lidl：最便宜\n• Sklavenitis：品种全\n• AB：品质不错",
            "雅典公交攻略：\n• 地铁月票€30\n• 公交卡可以充值\n• 记得打票！"
        ]
        return template["content"].format(
            theme=themes[day % 3],
            content=contents[day % 3]
        )

    elif day == 2:
        topics = [
            "来希腊后，你最大的改变是什么？",
            "在希腊最想念国内的什么？",
            "希腊生活教会了你什么？"
        ]
        shares = [
            "我学会了慢下来享受生活",
            "最想念国内的外卖和快递速度",
            "学会了更独立处理各种事情"
        ]
        return template["content"].format(
            topic=topics[day % 3],
            my_share=shares[day % 3]
        )

    elif day == 3:
        pitfalls = [
            "换汇骗局：有人用假钞换真钞",
            "租房黑中介：收了钱就跑路",
            "代购陷阱：高额关税让你血亏"
        ]
        advices = [
            "✅ 找正规银行或兑换点\n✅ 当面点清\n✅ 不要贪图小便宜",
            "✅ 查中介资质\n✅ 看房东房产证\n✅ 合同要公正",
            "✅ 了解希腊海关规定\n✅ 保留购物小票\n✅ 控制数量"
        ]
        pitfall_topics = [
            "希腊换汇避坑指南",
            "租房合同避坑要点",
            "代购入关注意事项"
        ]
        return template["content"].format(
            pitfall=pitfalls[day % 3],
            advice=advices[day % 3],
            pitfall_topic=pitfall_topics[day % 3]
        )

    elif day == 4:
        themes = ["省钱技巧", "周末去哪", "美食推荐"]
        contents = [
            "雅典生活省钱妙招：\n• 周三周四逛超市，经常打折\n• 晚上8点后面包店清货\n• 周末去集市买菜",
            "周末好去处：\n• 苏尼翁角看日落\n• 莱夫卡扎岛一日游\n• 利卡维多斯山徒步",
            "雅典美食推荐：\n• O Thanasis的烤肉\n• Moussaka必尝\n• 找个海边的 taverna"
        ]
        previews = [
            "周日有Open Air Cinema",
            "周六卫城博物馆免费参观",
            "周末海边烧烤约起来"
        ]
        return template["content"].format(
            theme=themes[day % 3],
            content=contents[day % 3],
            weekend_preview=previews[day % 3]
        )

    elif day == 5:
        topics = [
            "周末你们都做什么？",
            "希腊哪里适合遛娃？",
            "推荐一个私藏的小众景点"
        ]
        return template["content"].format(
            free_topic=topics[day % 3]
        )

    else:  # 周日
        summaries = [
            "本周我们聊了租房、美食、生活技巧",
            "本周精选：交通攻略、省钱妙招",
            "本周话题：希腊文化、入乡随俗"
        ]
        previews = [
            "下周：房产、子女教育、法律税务",
            "下周预告：健康医疗、工作就业",
            "下周精彩：生活美食、法律税务"
        ]
        return template["content"].format(
            summary=summaries[day % 3],
            next_week_preview=previews[day % 3]
        )

def send_to_feishu(content):
    """发送到飞书"""
    url = WEBHOOK
    payload = {
        "msg_type": "text",
        "content": {
            "text": f"【可直接复制】\n━━━━━━━━━━━━━━━━\n{content}\n━━━━━━━━━━━━━━━━\n📅 {datetime.now().strftime('%Y-%m-%d %H:%M')} | 希腊华人互助"
        }
    }

    response = requests.post(url, json=payload)
    result = response.json()

    if result.get("code") == 0:
        print("✅ 飞书消息发送成功")
        return True
    else:
        print(f"❌ 发送失败: {result}")
        return False

if __name__ == "__main__":
    print(f"📅 当前日期: {datetime.now().strftime('%Y-%m-%d')}")

    day = get_day_of_week()
    print(f"📆 今天星期: {day + 1} (0=周一)")

    content = fill_content(day)
    print(f"\n📝 生成内容:\n{content}")

    send_to_feishu(content)
