# -*- coding: utf-8 -*-
"""
测试用例 02: 用户登录功能
对应文件: ruoyi-ui/src/views/login.vue
测试范围: 登录页加载/用户登录/异常登录/登录态保持/退出登录
"""
import pytest

from config import TEST_ACCOUNTS


class TestLogin:
    """用户登录功能测试"""

    def test_01_login_page_load(self, login_page):
        """TC-LOGIN-001: 登录页面正常加载"""
        login_page.open_login_page()

        title = login_page.get_title_text()
        assert title == "欢迎回来", f"登录页标题应为'欢迎回来', 实际: {title}"

        # 验证输入框存在
        assert login_page.is_present(login_page.USERNAME_INPUT), "用户名输入框应存在"
        assert login_page.is_present(login_page.PASSWORD_INPUT), "密码输入框应存在"

        # 验证登录按钮存在
        assert login_page.is_present(login_page.LOGIN_BTN), "登录按钮应存在"

        login_page.screenshot("login_page_loaded")

    def test_02_user_login_success(self, login_page, home_page):
        """TC-LOGIN-002: 用户正常登录 (真实账号)"""
        login_page.open_login_page()
        login_page.login_as_user()

        # 验证登录成功 (跳转到首页, 显示用户头像)
        home_page.open_home()
        assert home_page.is_logged_in(), "登录成功后首页应显示用户头像"

        nickname = home_page.get_user_nickname()
        assert nickname is not None, "登录后应显示用户昵称"
        login_page.screenshot("user_login_success")

    def test_03_user_login_wrong_password(self, login_page):
        """TC-LOGIN-003: 密码错误登录失败"""
        login_page.open_login_page()
        login_page.input_username(TEST_ACCOUNTS["normal_user"]["phone"])
        login_page.input_password("wrong_password_123")
        login_page.click_login()

        # 应显示错误提示
        msg = login_page.get_error_message(timeout=10) or login_page.get_any_message(timeout=5)
        assert msg is not None, "密码错误应显示提示信息"
        assert "错误" in msg or "失败" in msg, f"应提示密码错误, 实际: {msg}"

        login_page.screenshot("login_wrong_password")

    def test_04_user_login_empty_fields(self, login_page):
        """TC-LOGIN-004: 空字段登录"""
        login_page.open_login_page()
        # 不输入任何内容直接登录
        login_page.click_login()

        # 应显示表单验证错误
        error = login_page.get_form_error(timeout=5)
        assert error is not None, "空字段登录应显示验证错误"

    def test_05_user_login_invalid_phone(self, login_page):
        """TC-LOGIN-005: 手机号格式错误登录"""
        login_page.open_login_page()
        login_page.input_username("12345")  # 格式错误
        login_page.input_password("123456")
        login_page.click_login()

        # 应有提示 (验证错误或登录失败)
        error = login_page.get_form_error(timeout=5)
        msg = login_page.get_any_message(timeout=3)
        assert error is not None or msg is not None, "手机号格式错误应有提示"

    def test_06_login_state_persistence(self, login_page, home_page):
        """TC-LOGIN-006: 登录态在页面跳转后保持"""
        login_page.open_login_page()
        login_page.login_as_user()

        home_page.open_home()
        assert home_page.is_logged_in(), "登录后首页应显示登录态"

        # 跳转到车辆列表再回来, 登录态应保持
        home_page.goto_vehicle_list()
        home_page.open_home()
        assert home_page.is_logged_in(), "页面跳转后登录态应保持"

    def test_07_logout(self, login_page, home_page):
        """TC-LOGIN-007: 退出登录"""
        login_page.open_login_page()
        login_page.login_as_user()
        home_page.open_home()
        assert home_page.is_logged_in(), "登录后应显示登录态"

        home_page.logout()
        # 退出后应显示登录/注册按钮
        assert not home_page.is_logged_in(), "退出后不应显示用户头像"
        assert home_page.is_visible(home_page.LOGIN_BTN, timeout=5), "退出后应显示登录按钮"
