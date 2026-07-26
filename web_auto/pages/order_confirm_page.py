# -*- coding: utf-8 -*-
"""
订单确认页面对象
对应文件: ruoyi-ui/src/views/front/order/confirm.vue
结构: 车型信息/选配内容(颜色+选装包)/交付信息(门店+意向金)/价格明细/底部提交栏
"""
from selenium.webdriver.common.by import By
from base_page import BasePage
from config import get_url


class OrderConfirmPage(BasePage):
    """订单确认页"""

    def __init__(self, driver):
        super().__init__(driver)
        self.vehicle_id = "1"

    # ============ 元素定位 (来源于 order/confirm.vue 实际结构) ============
    # 面包屑 (confirm.vue 行 3-8)
    BREADCRUMB = (By.CSS_SELECTOR, ".breadcrumb")

    # 车型信息 (行 12-38)
    VEHICLE_INFO_CARD = (By.CSS_SELECTOR, ".section-card")
    VEHICLE_NAME = (By.CSS_SELECTOR, ".vehicle-name")
    VEHICLE_PRICE_TEXT = (By.CSS_SELECTOR, ".vehicle-price")

    # 选配内容 (行 41-87)
    OPTION_ROW = (By.CSS_SELECTOR, ".option-row")
    COLOR_OPTIONS = (By.CSS_SELECTOR, ".color-option")
    COLOR_ACTIVE = (By.CSS_SELECTOR, ".color-option.active")
    PACKAGE_CARDS = (By.CSS_SELECTOR, ".package-card")
    PACKAGE_ACTIVE = (By.CSS_SELECTOR, ".package-card.active")

    # 交付信息 (行 90-135)
    DELIVERY_FORM = (By.CSS_SELECTOR, ".delivery-form")
    STORE_SELECT = (By.CSS_SELECTOR, ".delivery-form .el-select")
    STORE_DROPDOWN = (By.CSS_SELECTOR, ".el-select-dropdown")
    STORE_OPTIONS = (By.CSS_SELECTOR, ".el-select-dropdown__item")
    DEPOSIT_RADIOS = (By.CSS_SELECTOR, ".el-radio")

    # 价格明细 (行 138-170)
    PRICE_CARD = (By.CSS_SELECTOR, ".price-card")
    PRICE_ROWS = (By.CSS_SELECTOR, ".price-row")
    TOTAL_AMOUNT = (By.CSS_SELECTOR, ".total-amount")
    DEPOSIT_AMOUNT = (By.CSS_SELECTOR, ".deposit-amount")

    # 底部操作栏 (行 173-187)
    BOTTOM_BAR = (By.CSS_SELECTOR, ".bottom-bar")
    BAR_AMOUNT = (By.CSS_SELECTOR, ".bar-amount")
    SUBMIT_BTN = (By.CSS_SELECTOR, ".submit-btn")

    # 空状态
    EMPTY_STATE = (By.CSS_SELECTOR, ".order-confirm-page > .el-empty")

    # ============ 页面操作 ============
    def open_order_confirm(self, vehicle_id=None):
        """打开订单确认页"""
        if vehicle_id:
            self.vehicle_id = str(vehicle_id)
        url = get_url("home").replace("/front/home", f"/front/order/confirm?vehicleId={self.vehicle_id}")
        self.open(url)
        self.wait_loading_dismiss()
        return self

    def get_vehicle_name(self):
        """获取车型名称"""
        return self.find_visible(self.VEHICLE_NAME, timeout=15).text

    def get_vehicle_price_text(self):
        """获取车型价格文本"""
        return self.find_visible(self.VEHICLE_PRICE_TEXT).text

    # ============ 颜色选择 ============
    def get_color_count(self):
        """获取可选颜色数量"""
        return len(self.finds(self.COLOR_OPTIONS))

    def select_color(self, index=0):
        """选择颜色 (默认第一个)"""
        colors = self.finds(self.COLOR_OPTIONS)
        if index < len(colors):
            self.driver.execute_script("arguments[0].click();", colors[index])
            self.wait_loading_dismiss(timeout=5)

    def get_selected_color(self):
        """获取已选颜色"""
        try:
            el = self.find_visible(self.COLOR_ACTIVE, timeout=3)
            return el.find_element(By.CSS_SELECTOR, ".color-name-text").text
        except:
            return None

    # ============ 选装包 ============
    def get_package_count(self):
        """获取选装包数量"""
        return len(self.finds(self.PACKAGE_CARDS))

    def toggle_package(self, index=0):
        """切换选装包选择状态"""
        packages = self.finds(self.PACKAGE_CARDS)
        if index < len(packages):
            self.driver.execute_script("arguments[0].click();", packages[index])
            self.wait_loading_dismiss(timeout=5)

    def get_selected_package_count(self):
        """获取已选选装包数量"""
        return len(self.finds(self.PACKAGE_ACTIVE))

    # ============ 交付门店 ============
    def select_store(self, store_name=None):
        """
        选择交付门店
        不传 store_name 时选择第一个
        """
        self.click(self.STORE_SELECT)
        # 等待下拉选项出现 (替代固定 sleep)
        self.find_visible(self.STORE_OPTIONS, timeout=5)
        if store_name:
            option_locator = (By.XPATH, f"//li[contains(@class,'el-select-dropdown__item')]//span[contains(@class,'store-name') and contains(.,'{store_name}')]")
        else:
            option_locator = (By.CSS_SELECTOR, ".el-select-dropdown__item:first-child .store-name")
        try:
            self.click(option_locator)
        except:
            # 关闭下拉
            self.driver.execute_script("document.body.click();")

    def is_store_selected(self):
        """是否已选择门店"""
        try:
            el = self.find_visible(self.STORE_SELECT, timeout=3)
            input_el = el.find_element(By.CSS_SELECTOR, "input")
            return bool(input_el.get_attribute("value"))
        except:
            return False

    # ============ 意向金 ============
    def select_deposit(self, label_text="5%"):
        """选择意向金比例 (3%/5%/10%)"""
        radio_locator = (By.XPATH, f"//label[contains(@class,'el-radio')]//span[contains(.,'{label_text}')]")
        try:
            self.click(radio_locator)
        except:
            pass

    def get_deposit_amount(self):
        """获取意向金金额"""
        try:
            return self.find_visible(self.DEPOSIT_AMOUNT, timeout=3).text
        except:
            return None

    # ============ 价格明细 ============
    def get_total_amount(self):
        """获取订单总额"""
        try:
            return self.find_visible(self.TOTAL_AMOUNT, timeout=3).text
        except:
            return None

    def get_bar_amount(self):
        """获取底部意向金金额"""
        try:
            return self.find_visible(self.BAR_AMOUNT, timeout=3).text
        except:
            return None

    # ============ 提交订单 ============
    def submit_order(self):
        """点击提交订单"""
        self.click(self.SUBMIT_BTN)
        self.wait_loading_dismiss()

    def is_empty_state(self):
        """是否显示空状态"""
        return self.is_visible(self.EMPTY_STATE, timeout=3)

    # ============ 完整下单流程 ============
    def place_order(self, store_name=None, color_index=0, deposit_label="5%", package_indexes=None):
        """
        完整下单流程: 选颜色 + 选门店 + 选意向金 + (可选)选装包 + 提交
        """
        # 选择颜色
        if self.get_color_count() > 0:
            self.select_color(color_index)

        # 选择选装包
        if package_indexes:
            for idx in package_indexes:
                if idx < self.get_package_count():
                    self.toggle_package(idx)

        # 选择门店
        self.select_store(store_name)

        # 选择意向金
        self.select_deposit(deposit_label)

        # 提交订单
        self.submit_order()
        return self
