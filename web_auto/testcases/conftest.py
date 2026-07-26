# -*- coding: utf-8 -*-
"""testcases 目录 conftest, 显式引入上层 web_auto/conftest.py 中的所有 fixtures"""
import sys, os
# 确保上层目录的 conftest.py 被 pytest 加载
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# pytest 会自动发现上层 conftest, 此文件的存在确保 testcases 目录
# 不是被当作独立 rootdir, 而是作为 web_auto 的子目录运行
