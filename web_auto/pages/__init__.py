# -*- coding: utf-8 -*-
"""页面对象包初始化"""
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.home_page import HomePage
from pages.vehicle_list_page import VehicleListPage
from pages.vehicle_detail_page import VehicleDetailPage
from pages.order_confirm_page import OrderConfirmPage

__all__ = [
    "LoginPage",
    "RegisterPage",
    "HomePage",
    "VehicleListPage",
    "VehicleDetailPage",
    "OrderConfirmPage",
]
