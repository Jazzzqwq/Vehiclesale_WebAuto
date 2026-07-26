# -*- coding: utf-8 -*-
"""
注册页面对象
对应文件: ruoyi-ui/src/views/front/register.vue
字段: phone / password / confirmPassword / nickname / gender / city
"""
import time
import random
from selenium.webdriver.common.by import By
from base_page import BasePage
from config import get_url, TEST_ACCOUNTS


class RegisterPage(BasePage):
    """注册页面"""

    # ============ 元素定位 (来源于 register.vue 实际结构) ============
    # 标题
    CARD_TITLE = (By.CSS_SELECTOR, ".title")
    CARD_SUBTITLE = (By.CSS_SELECTOR, ".subtitle")

    # 品牌信息
    BRAND_TITLE = (By.CSS_SELECTOR, ".brand-title")
    BRAND_SLOGAN = (By.CSS_SELECTOR, ".brand-slogan")

    # 输入框 (register.vue 行 42-75, 通过 placeholder 定位)
    PHONE_INPUT = (By.CSS_SELECTOR, "input[placeholder='请输入手机号']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[placeholder='请输入密码']")
    CONFIRM_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[placeholder='请再次输入密码']")
    NICKNAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='请输入昵称']")
    CITY_INPUT = (By.CSS_SELECTOR, "input[placeholder='请输入所在城市']")

    # 性别单选 (register.vue 行 63-69)
    GENDER_MALE = (By.XPATH, "//label[contains(@class,'el-radio')]//span[contains(.,'男')]")
    GENDER_FEMALE = (By.XPATH, "//label[contains(@class,'el-radio')]//span[contains(.,'女')]")

    # 注册按钮 (register.vue 行 77, 文本"注 册")
    REGISTER_BTN = (By.CSS_SELECTOR, ".register-btn")

    # 去登录链接
    LOGIN_LINK = (By.CSS_SELECTOR, ".link-type")

    # ============ 页面操作 ============
    def open_register_page(self):
        """打开注册页"""
        self.open(get_url("register"))
        self.find_visible(self.CARD_TITLE, timeout=15)
        return self

    def get_title_text(self):
        """获取标题文本"""
        return self.find_visible(self.CARD_TITLE).text

    def get_brand_title(self):
        """获取品牌标题"""
        return self.find_visible(self.BRAND_TITLE).text

    def input_phone(self, phone):
        """输入手机号"""
        self.input_text(self.PHONE_INPUT, phone)

    def input_password(self, password):
        """输入密码"""
        self.input_text(self.PASSWORD_INPUT, password)

    def input_confirm_password(self, password):
        """输入确认密码"""
        self.input_text(self.CONFIRM_PASSWORD_INPUT, password)

    def input_nickname(self, nickname):
        """输入昵称"""
        self.input_text(self.NICKNAME_INPUT, nickname)

    def input_city(self, city):
        """输入城市"""
        self.input_text(self.CITY_INPUT, city)

    def select_gender(self, gender="male"):
        """选择性别: male/female"""
        if gender == "female":
            self.click(self.GENDER_FEMALE)
        else:
            self.click(self.GENDER_MALE)

    def click_register(self):
        """点击注册按钮"""
        self.click(self.REGISTER_BTN)
        self.wait_loading_dismiss(timeout=10)

    def go_to_login(self):
        """点击去登录"""
        self.click(self.LOGIN_LINK)

    # ============ 业务流程 ============
    def generate_random_phone(self):
        """生成随机手机号 (避免重复注册)"""
        template = TEST_ACCOUNTS["register_template"]
        prefix = template["phone_prefix"]
        suffix = "".join([str(random.randint(0, 9)) for _ in range(8)])
        return prefix + suffix

    def fill_register_form(self, phone=None, password=None, nickname=None, city=None, gender="male"):
        """
        填写完整注册表单
        不传值时使用配置模板生成
        """
        template = TEST_ACCOUNTS["register_template"]
        phone = phone or self.generate_random_phone()
        password = password or template["password"]
        nickname = nickname or template["nickname"]
        city = city or template["city"]

        self.input_phone(phone)
        self.input_password(password)
        self.input_confirm_password(password)
        self.input_nickname(nickname)
        self.select_gender(gender)
        self.input_city(city)
        return {"phone": phone, "password": password, "nickname": nickname, "city": city}

    def submit_register(self):
        """提交注册"""
        self.click_register()
        self.wait_loading_dismiss()
        return self

    def register_new_user(self, **kwargs):
        """
        完整注册流程: 填表 + 提交
        返回注册的账号信息
        """
        account = self.fill_register_form(**kwargs)
        self.submit_register()
        return account
