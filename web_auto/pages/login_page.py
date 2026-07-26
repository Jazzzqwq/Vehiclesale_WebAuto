# -*- coding: utf-8 -*-
"""
登录页面对象
对应文件: ruoyi-ui/src/views/login.vue
仅测试用户登录 (手机号 + 密码, 无需验证码)
"""
from selenium.webdriver.common.by import By
from base_page import BasePage
from config import get_url, TEST_ACCOUNTS


class LoginPage(BasePage):
    """登录页面"""

    # ============ 元素定位 (来源于 login.vue 实际结构) ============
    # 标题
    TITLE_TEXT = (By.CSS_SELECTOR, ".title")
    SUBTITLE_TEXT = (By.CSS_SELECTOR, ".subtitle")

    # 输入框 (通过 placeholder 定位, login.vue 行 60/72)
    USERNAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='手机号']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[placeholder='密码']")

    # 记住密码 / 忘记密码
    REMEMBER_CHECKBOX = (By.CSS_SELECTOR, ".el-checkbox")
    FORGOT_LINK = (By.CSS_SELECTOR, ".forgot-password")

    # 登录按钮 (login.vue 行 102-112, 文本"登 录")
    LOGIN_BTN = (By.XPATH, "//button[contains(@class,'login-btn')]")

    # 注册链接
    REGISTER_LINK = (By.XPATH, "//a[contains(@class,'link-type') and contains(.,'立即注册')]")

    # ============ 页面操作 ============
    def open_login_page(self):
        """打开登录页"""
        self.open(get_url("login"))
        self.find_visible(self.TITLE_TEXT, timeout=15)
        return self

    def get_title_text(self):
        """获取标题文本"""
        return self.find_visible(self.TITLE_TEXT).text

    def input_username(self, username):
        """输入手机号"""
        self.input_text(self.USERNAME_INPUT, username)

    def input_password(self, password):
        """输入密码"""
        self.input_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        """点击登录按钮"""
        self.click(self.LOGIN_BTN)
        self.wait_loading_dismiss(timeout=10)

    def go_to_register(self):
        """点击立即注册"""
        self.click(self.REGISTER_LINK)

    # ============ 业务流程 ============
    def login_as_user(self, phone=None, password=None):
        """
        用户登录流程 (手机号 + 密码, 无需验证码)
        默认使用配置中的正常用户账号
        """
        account = TEST_ACCOUNTS["normal_user"]
        phone = phone or account["phone"]
        password = password or account["password"]

        self.input_username(phone)
        self.input_password(password)
        self.click_login()
        return self
