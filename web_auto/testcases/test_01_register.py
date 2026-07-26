# -*- coding: utf-8 -*-
"""
测试用例 01: 用户注册功能
对应文件: ruoyi-ui/src/views/front/register.vue
测试范围: 注册页面加载/表单验证/注册流程/重复注册
"""
import pytest
import time

from config import TEST_ACCOUNTS


class TestRegister:
    """用户注册功能测试"""

    def test_01_register_page_load(self, register_page):
        """TC-REG-001: 注册页面正常加载"""
        register_page.open_register_page()

        # 验证标题
        title = register_page.get_title_text()
        assert title == "创建账户", f"注册页标题应为'创建账户', 实际: {title}"

        # 验证品牌信息
        brand = register_page.get_brand_title()
        assert brand == "车车出", f"品牌名称应为'车车出', 实际: {brand}"

        # 验证所有输入框存在
        assert register_page.is_present(register_page.PHONE_INPUT), "手机号输入框应存在"
        assert register_page.is_present(register_page.PASSWORD_INPUT), "密码输入框应存在"
        assert register_page.is_present(register_page.CONFIRM_PASSWORD_INPUT), "确认密码输入框应存在"
        assert register_page.is_present(register_page.NICKNAME_INPUT), "昵称输入框应存在"
        assert register_page.is_present(register_page.CITY_INPUT), "城市输入框应存在"

        register_page.screenshot("register_page_loaded")

    def test_02_form_validation_empty_phone(self, register_page):
        """TC-REG-002: 手机号为空时表单验证"""
        register_page.open_register_page()
        # 不输入手机号, 直接触发验证
        register_page.input_password("123456")
        register_page.input_confirm_password("123456")
        register_page.click_register()

        # 应显示表单验证错误
        error = register_page.get_form_error(timeout=5)
        assert error is not None, "手机号为空时应显示验证错误"
        assert "手机号" in error, f"错误提示应包含'手机号', 实际: {error}"

    def test_03_form_validation_invalid_phone(self, register_page):
        """TC-REG-003: 手机号格式错误时表单验证"""
        register_page.open_register_page()
        register_page.input_phone("12345")  # 格式错误的手机号
        register_page.click_register()

        error = register_page.get_form_error(timeout=5)
        assert error is not None, "手机号格式错误时应显示验证错误"
        assert "手机号" in error, f"错误提示应包含'手机号', 实际: {error}"

    def test_04_form_validation_password_mismatch(self, register_page):
        """TC-REG-004: 两次密码不一致时验证"""
        register_page.open_register_page()
        register_page.input_phone("13800138000")
        register_page.input_password("123456")
        register_page.input_confirm_password("654321")  # 不一致
        register_page.click_register()

        # 优先检查前端表单校验, 其次检查后端消息提示
        error = register_page.get_form_error(timeout=5)
        msg = register_page.get_any_message(timeout=3)
        assert error is not None or msg is not None, "密码不一致时应显示验证错误或提示信息"

    def test_05_form_validation_short_password(self, register_page):
        """TC-REG-005: 密码长度不足时验证"""
        register_page.open_register_page()
        register_page.input_phone("13800138000")
        register_page.input_password("123")  # 少于6位
        register_page.click_register()

        # 优先检查前端表单校验, 其次检查后端消息提示
        error = register_page.get_form_error(timeout=5)
        msg = register_page.get_any_message(timeout=3)
        assert error is not None or msg is not None, "密码过短时应显示验证错误或提示信息"

    def test_06_register_success(self, register_page):
        """TC-REG-006: 正常注册流程 (随机手机号避免重复)"""
        register_page.open_register_page()
        account = register_page.register_new_user()

        # 验证注册成功提示
        msg = register_page.get_success_message(timeout=10)
        assert msg is not None, "注册成功应显示成功提示"
        assert "成功" in msg, f"成功提示应包含'成功', 实际: {msg}"

        register_page.screenshot("register_success")

    def test_07_register_duplicate_phone(self, register_page):
        """TC-REG-007: 已注册手机号重复注册"""
        register_page.open_register_page()
        # 使用已存在的真实用户手机号
        register_page.register_new_user(phone=TEST_ACCOUNTS["normal_user"]["phone"])

        # 应显示错误提示 (手机号已注册)
        msg = register_page.get_error_message(timeout=10) or register_page.get_any_message(timeout=5)
        assert msg is not None, "重复注册应显示提示信息"
        register_page.screenshot("register_duplicate")

    def test_08_go_to_login_link(self, register_page, login_page):
        """TC-REG-008: 去登录链接跳转"""
        register_page.open_register_page()
        register_page.go_to_login()

        # 验证跳转到登录页
        login_page.find_visible(login_page.TITLE_TEXT, timeout=10)
        assert "登录" in login_page.get_current_url() or "login" in login_page.get_current_url().lower()
