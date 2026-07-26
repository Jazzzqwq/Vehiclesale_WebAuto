# -*- coding: utf-8 -*-
"""
Page Object 基类
封装 Selenium WebDriver 通用操作, 所有页面对象继承此类
"""
import os
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import (
    TimeoutException, NoSuchElementException, ElementClickInterceptedException
)
from config import REPORT_CONFIG


class BasePage:
    """所有页面对象的基类"""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.short_wait = WebDriverWait(driver, 5)

    # ============ 导航 ============
    def open(self, url):
        """打开指定 URL"""
        self.driver.get(url)
        self.wait_page_ready()

    def get_current_url(self):
        """获取当前页面 URL"""
        return self.driver.current_url

    def get_title(self):
        """获取页面标题"""
        return self.driver.title

    def wait_page_ready(self, timeout=15):
        """等待页面就绪 (document.readyState === 'complete')"""
        end_time = time.time() + timeout
        while time.time() < end_time:
            state = self.driver.execute_script("return document.readyState")
            if state == "complete":
                return True
            time.sleep(0.05)
        return False

    # ============ 元素定位 ============
    def find(self, locator, timeout=15):
        """查找单个元素 (显式等待)"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.presence_of_element_located(locator))

    def find_visible(self, locator, timeout=15):
        """查找可见元素"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))

    def find_clickable(self, locator, timeout=15):
        """查找可点击元素"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.element_to_be_clickable(locator))

    def finds(self, locator, timeout=10):
        """查找多个元素"""
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def is_present(self, locator, timeout=5):
        """元素是否存在 (不抛异常)"""
        try:
            self.short_wait.until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def is_visible(self, locator, timeout=5):
        """元素是否可见"""
        try:
            self.short_wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    # ============ 输入操作 ============
    def input_text(self, locator, text, clear=True):
        """在输入框输入文本 (可靠清空, 防止浏览器自动填充残留)"""
        el = self.find_visible(locator)
        el.click()  # 聚焦输入框
        if clear:
            self._clear_input_reliable(el)
        el.send_keys(text)

    def clear_input(self, locator):
        """清空输入框 (可靠清空)"""
        el = self.find_visible(locator)
        el.click()
        self._clear_input_reliable(el)

    def _clear_input_reliable(self, el):
        """
        可靠清空输入框:
        1. 先 clear() 清空常规内容
        2. 再 Ctrl+A 全选 + Delete 删除, 清除浏览器自动填充/记住密码残留
        3. 校验是否已清空, 未清空则重试
        """
        for _ in range(3):
            try:
                el.clear()
            except Exception:
                pass
            # Ctrl+A 全选 + Delete 删除 (兼容浏览器自动填充/前端预填)
            ActionChains(self.driver).key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
            el.send_keys(Keys.DELETE)
            # 校验是否已清空
            if not (el.get_attribute("value") or ""):
                break

    # ============ 点击操作 ============
    def click(self, locator, timeout=15):
        """点击元素 (带重试)"""
        el = self.find_clickable(locator, timeout)
        try:
            el.click()
        except ElementClickInterceptedException:
            # 被遮挡时使用 JS 点击
            self.driver.execute_script("arguments[0].click();", el)

    def click_by_js(self, locator):
        """使用 JavaScript 点击"""
        el = self.find(locator)
        self.driver.execute_script("arguments[0].click();", el)

    def click_text(self, text, tag="button"):
        """通过文本点击按钮 (Element Plus 按钮通用)"""
        locator = (By.XPATH, f"//{tag}[contains(.,'{text}')]")
        self.click(locator)

    # ============ Element Plus 组件操作 ============
    def el_select_option(self, select_locator, option_text):
        """Element Plus el-select 选择选项"""
        self.click(select_locator)
        # 等待下拉选项出现 (替代固定 sleep)
        option_locator = (By.XPATH, f"//li[contains(@class,'el-select-dropdown__item') and contains(.,'{option_text}')]")
        self.find_clickable(option_locator, timeout=5)
        self.click(option_locator)

    def el_radio_select(self, label_text):
        """Element Plus el-radio 选择 (通过 label 文本)"""
        locator = (By.XPATH, f"//label[contains(@class,'el-radio')]//span[contains(.,'{label_text}')]")
        self.click(locator)

    def el_menu_item(self, text):
        """点击顶部 el-menu 菜单项"""
        locator = (By.XPATH, f"//li[contains(@class,'el-menu-item')]//span[contains(.,'{text}')]|//li[contains(@class,'el-menu-item') and contains(.,'{text}')]")
        self.click(locator)

    # ============ 等待 ============
    def sleep(self, seconds):
        """强制等待"""
        time.sleep(seconds)

    def wait_for_url_contains(self, substring, timeout=15):
        """等待 URL 包含指定字符串"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.url_contains(substring))

    def wait_for_text(self, locator, text, timeout=15):
        """等待元素包含指定文本"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.text_to_be_present_in_element(locator, text))

    def wait_element_disappear(self, locator, timeout=15):
        """等待元素消失"""
        wait = WebDriverWait(self.driver, timeout)
        return wait.until(EC.invisibility_of_element_located(locator))

    def wait_loading_dismiss(self, timeout=20):
        """等待 Element Plus v-loading 遮罩消失"""
        loading_locator = (By.CSS_SELECTOR, ".el-loading-mask")
        try:
            self.wait_element_disappear(loading_locator, timeout)
        except TimeoutException:
            pass  # 可能没有 loading

    # ============ 消息提示 ============
    def get_success_message(self, timeout=8):
        """获取 Element Plus 成功消息 (el-message--success)"""
        locator = (By.CSS_SELECTOR, ".el-message--success .el-message__content")
        try:
            return self.find_visible(locator, timeout).text
        except TimeoutException:
            return None

    def get_error_message(self, timeout=8):
        """获取 Element Plus 错误消息"""
        locator = (By.CSS_SELECTOR, ".el-message--error .el-message__content")
        try:
            return self.find_visible(locator, timeout).text
        except TimeoutException:
            return None

    def get_warning_message(self, timeout=8):
        """获取 Element Plus 警告消息"""
        locator = (By.CSS_SELECTOR, ".el-message--warning .el-message__content")
        try:
            return self.find_visible(locator, timeout).text
        except TimeoutException:
            return None

    def get_any_message(self, timeout=8):
        """获取任意类型的 Element Plus 消息"""
        locator = (By.CSS_SELECTOR, ".el-message .el-message__content")
        try:
            return self.find_visible(locator, timeout).text
        except TimeoutException:
            return None

    def wait_message_dismiss(self, timeout=10):
        """等待消息提示消失"""
        locator = (By.CSS_SELECTOR, ".el-message")
        try:
            self.wait_element_disappear(locator, timeout)
        except TimeoutException:
            pass

    # ============ 表单验证错误 ============
    def get_form_error(self, timeout=5):
        """获取 Element Plus 表单验证错误提示"""
        locator = (By.CSS_SELECTOR, ".el-form-item__error")
        try:
            return self.find_visible(locator, timeout).text
        except TimeoutException:
            return None

    # ============ 截图 ============
    def screenshot(self, name="screenshot"):
        """截图保存"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        filepath = os.path.join(REPORT_CONFIG["screenshot_dir"], filename)
        self.driver.save_screenshot(filepath)
        return filepath

    # ============ 滚动 ============
    def scroll_to_bottom(self):
        """滚动到页面底部"""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_to_top(self):
        """滚动到页面顶部"""
        self.driver.execute_script("window.scrollTo(0, 0);")

    def scroll_into_view(self, locator):
        """滚动元素到可见区域"""
        el = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)

    # ============ Cookie / Storage (登录态) ============
    def set_local_storage(self, key, value):
        """设置 localStorage (前端用户登录态存储)"""
        self.driver.execute_script(f"window.localStorage.setItem('{key}', '{value}');")

    def get_local_storage(self, key):
        """获取 localStorage"""
        return self.driver.execute_script(f"return window.localStorage.getItem('{key}');")

    def clear_all_storage(self):
        """清除所有 localStorage 和 sessionStorage"""
        self.driver.execute_script("window.localStorage.clear();")
        self.driver.execute_script("window.sessionStorage.clear();")
