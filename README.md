# 希腊华人自动化推送

自动化的希腊华人内容推送到飞书群。

## 功能

- **每日推送** (北京时间 09:00)
  - 周一：早安互动 + 小红书干货
  - 周二：午间干货（美食推荐）
  - 周三：晚间话题（互动话题）
  - 周四：早安互动 + 小红书避坑指南
  - 周五：午间干货 + 周末活动预告
  - 周六：晚间话题（自由聊天）
  - 周日：本周总结 + 下周预告

- **每周推送** (北京时间周一、周三、周五 08:00)
  - 周一：房产家居
  - 周三：子女教育
  - 周五：生活美食

## 配置

### 1. 设置 GitHub Secrets

在 GitHub 仓库 Settings → Secrets 中添加：

| Name | Value |
|------|-------|
| `FEISHU_WEBHOOK` | 飞书 Webhook URL |

### 2. 启用 Actions

在 GitHub 仓库 Actions 页面启用 workflow。

## 本地测试

```bash
pip install requests pytz
python scripts/send_daily.py
python scripts/send_weekly.py
```
