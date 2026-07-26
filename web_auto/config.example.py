# -*- coding: utf-8 -*-
"""
全局配置文件 (示例模板)
使用前请复制本文件为 config.py 并填写真实配置:
    cp config.example.py config.py
"""
import os
from selenium.webdriver.common.by import By

# ============ 环境配置 ============
# 被测站点地址 (示例值, 请替换为实际地址)
BASE_URL = "http://localhost:8088"

# 关键路由 (对应前端 router 配置)
URLS = {
    "login": "/login",                    # 登录页
    "register": "/front/register",        # 注册页
    "home": "/front/home",                # 首页
    "vehicle_list": "/front/vehicle",     # 车辆列表
    "vehicle_detail": "/front/vehicle/1", # 车辆详情
    "appointment": "/front/appointment",  # 预约试驾
    "order_confirm": "/front/order/confirm?vehicleId=1",  # 确认订单
    "order_list": "/front/order/list",    # 我的订单
    "user_center": "/front/user",         # 用户中心
    "ai": "/front/ai",                    # AI选车
    "finance": "/front/finance",          # 金融计算
}

# ============ 测试账号 (示例值, 请替换为真实账号) ============
# 注意: 用户端登录不需要验证码, 管理后台需要验证码
TEST_ACCOUNTS = {
    # 正常用户 (需在数据库中预先创建, status=1)
    "normal_user": {
        "phone": "13800000000",       # 示例手机号
        "password": "your_password",  # 示例密码
    },
    # 注册测试用临时账号 (每次运行动态生成, 避免重复)
    "register_template": {
        "phone_prefix": "138",  # 生成 138xxxxxxxx
        "password": "Test@123456",
        "nickname": "自动化测试用户",
        "city": "北京",
    },
}

# ============ 浏览器配置 ============
BROWSER_CONFIG = {
    "type": "chrome",          # chrome / edge / firefox
    "headless": False,         # True: 无头模式 (CI推荐); False: 有界面 (调试推荐)
    "implicit_wait": 10,       # 隐式等待秒数
    "page_load_timeout": 30,   # 页面加载超时
    "script_timeout": 30,      # 脚本执行超时
    "window_width": 1920,
    "window_height": 1080,
    # Chrome 选项
    "chrome_options": [
        "--disable-infobars",
        "--disable-extensions",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--start-maximized",
        "--disable-blink-features=AutomationControlled",  # 隐藏自动化特征
    ],
}

# ============ 元素定位策略说明 ============
# 项目前端基于 Vue3 + Element Plus, 元素定位优先级:
# 1. el-input 使用 placeholder 属性 (最稳定)
# 2. el-button 使用按钮文本 (//button[contains(text(),'xxx')])
# 3. 通用结构使用 CSS class (来源于实际 .vue 文件)
# 4. 动态列表使用 XPath 相对定位

# ============ 报告配置 ============
REPORT_CONFIG = {
    "output_dir": os.path.join(os.path.dirname(__file__), "reports"),
    "screenshot_dir": os.path.join(os.path.dirname(__file__), "screenshots"),
    "title": "汽车销售网站 Web 自动化测试报告",
    "description": "基于真实项目文件的 Selenium 自动化测试",
}


def get_url(key):
    """获取完整 URL"""
    return BASE_URL + URLS.get(key, "")


def ensure_dirs():
    """确保输出目录存在"""
    for d in [REPORT_CONFIG["output_dir"], REPORT_CONFIG["screenshot_dir"]]:
        os.makedirs(d, exist_ok=True)
