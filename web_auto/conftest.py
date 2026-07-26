# -*- coding: utf-8 -*-
"""
pytest 全局 fixtures
提供 WebDriver 初始化、页面对象注入、环境校验
"""
import os
import sys
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
from selenium.webdriver.firefox.service import Service as FirefoxService

# 将当前目录加入 sys.path, 保证 import 正常
sys.path.insert(0, os.path.dirname(__file__))

from config import BROWSER_CONFIG, ensure_dirs
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.home_page import HomePage
from pages.vehicle_list_page import VehicleListPage
from pages.vehicle_detail_page import VehicleDetailPage
from pages.order_confirm_page import OrderConfirmPage


def create_driver():
    """根据配置创建 WebDriver 实例"""
    browser_type = BROWSER_CONFIG["type"].lower()
    options = None

    if browser_type == "chrome":
        options = webdriver.ChromeOptions()
        # 页面加载策略 (eager: DOM就绪即返回, 不等图片/字体)
        options.page_load_strategy = BROWSER_CONFIG.get("page_load_strategy", "normal")
        for opt in BROWSER_CONFIG.get("chrome_options", []):
            options.add_argument(opt)
        if BROWSER_CONFIG["headless"]:
            options.add_argument("--headless=new")
        # 禁用图片加载 (大幅提升页面加载速度, UI测试通常不需要图片)
        if BROWSER_CONFIG.get("disable_images", False):
            prefs = {"profile.managed_default_content_settings.images": 2}
            options.add_experimental_option("prefs", prefs)
        try:
            driver = webdriver.Chrome(options=options)
        except Exception:
            driver = webdriver.Chrome(options=options)

    elif browser_type == "edge":
        options = webdriver.EdgeOptions()
        options.page_load_strategy = BROWSER_CONFIG.get("page_load_strategy", "normal")
        for opt in BROWSER_CONFIG.get("chrome_options", []):
            options.add_argument(opt)
        if BROWSER_CONFIG["headless"]:
            options.add_argument("--headless")
        driver = webdriver.Edge(options=options)

    elif browser_type == "firefox":
        options = webdriver.FirefoxOptions()
        options.page_load_strategy = BROWSER_CONFIG.get("page_load_strategy", "normal")
        if BROWSER_CONFIG["headless"]:
            options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)

    else:
        raise ValueError(f"不支持的浏览器类型: {browser_type}")

    # 通用配置
    driver.implicitly_wait(BROWSER_CONFIG["implicit_wait"])
    driver.set_page_load_timeout(BROWSER_CONFIG["page_load_timeout"])
    driver.set_script_timeout(BROWSER_CONFIG["script_timeout"])
    driver.set_window_size(BROWSER_CONFIG["window_width"], BROWSER_CONFIG["window_height"])

    # 隐藏自动化特征 (避免被检测)
    driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
        "source": """
            Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
            window.navigator.chrome = { runtime: {} };
            Object.defineProperty(navigator, 'plugins', { get: () => [1, 2, 3] });
            Object.defineProperty(navigator, 'languages', { get: () => ['zh-CN', 'zh', 'en'] });
        """
    })

    return driver


# ============ pytest fixtures ============
@pytest.fixture(scope="function")
def driver():
    """WebDriver fixture (每个测试独立浏览器会话, 确保测试隔离)"""
    ensure_dirs()
    drv = create_driver()
    yield drv
    try:
        drv.quit()
    except Exception:
        pass


# driver_per_test 已移除, driver fixture 本身就是 function scope, 测试隔离更可靠


# ============ 页面对象 fixtures ============
@pytest.fixture
def login_page(driver):
    """登录页面对象"""
    return LoginPage(driver)


@pytest.fixture
def register_page(driver):
    """注册页面对象"""
    return RegisterPage(driver)


@pytest.fixture
def home_page(driver):
    """首页页面对象"""
    return HomePage(driver)


@pytest.fixture
def vehicle_list_page(driver):
    """车辆列表页面对象"""
    return VehicleListPage(driver)


@pytest.fixture
def vehicle_detail_page(driver):
    """车辆详情页面对象"""
    return VehicleDetailPage(driver)


@pytest.fixture
def order_confirm_page(driver):
    """订单确认页面对象"""
    return OrderConfirmPage(driver)


# ============ 公共 fixture: 已登录状态 (每个需要登录的测试独立登录) ============
@pytest.fixture
def logged_in_driver(driver, login_page):
    """已登录的 WebDriver (执行登录流程)"""
    login_page.open_login_page()
    login_page.login_as_user()
    return driver


@pytest.fixture
def logged_in_home(logged_in_driver, home_page):
    """已登录状态的首页"""
    home_page.open_home()
    return home_page
