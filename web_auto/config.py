# -*- coding: utf-8 -*-
"""
全局配置文件
基于实际项目 ruoyi-ui 前端结构 (Vite 开发服务器默认端口 8088)
"""
import os
from selenium.webdriver.common.by import By

# ============ 环境配置 ============
# 前端开发服务器地址 (Vite 默认端口 8088, 避免 Chrome ERR_UNSAFE_PORT)
BASE_URL = "http://localhost:8088"

# 关键路由 (来源于 ruoyi-ui/src/router/index.js)
URLS = {
    "login": "/login",                    # 登录页 (用户+管理后台双模式)
    "register": "/front/register",        # 注册页
    "home": "/front/home",                # 首页
    "vehicle_list": "/front/vehicle",     # 车辆列表
    "vehicle_detail": "/front/vehicle/1", # 车辆详情 (车辆ID=1, 真实数据)
    "appointment": "/front/appointment",  # 预约试驾
    "order_confirm": "/front/order/confirm?vehicleId=1",  # 确认订单
    "order_list": "/front/order/list",    # 我的订单
    "user_center": "/front/user",         # 用户中心
    "ai": "/front/ai",                    # AI选车
    "finance": "/front/finance",          # 金融计算
}

# ============ 测试账号 ============
# 注意: 用户端登录不需要验证码, 管理后台需要验证码
TEST_ACCOUNTS = {
    # 正常用户 (需在数据库中预先创建, status=1)
    "normal_user": {
        "phone": "18100000000",
        "password": "111111",
    },
    # 注册测试用临时账号 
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
    "headless": True,         # True: 无头模式 (CI推荐); False: 有界面 (调试推荐)
    "implicit_wait": 3,        # 隐式等待秒数 (降低, 主要依赖显式等待)
    "page_load_timeout": 20,   # 页面加载超时
    "script_timeout": 20,      # 脚本执行超时
    "window_width": 1920,
    "window_height": 1080,
    # 页面加载策略: normal(全部等待) / eager(DOM就绪) / none(不等待)
    "page_load_strategy": "eager",
    # 禁用图片加载 (大幅提升页面加载速度, UI功能测试不需要图片渲染)
    "disable_images": True,
    # Chrome 选项 (已优化, 关闭不必要的功能提升速度)
    "chrome_options": [
        "--disable-infobars",
        "--disable-extensions",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--start-maximized",
        "--disable-blink-features=AutomationControlled",  # 隐藏自动化特征
        # 性能优化: 禁用不需要的服务
        "--disable-translate",
        "--disable-sync",
        "--disable-background-networking",
        "--disable-default-apps",
        "--disable-component-extensions-with-background-pages",
        "--mute-audio",  # 静音, 避免视频/音频干扰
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
