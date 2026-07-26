# -*- coding: utf-8 -*-
"""
车辆列表页面对象
对应文件: ruoyi-ui/src/views/front/vehicle/list.vue
结构: 筛选栏(品牌/能源/分类/价格/状态/搜索) + 车辆卡片网格 + 分页 + 浮动对比栏
"""
from selenium.webdriver.common.by import By
from base_page import BasePage
from config import get_url


class VehicleListPage(BasePage):
    """车辆列表页"""

    # ============ 元素定位 (来源于 vehicle/list.vue 实际结构) ============
    # 筛选栏 (list.vue 行 4-96)
    FILTER_CARD = (By.CSS_SELECTOR, ".filter-card")
    FILTER_ROWS = (By.CSS_SELECTOR, ".filter-row")
    FILTER_TAGS = (By.CSS_SELECTOR, ".filter-tag")
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='输入车名/品牌/系列']")

    # 车辆列表 (行 99-172)
    VEHICLE_GRID = (By.CSS_SELECTOR, ".vehicle-grid")
    VEHICLE_CARDS = (By.CSS_SELECTOR, ".vehicle-card")
    VEHICLE_NAME = (By.CSS_SELECTOR, ".vehicle-name")
    VEHICLE_PRICE = (By.CSS_SELECTOR, ".vehicle-price")
    VEHICLE_BRAND = (By.CSS_SELECTOR, ".meta-item")
    VIEW_DETAIL_BTN = (By.XPATH, ".//button[contains(.,'查看详情')]")
    COMPARE_BTN = (By.XPATH, ".//button[contains(.,'对比') or contains(.,'已加入')]")

    # 空状态 (行 174)
    EMPTY_STATE = (By.CSS_SELECTOR, ".el-empty")

    # 分页 (行 161-171)
    PAGINATION = (By.CSS_SELECTOR, ".el-pagination")
    PAGINATION_TOTAL = (By.CSS_SELECTOR, ".el-pagination__total")
    PAGE_SIZE_SELECT = (By.CSS_SELECTOR, ".el-pagination .el-select")
    PAGE_NEXT = (By.CSS_SELECTOR, ".btn-next")
    PAGE_PREV = (By.CSS_SELECTOR, ".btn-prev")
    PAGE_NUMBER = (By.CSS_SELECTOR, ".el-pager .number")

    # 浮动对比栏 (行 178-196)
    COMPARE_BAR = (By.CSS_SELECTOR, ".compare-bar")
    COMPARE_BAR_ITEMS = (By.CSS_SELECTOR, ".compare-bar-item")
    COMPARE_CLEAR_BTN = (By.XPATH, "//div[contains(@class,'compare-bar')]//button[contains(.,'清空')]")
    COMPARE_START_BTN = (By.XPATH, "//div[contains(@class,'compare-bar')]//button[contains(.,'开始对比')]")

    # ============ 页面操作 ============
    def open_vehicle_list(self):
        """打开车辆列表页"""
        self.open(get_url("vehicle_list"))
        self.find_visible(self.FILTER_CARD, timeout=15)
        self.wait_loading_dismiss()
        return self

    def search_vehicle(self, keyword):
        """搜索车辆"""
        self.input_text(self.SEARCH_INPUT, keyword)
        self.driver.execute_script(
            "arguments[0].dispatchEvent(new KeyboardEvent('keyup', {key: \"Enter\"}));",
            self.find_visible(self.SEARCH_INPUT)
        )
        self.wait_loading_dismiss()

    def clear_search(self):
        """清空搜索"""
        clear_btn = (By.CSS_SELECTOR, ".search-row .el-input__clear")
        if self.is_visible(clear_btn, timeout=3):
            self.click(clear_btn)
            self.wait_loading_dismiss()

    # ============ 筛选操作 ============
    def click_filter_tag(self, row_index, tag_text):
        """
        点击筛选标签
        row_index: 0=品牌 1=能源 2=分类 3=价格 4=状态
        tag_text: 标签文本 (如 "全部", "10万以下", "在售")
        """
        rows = self.finds(self.FILTER_ROWS)
        if row_index < len(rows):
            tag_locator = (By.XPATH, f".//span[contains(@class,'filter-tag') and contains(.,'{tag_text}')]")
            try:
                tag = rows[row_index].find_element(*tag_locator)
                self.driver.execute_script("arguments[0].click();", tag)
                self.wait_loading_dismiss()
            except:
                pass

    def filter_by_brand(self, brand_name):
        """按品牌筛选"""
        self.click_filter_tag(0, brand_name)

    def filter_by_energy(self, energy_name):
        """按能源类型筛选"""
        self.click_filter_tag(1, energy_name)

    def filter_by_category(self, category_name):
        """按分类筛选"""
        self.click_filter_tag(2, category_name)

    def filter_by_price(self, price_text):
        """按价格筛选 (如 "10万以下", "10-20万")"""
        self.click_filter_tag(3, price_text)

    def filter_by_status(self, status_text):
        """按销售状态筛选 (全部/在售/即将上市)"""
        self.click_filter_tag(4, status_text)

    def clear_all_brand_filter(self):
        """清除品牌筛选 (点击全部)"""
        self.click_filter_tag(0, "全部")

    # ============ 车辆列表 ============
    def get_vehicle_count(self):
        """获取当前页车辆数量"""
        return len(self.finds(self.VEHICLE_CARDS))

    def get_vehicle_names(self):
        """获取所有车辆名称"""
        cards = self.finds(self.VEHICLE_CARDS)
        names = []
        for card in cards:
            try:
                name_el = card.find_element(*self.VEHICLE_NAME)
                names.append(name_el.text)
            except:
                pass
        return names

    def get_vehicle_prices(self):
        """获取所有车辆价格"""
        cards = self.finds(self.VEHICLE_CARDS)
        prices = []
        for card in cards:
            try:
                price_el = card.find_element(*self.VEHICLE_PRICE)
                prices.append(price_el.text)
            except:
                pass
        return prices

    def click_vehicle_card(self, index=0):
        """点击车辆卡片 (跳转详情页)"""
        cards = self.finds(self.VEHICLE_CARDS)
        if index < len(cards):
            cards[index].click()
            self.wait_loading_dismiss()

    def click_view_detail(self, index=0):
        """点击查看详情按钮"""
        cards = self.finds(self.VEHICLE_CARDS)
        if index < len(cards):
            btn = cards[index].find_element(*self.VIEW_DETAIL_BTN)
            self.driver.execute_script("arguments[0].click();", btn)
            self.wait_loading_dismiss()

    def is_empty_state(self):
        """是否显示空状态"""
        return self.is_visible(self.EMPTY_STATE, timeout=3)

    # ============ 对比功能 ============
    def add_to_compare(self, index=0):
        """添加到对比列表"""
        cards = self.finds(self.VEHICLE_CARDS)
        if index < len(cards):
            btn = cards[index].find_element(*self.COMPARE_BTN)
            self.driver.execute_script("arguments[0].click();", btn)
            self.wait_loading_dismiss(timeout=5)

    def get_compare_list_count(self):
        """获取对比列表数量"""
        if self.is_visible(self.COMPARE_BAR, timeout=3):
            return len(self.finds(self.COMPARE_BAR_ITEMS))
        return 0

    def start_compare(self):
        """开始对比"""
        self.click(self.COMPARE_START_BTN)
        self.wait_loading_dismiss()

    def clear_compare(self):
        """清空对比列表"""
        self.click(self.COMPARE_CLEAR_BTN)
        self.wait_loading_dismiss(timeout=5)

    # ============ 分页 ============
    def get_total_count(self):
        """获取车辆总数 (分页组件显示)"""
        try:
            return self.find_visible(self.PAGINATION_TOTAL).text
        except:
            return None

    def goto_next_page(self):
        """下一页"""
        self.click(self.PAGE_NEXT)
        self.wait_loading_dismiss()

    def goto_prev_page(self):
        """上一页"""
        self.click(self.PAGE_PREV)
        self.wait_loading_dismiss()

    def goto_page(self, page_num):
        """跳转到指定页"""
        numbers = self.finds(self.PAGE_NUMBER)
        for num in numbers:
            if num.text == str(page_num):
                num.click()
                self.wait_loading_dismiss()
                break
