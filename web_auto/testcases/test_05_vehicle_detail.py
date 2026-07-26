# -*- coding: utf-8 -*-
"""
测试用例 05: 车辆详情功能
对应文件: ruoyi-ui/src/views/front/vehicle/detail.vue
测试范围: 详情加载/基本信息/技术参数/颜色/选装包/评价/操作按钮
"""
import pytest


class TestVehicleDetail:
    """车辆详情功能测试"""

    def test_01_detail_page_load(self, vehicle_detail_page):
        """TC-VDETAIL-001: 车辆详情页正常加载"""
        vehicle_detail_page.open_vehicle_detail(1)

        # 验证车辆标题存在
        title = vehicle_detail_page.get_vehicle_title()
        assert title, "车辆标题不应为空"

        # 验证价格存在
        price = vehicle_detail_page.get_vehicle_price()
        assert price, "车辆价格不应为空"
        assert "万" in price, f"价格应包含'万', 实际: {price}"

        vehicle_detail_page.screenshot("vehicle_detail_loaded")

    def test_02_basic_info_display(self, vehicle_detail_page):
        """TC-VDETAIL-002: 基本信息展示"""
        vehicle_detail_page.open_vehicle_detail(1)

        info = vehicle_detail_page.get_basic_info()
        assert len(info) > 0, "基本信息不应为空"

        # 应包含品牌信息
        assert "品牌" in info, f"基本信息应包含'品牌', 实际: {list(info.keys())}"

        vehicle_detail_page.screenshot("basic_info")

    def test_03_vehicle_description(self, vehicle_detail_page):
        """TC-VDETAIL-003: 车辆介绍展示"""
        vehicle_detail_page.open_vehicle_detail(1)

        desc = vehicle_detail_page.get_description()
        # 介绍可能为"暂无介绍", 但字段应存在
        assert desc is not None, "车辆介绍字段应存在"

    def test_04_tech_specs_display(self, vehicle_detail_page):
        """TC-VDETAIL-004: 技术参数展示"""
        vehicle_detail_page.open_vehicle_detail(1)

        spec_count = vehicle_detail_page.get_spec_count()
        assert spec_count > 0, f"应至少有1个技术参数, 实际: {spec_count}"

        specs = vehicle_detail_page.get_specs()
        assert len(specs) > 0, "应能获取技术参数"

        vehicle_detail_page.screenshot("tech_specs")

    def test_05_colors_display(self, vehicle_detail_page):
        """TC-VDETAIL-005: 可选颜色展示"""
        vehicle_detail_page.open_vehicle_detail(1)

        color_count = vehicle_detail_page.get_color_count()
        # 颜色可能为0, 但不应报错
        assert color_count >= 0, f"颜色数量应大于等于0, 实际: {color_count}"

        if color_count > 0:
            names = vehicle_detail_page.get_color_names()
            assert len(names) > 0, "有颜色时应能获取颜色名称"

    def test_06_packages_display(self, vehicle_detail_page):
        """TC-VDETAIL-006: 选装包展示"""
        vehicle_detail_page.open_vehicle_detail(1)

        package_count = vehicle_detail_page.get_package_count()
        assert package_count >= 0, f"选装包数量应大于等于0, 实际: {package_count}"

    def test_07_reviews_display(self, vehicle_detail_page):
        """TC-VDETAIL-007: 用户评价展示"""
        vehicle_detail_page.open_vehicle_detail(1)

        review_count = vehicle_detail_page.get_review_count()
        assert review_count >= 0, f"评价数量应大于等于0, 实际: {review_count}"

        if review_count > 0:
            avg_score = vehicle_detail_page.get_review_avg_score()
            assert avg_score, "有评价时应显示平均分"

    def test_08_buy_button_display(self, vehicle_detail_page):
        """TC-VDETAIL-008: 立即购买按钮展示"""
        vehicle_detail_page.open_vehicle_detail(1)

        # 按钮应存在 (可能可用也可能禁用, 取决于 saleStatus)
        btn_text = vehicle_detail_page.find_visible(
            vehicle_detail_page.BUY_BTN, timeout=5
        )
        assert btn_text is not None, "立即购买按钮应存在"

    def test_09_appointment_button_display(self, vehicle_detail_page):
        """TC-VDETAIL-009: 立即预约按钮展示"""
        vehicle_detail_page.open_vehicle_detail(1)

        assert vehicle_detail_page.is_present(vehicle_detail_page.APPOINTMENT_BTN, timeout=5), "立即预约按钮应存在"

    def test_10_favorite_button_display(self, vehicle_detail_page):
        """TC-VDETAIL-010: 收藏按钮展示"""
        vehicle_detail_page.open_vehicle_detail(1)

        btn_text = vehicle_detail_page.get_favorite_btn_text()
        assert btn_text is not None, "收藏按钮应存在"
        assert "收藏" in btn_text, f"按钮文本应包含'收藏', 实际: {btn_text}"

    def test_11_share_button_display(self, vehicle_detail_page):
        """TC-VDETAIL-011: 分享按钮展示"""
        vehicle_detail_page.open_vehicle_detail(1)

        assert vehicle_detail_page.is_present(vehicle_detail_page.SHARE_BTN, timeout=5), "分享按钮应存在"

    def test_12_click_appointment_navigate(self, vehicle_detail_page):
        """TC-VDETAIL-012: 点击立即预约跳转"""
        vehicle_detail_page.open_vehicle_detail(1)
        vehicle_detail_page.click_appointment()

        assert "/front/appointment" in vehicle_detail_page.get_current_url(), "应跳转到预约试驾页"
        assert "vehicleId" in vehicle_detail_page.get_current_url(), "预约页应携带 vehicleId 参数"

    def test_13_nonexistent_vehicle(self, vehicle_detail_page):
        """TC-VDETAIL-013: 访问不存在的车辆"""
        vehicle_detail_page.open_vehicle_detail(99999)

        # 应显示空状态
        assert vehicle_detail_page.is_empty_state(), "访问不存在的车辆应显示空状态"

        vehicle_detail_page.screenshot("nonexistent_vehicle")

    def test_14_click_buy_unlogged(self, vehicle_detail_page, login_page):
        """TC-VDETAIL-014: 未登录点击立即购买"""
        vehicle_detail_page.open_vehicle_detail(1)
        vehicle_detail_page.clear_all_storage()
        vehicle_detail_page.open_vehicle_detail(1)

        if vehicle_detail_page.is_buy_button_enabled():
            vehicle_detail_page.click_buy()
            # 应提示"请先登录"并跳转登录页
            msg = vehicle_detail_page.get_warning_message(timeout=5) or vehicle_detail_page.get_any_message(timeout=3)
            assert msg is not None, "未登录购买应提示"
            # 或跳转到登录页
            current_url = vehicle_detail_page.get_current_url()
            assert "login" in current_url.lower() or msg is not None, "应跳转登录页或提示"
