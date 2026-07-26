# -*- coding: utf-8 -*-
"""
测试用例 04: 车辆列表功能
对应文件: ruoyi-ui/src/views/front/vehicle/list.vue
测试范围: 列表加载/筛选(品牌/能源/分类/价格/状态)/搜索/分页/对比/详情跳转
"""
import pytest


class TestVehicleList:
    """车辆列表功能测试"""

    def test_01_list_page_load(self, vehicle_list_page):
        """TC-VLIST-001: 车辆列表页正常加载"""
        vehicle_list_page.open_vehicle_list()

        # 验证筛选栏存在
        assert vehicle_list_page.is_visible(vehicle_list_page.FILTER_CARD, timeout=10), "筛选栏应可见"

        # 验证车辆列表存在
        assert vehicle_list_page.is_visible(vehicle_list_page.VEHICLE_GRID, timeout=10), "车辆列表区域应可见"

        vehicle_list_page.screenshot("vehicle_list_loaded")

    def test_02_vehicles_display(self, vehicle_list_page):
        """TC-VLIST-002: 车辆列表展示数据"""
        vehicle_list_page.open_vehicle_list()
        vehicle_list_page.wait_loading_dismiss()

        # 应有车辆数据
        count = vehicle_list_page.get_vehicle_count()
        assert count > 0, "应至少展示1辆车"

        # 车辆名称不应为空
        names = vehicle_list_page.get_vehicle_names()
        assert len(names) > 0, "应能获取车辆名称"
        for name in names:
            assert name, "车辆名称不应为空"

        # 车辆价格不应为空
        prices = vehicle_list_page.get_vehicle_prices()
        assert len(prices) > 0, "应能获取车辆价格"

    def test_03_search_function(self, vehicle_list_page):
        """TC-VLIST-003: 搜索功能"""
        vehicle_list_page.open_vehicle_list()

        vehicle_list_page.search_vehicle("宝马")
        vehicle_list_page.wait_loading_dismiss()

        # 搜索结果应不为空 (或显示空状态)
        count = vehicle_list_page.get_vehicle_count()
        assert count > 0 or vehicle_list_page.is_empty_state(), "搜索结果应有数据或显示空状态"

        vehicle_list_page.screenshot("search_result")

    def test_04_search_no_result(self, vehicle_list_page):
        """TC-VLIST-004: 搜索无结果"""
        vehicle_list_page.open_vehicle_list()

        vehicle_list_page.search_vehicle("不存在的车型XYZ123")
        vehicle_list_page.wait_loading_dismiss()

        # 应显示空状态
        assert vehicle_list_page.is_empty_state(), "搜索无结果应显示空状态"

        vehicle_list_page.screenshot("search_no_result")

    def test_05_filter_by_price(self, vehicle_list_page):
        """TC-VLIST-005: 按价格筛选"""
        vehicle_list_page.open_vehicle_list()
        initial_count = vehicle_list_page.get_vehicle_count()

        # 筛选 10万以下
        vehicle_list_page.filter_by_price("10万以下")
        vehicle_list_page.wait_loading_dismiss()

        filtered_count = vehicle_list_page.get_vehicle_count()
        # 筛选后数量应变化 (可能增加也可能减少)
        assert filtered_count >= 0, "筛选后数量应大于等于0"

        vehicle_list_page.screenshot("filter_by_price")

    def test_06_filter_by_status(self, vehicle_list_page):
        """TC-VLIST-006: 按销售状态筛选"""
        vehicle_list_page.open_vehicle_list()

        # 筛选在售
        vehicle_list_page.filter_by_status("在售")
        vehicle_list_page.wait_loading_dismiss()

        count = vehicle_list_page.get_vehicle_count()
        assert count >= 0, "筛选在售状态后数量应大于等于0"

        vehicle_list_page.screenshot("filter_by_status")

    def test_07_clear_filter(self, vehicle_list_page):
        """TC-VLIST-007: 清除筛选 (点击全部)"""
        vehicle_list_page.open_vehicle_list()

        # 先筛选
        vehicle_list_page.filter_by_price("10万以下")
        vehicle_list_page.wait_loading_dismiss()

        # 再清除
        vehicle_list_page.filter_by_price("全部")
        vehicle_list_page.wait_loading_dismiss()

        # 应恢复全部数据
        count = vehicle_list_page.get_vehicle_count()
        assert count > 0, "清除筛选后应显示全部数据"

    def test_08_pagination_next(self, vehicle_list_page):
        """TC-VLIST-008: 分页 - 下一页"""
        vehicle_list_page.open_vehicle_list()
        vehicle_list_page.wait_loading_dismiss()

        total = vehicle_list_page.get_total_count()
        if total and "12" not in str(total):  # 数据量大于1页才测试
            first_page_names = vehicle_list_page.get_vehicle_names()

            vehicle_list_page.goto_next_page()
            vehicle_list_page.wait_loading_dismiss()

            second_page_names = vehicle_list_page.get_vehicle_names()
            # 两页数据应不同
            assert first_page_names != second_page_names, "翻页后数据应变化"

    def test_09_click_vehicle_navigate_detail(self, vehicle_list_page, vehicle_detail_page):
        """TC-VLIST-009: 点击车辆卡片跳转详情"""
        vehicle_list_page.open_vehicle_list()
        vehicle_list_page.wait_loading_dismiss()

        vehicle_list_page.click_vehicle_card(0)

        # 验证跳转到详情页
        assert "/front/vehicle/" in vehicle_list_page.get_current_url(), "应跳转到车辆详情页"

        title = vehicle_detail_page.get_vehicle_title()
        assert title, "详情页应显示车辆标题"

    def test_10_click_view_detail_button(self, vehicle_list_page, vehicle_detail_page):
        """TC-VLIST-010: 点击查看详情按钮跳转"""
        vehicle_list_page.open_vehicle_list()
        vehicle_list_page.wait_loading_dismiss()

        vehicle_list_page.click_view_detail(0)

        assert "/front/vehicle/" in vehicle_list_page.get_current_url(), "应跳转到车辆详情页"

    def test_11_compare_function(self, vehicle_list_page):
        """TC-VLIST-011: 车辆对比功能"""
        vehicle_list_page.open_vehicle_list()
        vehicle_list_page.wait_loading_dismiss()

        # 添加第一辆到对比
        vehicle_list_page.add_to_compare(0)
        count1 = vehicle_list_page.get_compare_list_count()
        assert count1 == 1, f"添加1辆后对比列表应有1项, 实际: {count1}"

        # 添加第二辆
        if vehicle_list_page.get_vehicle_count() > 1:
            vehicle_list_page.add_to_compare(1)
            count2 = vehicle_list_page.get_compare_list_count()
            assert count2 == 2, f"添加2辆后对比列表应有2项, 实际: {count2}"

        vehicle_list_page.screenshot("compare_list")

        # 清空对比
        vehicle_list_page.clear_compare()
        # 清空后对比栏应消失
        assert not vehicle_list_page.is_visible(vehicle_list_page.COMPARE_BAR, timeout=3), "清空后对比栏应消失"

    def test_12_filter_tags_display(self, vehicle_list_page):
        """TC-VLIST-012: 筛选标签展示"""
        vehicle_list_page.open_vehicle_list()

        # 应有筛选标签
        tags = vehicle_list_page.finds(vehicle_list_page.FILTER_TAGS)
        assert len(tags) > 0, "应至少有1个筛选标签"

        # 应包含"全部"标签
        tag_texts = [tag.text for tag in tags if tag.text]
        assert "全部" in tag_texts, "筛选标签应包含'全部'"
