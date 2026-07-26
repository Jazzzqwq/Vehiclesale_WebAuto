# -*- coding: utf-8 -*-
"""
测试用例 06: 订单流程
对应文件: ruoyi-ui/src/views/front/order/confirm.vue
测试范围: 订单确认页加载/选配/门店/意向金/价格计算/提交订单
前置条件: 需要登录 (使用 logged_in_home fixture)
"""
import pytest


class TestOrderFlow:
    """订单流程测试 (需登录)"""

    def test_01_order_confirm_page_load(self, logged_in_home, order_confirm_page):
        """TC-ORDER-001: 订单确认页正常加载 (已登录)"""
        order_confirm_page.open_order_confirm(1)

        # 验证车型信息存在
        name = order_confirm_page.get_vehicle_name()
        assert name, "车型名称不应为空"

        price_text = order_confirm_page.get_vehicle_price_text()
        assert price_text, "车型价格不应为空"
        assert "万" in price_text, f"价格应包含'万', 实际: {price_text}"

        order_confirm_page.screenshot("order_confirm_loaded")

    def test_02_color_selection(self, logged_in_home, order_confirm_page):
        """TC-ORDER-002: 颜色选择功能"""
        order_confirm_page.open_order_confirm(1)

        color_count = order_confirm_page.get_color_count()
        if color_count > 0:
            # 默认应选中第一个颜色
            selected = order_confirm_page.get_selected_color()
            assert selected, "应默认选中第一个颜色"

            # 切换到第二个颜色
            if color_count > 1:
                order_confirm_page.select_color(1)
                selected2 = order_confirm_page.get_selected_color()
                assert selected2, "切换后应显示已选颜色"

        order_confirm_page.screenshot("color_selection")

    def test_03_package_selection(self, logged_in_home, order_confirm_page):
        """TC-ORDER-003: 选装包选择功能"""
        order_confirm_page.open_order_confirm(1)

        package_count = order_confirm_page.get_package_count()
        if package_count > 0:
            # 初始应无选装包选中
            initial_selected = order_confirm_page.get_selected_package_count()
            assert initial_selected == 0, "初始应无选装包选中"

            # 选择第一个选装包
            order_confirm_page.toggle_package(0)
            selected_count = order_confirm_page.get_selected_package_count()
            assert selected_count == 1, f"选择1个后应有1个选中, 实际: {selected_count}"

            # 再次点击取消
            order_confirm_page.toggle_package(0)
            selected_count2 = order_confirm_page.get_selected_package_count()
            assert selected_count2 == 0, "取消后应无选中"

    def test_04_store_selection(self, logged_in_home, order_confirm_page):
        """TC-ORDER-004: 交付门店选择"""
        order_confirm_page.open_order_confirm(1)

        # 选择第一个门店
        order_confirm_page.select_store()

        assert order_confirm_page.is_store_selected(), "选择后应显示已选门店"

        order_confirm_page.screenshot("store_selected")

    def test_05_deposit_selection(self, logged_in_home, order_confirm_page):
        """TC-ORDER-005: 意向金比例选择"""
        order_confirm_page.open_order_confirm(1)

        # 应有默认意向金
        default_deposit = order_confirm_page.get_deposit_amount()
        assert default_deposit, "应有默认意向金金额"

        # 切换意向金比例
        order_confirm_page.select_deposit("3%")
        deposit_3 = order_confirm_page.get_deposit_amount()
        assert deposit_3, "切换后应显示意向金金额"

        order_confirm_page.select_deposit("10%")
        deposit_10 = order_confirm_page.get_deposit_amount()
        assert deposit_10, "切换后应显示意向金金额"

        # 10% 应大于 3%
        # (此处只验证金额存在, 具体数值比较需解析)
        order_confirm_page.screenshot("deposit_selection")

    def test_06_price_calculation(self, logged_in_home, order_confirm_page):
        """TC-ORDER-006: 价格明细计算"""
        order_confirm_page.open_order_confirm(1)

        # 订单总额应存在
        total = order_confirm_page.get_total_amount()
        assert total, "订单总额应存在"
        assert "¥" in total, f"总额应包含'¥', 实际: {total}"

        # 底部意向金应存在
        bar_amount = order_confirm_page.get_bar_amount()
        assert bar_amount, "底部意向金金额应存在"
        assert "¥" in bar_amount, f"意向金应包含'¥', 实际: {bar_amount}"

        # 选择选装包后总额应变化
        package_count = order_confirm_page.get_package_count()
        if package_count > 0:
            total_before = order_confirm_page.get_total_amount()
            order_confirm_page.toggle_package(0)
            total_after = order_confirm_page.get_total_amount()
            # 选装包有价格, 总额应增加
            assert total_before != total_after, "选择选装包后总额应变化"

    def test_07_submit_without_store(self, logged_in_home, order_confirm_page):
        """TC-ORDER-007: 未选择门店提交订单"""
        order_confirm_page.open_order_confirm(1)

        # 不选门店直接提交
        order_confirm_page.submit_order()

        # 应提示选择门店
        msg = order_confirm_page.get_warning_message(timeout=5) or order_confirm_page.get_any_message(timeout=3)
        assert msg is not None, "未选门店提交应提示"
        assert "门店" in msg, f"应提示选择门店, 实际: {msg}"

    def test_08_complete_order_flow(self, logged_in_home, order_confirm_page):
        """TC-ORDER-008: 完整下单流程"""
        order_confirm_page.open_order_confirm(1)

        # 完整下单: 默认颜色 + 第一个门店 + 5%意向金
        order_confirm_page.place_order(deposit_label="5%")

        # 验证下单结果
        # 成功: 跳转到支付页 或 显示成功提示
        current_url = order_confirm_page.get_current_url()
        success_msg = order_confirm_page.get_success_message(timeout=10)

        assert "/front/order/pay/" in current_url or success_msg, \
            "下单成功应跳转支付页或显示成功提示"

        order_confirm_page.screenshot("order_submitted")

    def test_09_order_with_package(self, logged_in_home, order_confirm_page):
        """TC-ORDER-009: 带选装包下单"""
        order_confirm_page.open_order_confirm(1)

        package_count = order_confirm_page.get_package_count()
        if package_count > 0:
            order_confirm_page.place_order(deposit_label="5%", package_indexes=[0])

            current_url = order_confirm_page.get_current_url()
            success_msg = order_confirm_page.get_success_message(timeout=10)
            assert "/front/order/pay/" in current_url or success_msg, "带选装包下单应成功"

    def test_10_unlogged_access_redirect(self, driver, login_page, order_confirm_page):
        """TC-ORDER-010: 未登录访问订单确认页"""
        order_confirm_page.open_order_confirm(1)
        order_confirm_page.clear_all_storage()
        order_confirm_page.open_order_confirm(1)

        # 页面应能加载, 但点击购买/提交时应提示登录
        # 或直接跳转登录页
        current_url = order_confirm_page.get_current_url()
        # 可能停在订单页, 也可能跳转登录
        assert "/front/order/confirm" in current_url or "login" in current_url.lower(), \
            "未登录访问应停留在订单页或跳转登录"
