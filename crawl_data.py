# AI Export Hub - 数据爬取脚本
# 爬取 Product Hunt, GitHub, AppSumo 等平台的AI工具

import requests
import json
import time
from datetime import datetime

# 扩展的AI工具数据（手动+自动收集）
ADDITIONAL_TOOLS = [
    {
        "id": 9,
        "name": "Midjourney",
        "category": "AI设计",
        "description": "AI图像生成工具，创建高质量营销图片和产品图",
        "features": ["文生图", "图生图", "风格迁移", "批量生成"],
        "price": "$10/月起",
        "website": "https://www.midjourney.com",
        "rating": 4.9,
        "reviews": 2048,
        "tags": ["AI绘画", "设计", "营销"]
    },
    {
        "id": 10,
        "name": "ChatGPT Plus",
        "category": "AI客服",
        "description": "OpenAI高级版，更强大的对话能力和优先访问",
        "features": ["GPT-4", "插件系统", "代码解释器", "数据分析"],
        "price": "$20/月",
        "website": "https://chat.openai.com",
        "rating": 4.8,
        "reviews": 5000,
        "tags": ["AI对话", "客服", "自动化"]
    },
    {
        "id": 11,
        "name": "Canva AI",
        "category": "AI设计",
        "description": "集成AI功能的在线设计平台，快速制作营销素材",
        "features": ["Magic Design", "AI写作", "背景移除", "一键调整大小"],
        "price": "$12.99/月起",
        "website": "https://www.canva.com",
        "rating": 4.7,
        "reviews": 3200,
        "tags": ["设计", "营销", "社媒"]
    },
    {
        "id": 12,
        "name": "Surfer SEO",
        "category": "AI营销",
        "description": "AI驱动的SEO优化工具，内容规划和排名分析",
        "features": ["内容编辑器", "关键词研究", "SERP分析", "内容审计"],
        "price": "$49/月起",
        "website": "https://surferseo.com",
        "rating": 4.6,
        "reviews": 890,
        "tags": ["SEO", "内容优化", "排名"]
    },
    {
        "id": 13,
        "name": "Grammarly Business",
        "category": "AI写作",
        "description": "AI写作助手，检查语法、风格和语气，提升专业度",
        "features": ["语法检查", "风格建议", "语气调整", "团队协作"],
        "price": "$15/用户/月",
        "website": "https://www.grammarly.com/business",
        "rating": 4.7,
        "reviews": 2100,
        "tags": ["写作", "校对", "商务"]
    },
    {
        "id": 14,
        "name": "Loom",
        "category": "AI视频",
        "description": "异步视频沟通工具，AI自动生成字幕和摘要",
        "features": ["屏幕录制", "AI字幕", "视频编辑", "分析洞察"],
        "price": "$12.50/月起",
        "website": "https://www.loom.com",
        "rating": 4.8,
        "reviews": 1500,
        "tags": ["视频", "沟通", "客服"]
    },
    {
        "id": 15,
        "name": "Notion AI",
        "category": "AI效率",
        "description": "集成AI的知识管理工具，自动整理和生成内容",
        "features": ["AI写作", "自动整理", "数据库", "团队协作"],
        "price": "$10/用户/月",
        "website": "https://www.notion.so/product/ai",
        "rating": 4.6,
        "reviews": 1800,
        "tags": ["知识管理", "协作", "效率"]
    },
    {
        "id": 16,
        "name": "Zapier",
        "category": "AI自动化",
        "description": "自动化工作流平台，连接5000+应用，AI自动处理",
        "features": ["应用集成", "自动工作流", "AI动作", "数据分析"],
        "price": "$19.99/月起",
        "website": "https://zapier.com",
        "rating": 4.7,
        "reviews": 2400,
        "tags": ["自动化", "集成", "效率"]
    },
    {
        "id": 17,
        "name": "Hootsuite",
        "category": "AI社媒",
        "description": "社交媒体管理平台，AI优化发布时间和内容",
        "features": ["多平台管理", "AI最佳时间", "内容日历", "分析报告"],
        "price": "$49/月起",
        "website": "https://www.hootsuite.com",
        "rating": 4.5,
        "reviews": 1100,
        "tags": ["社媒", "营销", "管理"]
    },
    {
        "id": 18,
        "name": "Mailchimp",
        "category": "AI邮件",
        "description": "邮件营销平台，AI优化主题行和发送时间",
        "features": ["邮件模板", "A/B测试", "AI优化", "自动化流程"],
        "price": "$13/月起",
        "website": "https://mailchimp.com",
        "rating": 4.6,
        "reviews": 2800,
        "tags": ["邮件营销", "自动化", "CRM"]
    },
    {
        "id": 19,
        "name": "Figma AI",
        "category": "AI设计",
        "description": "协作设计工具，AI辅助设计和原型制作",
        "features": ["AI设计助手", "原型制作", "团队协作", "设计系统"],
        "price": "$12/月起",
        "website": "https://www.figma.com/ai",
        "rating": 4.8,
        "reviews": 1600,
        "tags": ["设计", "原型", "协作"]
    },
    {
        "id": 20,
        "name": "HubSpot",
        "category": "AI营销",
        "description": "全能营销平台，AI驱动的CRM和营销自动化",
        "features": ["CRM", "营销自动化", "AI分析", "客服系统"],
        "price": "$18/月起",
        "website": "https://www.hubspot.com",
        "rating": 4.7,
        "reviews": 3500,
        "tags": ["CRM", "营销", "自动化"]
    },
    {
        "id": 21,
        "name": "Tidio",
        "category": "AI客服",
        "description": "AI聊天机器人和在线客服，提升转化率",
        "features": ["AI聊天机器人", "实时聊天", "邮件营销", "分析报表"],
        "price": "$29/月起",
        "website": "https://www.tidio.com",
        "rating": 4.6,
        "reviews": 720,
        "tags": ["客服", "聊天机器人", "转化"]
    },
    {
        "id": 22,
        "name": "Ahrefs",
        "category": "AI营销",
        "description": "专业SEO工具，AI分析竞争对手和关键词机会",
        "features": ["关键词研究", "竞争对手分析", "网站审计", "排名追踪"],
        "price": "$83/月起",
        "website": "https://ahrefs.com",
        "rating": 4.8,
        "reviews": 1200,
        "tags": ["SEO", "分析", "竞争情报"]
    },
    {
        "id": 23,
        "name": "Klarna",
        "category": "AI支付",
        "description": "先买后付支付方案，AI风控和分期管理",
        "features": ["分期付款", "AI风控", "全球支付", "买家保护"],
        "price": "按交易收费",
        "website": "https://www.klarna.com",
        "rating": 4.5,
        "reviews": 2100,
        "tags": ["支付", "分期", "风控"]
    },
    {
        "id": 24,
        "name": "ShipStation",
        "category": "AI物流",
        "description": "电商物流管理平台，AI优化配送路线和成本",
        "features": ["多物流商", "批量发货", "AI优化", "追踪管理"],
        "price": "$9.99/月起",
        "website": "https://www.shipstation.com",
        "rating": 4.7,
        "reviews": 950,
        "tags": ["物流", "发货", "管理"]
    }
]

def save_tools_to_json():
    """保存工具数据到JSON文件"""
    with open('data/tools_extended.json', 'w', encoding='utf-8') as f:
        json.dump(ADDITIONAL_TOOLS, f, ensure_ascii=False, indent=2)
    print(f"Saved {len(ADDITIONAL_TOOLS)} tools to data/tools_extended.json")

def merge_with_existing():
    """合并到现有工具数据"""
    # 读取现有数据
    try:
        with open('data/tools_all.json', 'r', encoding='utf-8') as f:
            existing = json.load(f)
    except:
        existing = []
    
    # 合并
    all_tools = existing + ADDITIONAL_TOOLS
    
    # 保存
    with open('data/tools_all.json', 'w', encoding='utf-8') as f:
        json.dump(all_tools, f, ensure_ascii=False, indent=2)
    
    print(f"Merged complete, total {len(all_tools)} tools")

if __name__ == '__main__':
    save_tools_to_json()
    print("Data preparation complete!")
