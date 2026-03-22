# AI Export Hub - 跨境电商AI工具目录
# AI Export Hub - Cross-border E-commerce AI Tools Directory
from flask import Flask, render_template, jsonify, request
import json
import os
from datetime import datetime

app = Flask(__name__)

# 基础数据 - AI工具（8个）
BASE_TOOLS = [
    {
        "id": 1,
        "name": "SEO Bot",
        "category": "AI营销",
        "description": "AI驱动的SEO文章生成器，3分钟生成优化内容",
        "features": ["关键词优化", "自动排版", "多语言支持"],
        "price": "$29/月起",
        "website": "https://seo-bot-qrk9.onrender.com",
        "rating": 4.8,
        "reviews": 128,
        "tags": ["SEO", "内容营销", "AI写作"]
    },
    {
        "id": 2,
        "name": "Shopify Magic",
        "category": "AI建站",
        "description": "Shopify官方AI工具，自动生成产品描述和营销文案",
        "features": ["产品描述", "邮件营销", "广告文案"],
        "price": "免费(Shopify用户)",
        "website": "https://www.shopify.com/magic",
        "rating": 4.5,
        "reviews": 256,
        "tags": ["Shopify", "电商", "AI文案"]
    },
    {
        "id": 3,
        "name": "DeepL Pro",
        "category": "AI翻译",
        "description": "专业级AI翻译，支持31种语言，准确率高",
        "features": ["文档翻译", "API集成", "术语库"],
        "price": "$8.99/月起",
        "website": "https://www.deepl.com/pro",
        "rating": 4.9,
        "reviews": 512,
        "tags": ["翻译", "本地化", "API"]
    },
    {
        "id": 4,
        "name": "Jasper AI",
        "category": "AI营销",
        "description": "企业级AI写作助手，营销文案、博客、社交媒体",
        "features": ["品牌声音", "团队协作", "SEO优化"],
        "price": "$49/月起",
        "website": "https://www.jasper.ai",
        "rating": 4.6,
        "reviews": 342,
        "tags": ["AI写作", "营销", "企业"]
    },
    {
        "id": 5,
        "name": "ChatGPT API",
        "category": "AI客服",
        "description": "OpenAI官方API，构建智能客服和自动化工作流",
        "features": ["对话机器人", "多轮对话", "自定义训练"],
        "price": "按量付费",
        "website": "https://openai.com/api",
        "rating": 4.7,
        "reviews": 1024,
        "tags": ["客服", "API", "自动化"]
    },
    {
        "id": 6,
        "name": "Copy.ai",
        "category": "AI营销",
        "description": "AI营销文案生成器，广告、邮件、社交媒体",
        "features": ["90+模板", "多语言", "团队协作"],
        "price": "$36/月起",
        "website": "https://www.copy.ai",
        "rating": 4.4,
        "reviews": 198,
        "tags": ["文案", "广告", "社媒"]
    },
    {
        "id": 7,
        "name": "AfterShip",
        "category": "AI物流",
        "description": "全球物流追踪平台，自动更新运输状态",
        "features": ["700+物流商", "自动通知", "数据分析"],
        "price": "$9/月起",
        "website": "https://www.aftership.com",
        "rating": 4.5,
        "reviews": 276,
        "tags": ["物流", "追踪", "电商"]
    },
    {
        "id": 8,
        "name": "Stripe",
        "category": "AI支付",
        "description": "全球支付平台，支持135+货币，AI防欺诈",
        "features": ["全球支付", "订阅管理", "税务自动化"],
        "price": "2.9%+30¢/笔",
        "website": "https://stripe.com",
        "rating": 4.8,
        "reviews": 892,
        "tags": ["支付", "全球", "订阅"]
    }
]

# 加载扩展数据
def load_extended_tools():
    """从JSON文件加载更多工具"""
    try:
        with open('data/tools_extended.json', 'r', encoding='utf-8') as f:
            extended = json.load(f)
            # 调整ID避免冲突
            for i, tool in enumerate(extended):
                tool['id'] = len(BASE_TOOLS) + i + 1
            return extended
    except:
        return []

# 合并所有工具
EXTENDED_TOOLS = load_extended_tools()
TOOLS_DATA = BASE_TOOLS + EXTENDED_TOOLS

@app.route('/')
def home():
    """首页 - 展示所有工具"""
    categories = list(set([tool['category'] for tool in TOOLS_DATA]))
    return render_template('index.html', 
                         tools=TOOLS_DATA, 
                         categories=categories,
                         total_tools=len(TOOLS_DATA))

@app.route('/tool/<int:tool_id>')
def tool_detail(tool_id):
    """工具详情页"""
    tool = next((t for t in TOOLS_DATA if t['id'] == tool_id), None)
    if not tool:
        return "Tool not found", 404
    return render_template('detail.html', tool=tool)

@app.route('/category/<category>')
def category(category):
    """分类页面"""
    tools = [t for t in TOOLS_DATA if t['category'] == category]
    return render_template('category.html', 
                         tools=tools, 
                         category=category)

@app.route('/api/tools')
def api_tools():
    """API - 获取所有工具"""
    return jsonify(TOOLS_DATA)

@app.route('/api/search')
def api_search():
    """API - 搜索工具"""
    query = request.args.get('q', '').lower()
    if not query:
        return jsonify(TOOLS_DATA)
    
    results = []
    for tool in TOOLS_DATA:
        if (query in tool['name'].lower() or 
            query in tool['description'].lower() or
            query in tool['category'].lower() or
            any(query in tag.lower() for tag in tool['tags'])):
            results.append(tool)
    
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
