# -*- coding: utf-8 -*-
"""
首页页面对象
对应文件: ruoyi-ui/src/views/front/home/index.vue
结构: 平台统计 / Banner轮播 / 热门车型推荐 / 每日汽车热点 / 关注我们
"""
from selenium.webdriver.common.by import By
from base_page import BasePage
from config import get_url


class HomePage(BasePage):
    """首页"""

    # ============ 元素定位 (来源于 home/index.vue 实际结构) ============
    # 顶部导航 (layout.vue)
    LOGO = (By.CSS_SELECTOR, ".logo")
    LOGO_TEXT = (By.CSS_SELECTOR, ".logo-text")
    HEADER_SEARCH = (By.CSS_SELECTOR, ".header-search input")
    LOGIN_BTN = (By.XPATH, "//button[contains(@class,'login-btn') and contains(.,'登录')]")
    REGISTER_BTN = (By.XPATH, "//button[contains(@class,'register-btn') and contains(.,'注册')]")
    USER_AVATAR = (By.CSS_SELECTOR, ".user-info .el-avatar")
    USER_NICKNAME = (By.CSS_SELECTOR, ".nickname")

    # 平台统计 (home/index.vue 行 4-19)
    STATS_SECTION = (By.CSS_SELECTOR, ".stats-section")
    STATS_ITEMS = (By.CSS_SELECTOR, ".stats-item")
    STATS_VALUES = (By.CSS_SELECTOR, ".stats-num")
    STATS_LABELS = (By.CSS_SELECTOR, ".stats-label")

    # Banner轮播 (行 22-45)
    BANNER_SECTION = (By.CSS_SELECTOR, ".banner-section")
    BANNER_ITEMS = (By.CSS_SELECTOR, ".el-carousel__item")
    BANNER_TITLE = (By.CSS_SELECTOR, ".banner-title")
    BANNER_BTN = (By.CSS_SELECTOR, ".banner-btn")

    # 热门车型推荐 (行 48-104)
    HOT_VEHICLES_SECTION = (By.CSS_SELECTOR, ".hot-vehicles-section")
    HOT_VEHICLE_CARDS = (By.CSS_SELECTOR, ".hot-vehicles-grid .vehicle-card")
    VEHICLE_NAME = (By.CSS_SELECTOR, ".vehicle-name")
    VEHICLE_PRICE = (By.CSS_SELECTOR, ".vehicle-price")
    VIEW_ALL_VEHICLES_BTN = (By.XPATH, "//button[contains(@class,'el-button') and contains(.,'查看全部')]")

    # 每日汽车热点 (行 107-142)
    ARTICLES_SECTION = (By.CSS_SELECTOR, ".section:nth-of-type(4)")
    ARTICLE_CARDS = (By.CSS_SELECTOR, ".article-card")
    VIEW_MORE_ARTICLES_BTN = (By.XPATH, "//button[contains(@class,'el-button') and contains(.,'查看更多')]")

    # 关注我们 (行 145-221)
    SUBSCRIBE_SECTION = (By.CSS_SELECTOR, ".subscribe-card")

    # ============ 页面操作 ============
    def open_home(self):
        """打开首页"""
        self.open(get_url("home"))
        self.find_visible(self.STATS_SECTION, timeout=15)
        self.wait_loading_dismiss()
        return self

    def get_logo_text(self):
        """获取 Logo 文本"""
        return self.find_visible(self.LOGO_TEXT).text

    def is_logged_in(self):
        """判断是否已登录 (存在用户头像)"""
        return self.is_visible(self.USER_AVATAR, timeout=3)

    def get_user_nickname(self):
        """获取用户昵称"""
        if self.is_logged_in():
            return self.find_visible(self.USER_NICKNAME).text
        return None

    def click_login(self):
        """点击登录按钮"""
        self.click(self.LOGIN_BTN)

    def click_register(self):
        """点击注册按钮"""
        self.click(self.REGISTER_BTN)

    def search_vehicle(self, keyword):
        """顶部搜索车型"""
        self.input_text(self.HEADER_SEARCH, keyword)
        self.driver.execute_script("arguments[0].dispatchEvent(new KeyboardEvent('keyup', {key: \"Enter\"}));",
                                   self.find_visible(self.HEADER_SEARCH))
        self.wait_loading_dismiss(timeout=8)

    # ============ 统计数据 ============
    def get_stats_count(self):
        """获取统计项数量"""
        return len(self.finds(self.STATS_ITEMS))

    def get_stats_values(self):
        """获取所有统计数值"""
        elements = self.finds(self.STATS_VALUES)
        return [el.text for el in elements]

    def get_stats_labels(self):
        """获取所有统计标签"""
        elements = self.finds(self.STATS_LABELS)
        return [el.text for el in elements]

    # ============ Banner ============
    def get_banner_count(self):
        """获取 Banner 数量"""
        return len(self.finds(self.BANNER_ITEMS))

    def click_banner(self, index=0):
        """点击指定 Banner"""
        banners = self.finds(self.BANNER_ITEMS)
        if index < len(banners):
            banners[index].click()
            self.wait_loading_dismiss(timeout=8)

    # ============ 热门车型 ============
    def get_hot_vehicle_count(self):
        """获取热门车型数量"""
        return len(self.finds(self.HOT_VEHICLE_CARDS))

    def get_hot_vehicle_names(self):
        """获取热门车型名称列表"""
        cards = self.finds(self.HOT_VEHICLE_CARDS)
        names = []
        for card in cards:
            try:
                name_el = card.find_element(*self.VEHICLE_NAME)
                names.append(name_el.text)
            except:
                pass
        return names

    def click_hot_vehicle(self, index=0):
        """点击热门车型卡片 (跳转详情页)"""
        cards = self.finds(self.HOT_VEHICLE_CARDS)
        if index < len(cards):
            cards[index].click()
            self.wait_loading_dismiss(timeout=8)

    def click_view_all_vehicles(self):
        """点击查看全部车型"""
        self.click(self.VIEW_ALL_VEHICLES_BTN)
        self.wait_loading_dismiss(timeout=8)

    # ============ 文章资讯 ============
    def get_article_count(self):
        """获取文章数量"""
        return len(self.finds(self.ARTICLE_CARDS))

    def click_article(self, index=0):
        """点击文章卡片"""
        cards = self.finds(self.ARTICLE_CARDS)
        if index < len(cards):
            cards[index].click()
            self.wait_loading_dismiss(timeout=8)

    def click_view_more_articles(self):
        """点击查看更多文章"""
        self.click(self.VIEW_MORE_ARTICLES_BTN)
        self.wait_loading_dismiss(timeout=8)

    # ============ 导航菜单 (layout.vue) ============
    def goto_menu(self, menu_text):
        """点击顶部菜单: 首页/选车/预约试驾/AI选车/金融计算"""
        self.el_menu_item(menu_text)
        self.wait_loading_dismiss(timeout=8)

    def goto_home(self):
        """导航到首页"""
        self.goto_menu("首页")

    def goto_vehicle_list(self):
        """导航到选车"""
        self.goto_menu("选车")

    def goto_appointment(self):
        """导航到预约试驾"""
        self.goto_menu("预约试驾")

    def goto_ai(self):
        """导航到 AI 选车"""
        self.goto_menu("AI选车")

    def goto_finance(self):
        """导航到金融计算"""
        self.goto_menu("金融计算")

    def goto_user_center(self):
        """进入用户中心 (已登录状态)"""
        self.click(self.USER_AVATAR)
        # 等待下拉菜单出现
        locator = (By.XPATH, "//li[contains(@class,'el-dropdown-menu__item') and contains(.,'个人中心')]")
        self.find_clickable(locator, timeout=5)
        self.click(locator)
        self.wait_loading_dismiss(timeout=8)

    def goto_my_orders(self):
        """进入我的订单 (已登录状态)"""
        self.click(self.USER_AVATAR)
        locator = (By.XPATH, "//li[contains(@class,'el-dropdown-menu__item') and contains(.,'我的订单')]")
        self.find_clickable(locator, timeout=5)
        self.click(locator)
        self.wait_loading_dismiss(timeout=8)

    def logout(self):
        """退出登录"""
        self.click(self.USER_AVATAR)
        locator = (By.XPATH, "//li[contains(@class,'el-dropdown-menu__item') and contains(.,'退出登录')]")
        self.find_clickable(locator, timeout=5)
        self.click(locator)
