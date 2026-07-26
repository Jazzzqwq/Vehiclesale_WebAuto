# -*- coding: utf-8 -*-
"""
车辆详情页面对象
对应文件: ruoyi-ui/src/views/front/vehicle/detail.vue
结构: 面包屑/主图轮播/基本信息/车辆介绍/技术参数/可选颜色/配置/选装包/用户评价
"""
from selenium.webdriver.common.by import By
from base_page import BasePage
from config import get_url


class VehicleDetailPage(BasePage):
    """车辆详情页"""

    def __init__(self, driver):
        super().__init__(driver)
        self.vehicle_id = "1"  # 默认车辆 ID=1 (真实数据)

    # ============ 元素定位 (来源于 vehicle/detail.vue 实际结构) ============
    # 面包屑 (detail.vue 行 5-9)
    BREADCRUMB = (By.CSS_SELECTOR, ".breadcrumb")

    # 主图轮播 (行 14-29)
    VEHICLE_CAROUSEL = (By.CSS_SELECTOR, ".vehicle-carousel")
    CAROUSEL_IMAGES = (By.CSS_SELECTOR, ".carousel-image")

    # 基本信息 (行 31-92)
    VEHICLE_TITLE = (By.CSS_SELECTOR, ".vehicle-title")
    VEHICLE_TAGS = (By.CSS_SELECTOR, ".vehicle-tags .el-tag")
    PRICE_LABEL = (By.CSS_SELECTOR, ".price-label")
    PRICE_VALUE = (By.CSS_SELECTOR, ".price-value")
    SALE_STATUS_TAG = (By.CSS_SELECTOR, ".vehicle-price-row .el-tag")
    INFO_ITEMS = (By.CSS_SELECTOR, ".info-item")
    INFO_LABELS = (By.CSS_SELECTOR, ".info-label")
    INFO_VALUES = (By.CSS_SELECTOR, ".info-value")

    # 操作按钮 (行 73-92)
    BUY_BTN = (By.XPATH, "//button[contains(@class,'el-button--danger') and contains(.,'立即购买')]")
    BUY_BTN_DISABLED = (By.XPATH, "//button[contains(@class,'el-button--danger') and @disabled]")
    APPOINTMENT_BTN = (By.XPATH, "//button[contains(.,'立即预约')]")
    FAVORITE_BTN = (By.XPATH, "//button[contains(.,'加入收藏') or contains(.,'取消收藏')]")
    SHARE_BTN = (By.XPATH, "//button[contains(.,'分享')]")

    # 车辆介绍 (行 98-106)
    DESCRIPTION_CARD = (By.CSS_SELECTOR, ".detail-card")
    VEHICLE_DESCRIPTION = (By.CSS_SELECTOR, ".vehicle-description")

    # 技术参数 (行 109-121)
    SPEC_DESCRIPTIONS = (By.CSS_SELECTOR, ".el-descriptions")
    SPEC_LABELS = (By.CSS_SELECTOR, ".el-descriptions__label")
    SPEC_VALUES = (By.CSS_SELECTOR, ".el-descriptions__content")

    # 可选颜色 (行 124-137)
    COLOR_LIST = (By.CSS_SELECTOR, ".color-list")
    COLOR_ITEMS = (By.CSS_SELECTOR, ".color-item")
    COLOR_CIRCLES = (By.CSS_SELECTOR, ".color-circle")
    COLOR_NAMES = (By.CSS_SELECTOR, ".color-name")

    # 配置信息 (行 140-151)
    CONFIG_TABLE = (By.CSS_SELECTOR, ".el-table")

    # 选装包 (行 154-171)
    PACKAGE_ITEMS = (By.CSS_SELECTOR, ".package-item")

    # 用户评价 (行 174-213)
    REVIEW_CARD = (By.CSS_SELECTOR, ".detail-card:last-child")
    REVIEW_AVG_SCORE = (By.CSS_SELECTOR, ".review-avg-score")
    REVIEW_LIST = (By.CSS_SELECTOR, ".review-list")
    REVIEW_ITEMS = (By.CSS_SELECTOR, ".review-item")
    REVIEW_EMPTY = (By.CSS_SELECTOR, ".el-empty")

    # 空状态 (行 216)
    EMPTY_STATE = (By.CSS_SELECTOR, ".vehicle-detail-page > .el-empty")

    # ============ 页面操作 ============
    def open_vehicle_detail(self, vehicle_id=None):
        """打开车辆详情页, 加载完成后等待数据渲染"""
        if vehicle_id:
            self.vehicle_id = str(vehicle_id)
        url = get_url("home").replace("/front/home", f"/front/vehicle/{self.vehicle_id}")
        self.open(url)
        self.wait_loading_dismiss(timeout=15)
        # 额外等待: API 返回数据后 Vue 才会渲染元素
        self.sleep(1)
        return self

    def get_vehicle_title(self, timeout=15):
        """获取车辆标题, 超时前先检查是否空状态"""
        if self.is_empty_state():
            raise AssertionError("页面显示'车辆不存在或已下架', 无法获取标题 - 请检查数据库中是否有 ID={} 的车辆且已上架".format(self.vehicle_id))
        return self.find_visible(self.VEHICLE_TITLE, timeout=timeout).text

    def get_vehicle_price(self):
        """获取车辆价格"""
        return self.find_visible(self.PRICE_VALUE).text

    def get_sale_status(self):
        """获取销售状态"""
        try:
            return self.find_visible(self.SALE_STATUS_TAG, timeout=3).text
        except:
            return None

    def get_vehicle_tags(self):
        """获取车辆标签 (新能源/热销/推荐)"""
        tags = self.finds(self.VEHICLE_TAGS)
        return [tag.text for tag in tags if tag.text]

    def get_basic_info(self):
        """获取基本信息 (品牌/车系/车型/能源类型/浏览量)"""
        labels = self.finds(self.INFO_LABELS)
        values = self.finds(self.INFO_VALUES)
        info = {}
        for i in range(min(len(labels), len(values))):
            info[labels[i].text] = values[i].text
        return info

    def get_description(self):
        """获取车辆介绍"""
        try:
            return self.find_visible(self.VEHICLE_DESCRIPTION, timeout=3).text
        except:
            return None

    def get_spec_count(self):
        """获取技术参数数量"""
        return len(self.finds(self.SPEC_LABELS))

    def get_specs(self):
        """获取所有技术参数"""
        labels = self.finds(self.SPEC_LABELS)
        values = self.finds(self.SPEC_VALUES)
        specs = {}
        for i in range(min(len(labels), len(values))):
            specs[labels[i].text] = values[i].text
        return specs

    def get_color_count(self):
        """获取可选颜色数量"""
        return len(self.finds(self.COLOR_ITEMS))

    def get_color_names(self):
        """获取颜色名称列表"""
        els = self.finds(self.COLOR_NAMES)
        return [el.text for el in els if el.text]

    def get_package_count(self):
        """获取选装包数量"""
        return len(self.finds(self.PACKAGE_ITEMS))

    def get_review_count(self):
        """获取评价数量"""
        return len(self.finds(self.REVIEW_ITEMS))

    def get_review_avg_score(self):
        """获取评价平均分"""
        try:
            return self.find_visible(self.REVIEW_AVG_SCORE, timeout=3).text
        except:
            return None

    def is_empty_state(self):
        """是否显示空状态 (车辆不存在)"""
        return self.is_visible(self.EMPTY_STATE, timeout=3)

    # ============ 操作按钮 ============
    def is_buy_button_enabled(self):
        """立即购买按钮是否可用 (saleStatus=1 时可用)"""
        return self.is_visible(self.BUY_BTN, timeout=3) and not self.is_visible(self.BUY_BTN_DISABLED, timeout=1)

    def click_buy(self):
        """点击立即购买"""
        self.click(self.BUY_BTN)
        self.wait_loading_dismiss()

    def click_appointment(self):
        """点击立即预约"""
        self.click(self.APPOINTMENT_BTN)
        self.wait_loading_dismiss(timeout=5)

    def click_favorite(self):
        """点击加入收藏/取消收藏"""
        self.click(self.FAVORITE_BTN)
        self.wait_loading_dismiss(timeout=5)

    def get_favorite_btn_text(self):
        """获取收藏按钮文本"""
        try:
            return self.find_visible(self.FAVORITE_BTN, timeout=3).text
        except:
            return None

    def click_share(self):
        """点击分享"""
        self.click(self.SHARE_BTN)
        self.wait_loading_dismiss(timeout=5)
