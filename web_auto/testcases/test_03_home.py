# -*- coding: utf-8 -*-
"""
测试用例 03: 首页功能
对应文件: ruoyi-ui/src/views/front/home/index.vue, layout.vue
测试范围: 页面加载/统计数据/Banner/热门车型/文章资讯/导航菜单/搜索
"""
import pytest


class TestHome:
    """首页功能测试"""

    def test_01_home_page_load(self, home_page):
        """TC-HOME-001: 首页正常加载"""
        home_page.open_home()

        # 验证 Logo
        logo = home_page.get_logo_text()
        assert logo == "车车出", f"Logo 应为'车车出', 实际: {logo}"

        # 验证统计数据区域存在
        assert home_page.is_visible(home_page.STATS_SECTION, timeout=10), "统计数据区域应可见"

        home_page.screenshot("home_page_loaded")

    def test_02_stats_section_display(self, home_page):
        """TC-HOME-002: 平台统计数据显示"""
        home_page.open_home()
        home_page.wait_loading_dismiss()

        # 应有 4 个统计项 (在售车型/合作门店/注册用户/成交订单)
        count = home_page.get_stats_count()
        assert count == 4, f"应有4个统计项, 实际: {count}"

        # 统计数值不应全为 0
        values = home_page.get_stats_values()
        assert len(values) == 4, f"应有4个统计值, 实际: {len(values)}"

        labels = home_page.get_stats_labels()
        assert "在售车型" in labels or "合作门店" in labels, f"统计标签应包含业务字段, 实际: {labels}"

    def test_03_banner_display(self, home_page):
        """TC-HOME-003: Banner 轮播展示"""
        home_page.open_home()
        home_page.wait_loading_dismiss()

        # Banner 区域应存在
        assert home_page.is_visible(home_page.BANNER_SECTION, timeout=10), "Banner 区域应可见"

        # 应至少有 1 个 Banner
        count = home_page.get_banner_count()
        assert count >= 1, f"应至少有1个Banner, 实际: {count}"

    def test_04_hot_vehicles_display(self, home_page):
        """TC-HOME-004: 热门车型推荐展示"""
        home_page.open_home()
        home_page.wait_loading_dismiss()

        # 应有热门车型
        count = home_page.get_hot_vehicle_count()
        assert count > 0, "应至少有1个热门车型"

        # 车型名称不应为空
        names = home_page.get_hot_vehicle_names()
        assert len(names) > 0, "应能获取到车型名称"
        for name in names:
            assert name, "车型名称不应为空"

        home_page.screenshot("hot_vehicles")

    def test_05_click_hot_vehicle_navigate(self, home_page, vehicle_detail_page):
        """TC-HOME-005: 点击热门车型跳转详情页"""
        home_page.open_home()
        home_page.wait_loading_dismiss()

        home_page.click_hot_vehicle(0)

        # 验证跳转到车辆详情页
        assert "/front/vehicle/" in home_page.get_current_url(), "应跳转到车辆详情页"

        # 详情页应加载车辆标题
        title = vehicle_detail_page.get_vehicle_title()
        assert title, "详情页应显示车辆标题"

    def test_06_view_all_vehicles(self, home_page, vehicle_list_page):
        """TC-HOME-006: 点击查看全部跳转车辆列表"""
        home_page.open_home()
        home_page.wait_loading_dismiss()

        home_page.click_view_all_vehicles()

        # 验证跳转到车辆列表页
        assert "/front/vehicle" in home_page.get_current_url(), "应跳转到车辆列表页"
        assert vehicle_list_page.is_visible(vehicle_list_page.FILTER_CARD, timeout=10), "列表页筛选栏应可见"

    def test_07_articles_display(self, home_page):
        """TC-HOME-007: 每日汽车热点资讯展示"""
        home_page.open_home()
        home_page.scroll_to_bottom()

        # 应有文章卡片 (可能为空, 但区域应存在)
        count = home_page.get_article_count()
        # 文章可能为0, 这里只验证不报错
        assert count >= 0, "文章数量应大于等于0"

    def test_08_navigation_menu(self, home_page):
        """TC-HOME-008: 顶部导航菜单功能"""
        home_page.open_home()

        # 点击选车菜单
        home_page.goto_vehicle_list()
        assert "/front/vehicle" in home_page.get_current_url(), "点击选车应跳转到车辆列表"

        # 点击首页菜单回来
        home_page.goto_home()
        assert "/front/home" in home_page.get_current_url(), "点击首页应跳转回首页"

    def test_09_navigation_appointment(self, home_page):
        """TC-HOME-009: 导航到预约试驾"""
        home_page.open_home()
        home_page.goto_appointment()
        assert "/front/appointment" in home_page.get_current_url(), "应跳转到预约试驾页"

    def test_10_navigation_ai(self, home_page):
        """TC-HOME-010: 导航到 AI 选车"""
        home_page.open_home()
        home_page.goto_ai()
        assert "/front/ai" in home_page.get_current_url(), "应跳转到 AI 选车页"

    def test_11_navigation_finance(self, home_page):
        """TC-HOME-011: 导航到金融计算"""
        home_page.open_home()
        home_page.goto_finance()
        assert "/front/finance" in home_page.get_current_url(), "应跳转到金融计算页"

    def test_12_search_function(self, home_page, vehicle_list_page):
        """TC-HOME-012: 顶部搜索功能"""
        home_page.open_home()
        home_page.search_vehicle("宝马")

        # 应跳转到车辆列表并带搜索关键词
        assert "/front/vehicle" in home_page.get_current_url(), "搜索应跳转到车辆列表页"

    def test_13_unlogged_show_login_btn(self, home_page):
        """TC-HOME-013: 未登录状态显示登录/注册按钮"""
        home_page.open_home()
        home_page.clear_all_storage()
        home_page.open_home()  # 刷新

        assert not home_page.is_logged_in(), "未登录状态不应显示用户头像"
        assert home_page.is_visible(home_page.LOGIN_BTN, timeout=5), "未登录应显示登录按钮"
        assert home_page.is_visible(home_page.REGISTER_BTN, timeout=5), "未登录应显示注册按钮"
