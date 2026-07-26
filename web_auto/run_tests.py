# -*- coding: utf-8 -*-
"""
Web 自动化测试运行脚本
用法:
    python run_tests.py              # 运行全部测试
    python run_tests.py login        # 运行指定测试模块 (如 login/register/home/vehicle_list/vehicle_detail/order_flow)
    python run_tests.py --headless   # 无头模式运行
    python run_tests.py --report     # 生成 HTML 报告
"""
import os
import sys
import argparse
import subprocess

# ============ 路径配置 ============
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
TESTCASES_DIR = os.path.join(SCRIPT_DIR, "testcases")

# 测试模块映射
TEST_MODULES = {
    "register": "test_01_register.py",
    "login": "test_02_login.py",
    "home": "test_03_home.py",
    "vehicle_list": "test_04_vehicle_list.py",
    "vehicle_detail": "test_05_vehicle_detail.py",
    "order_flow": "test_06_order_flow.py",
}


def parse_args():
    parser = argparse.ArgumentParser(description="汽车销售网站 Web 自动化测试")
    parser.add_argument(
        "module",
        nargs="?",
        default=None,
        help=f"测试模块: {', '.join(TEST_MODULES.keys())} (不指定则运行全部)",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="无头模式运行 (不显示浏览器窗口)",
    )
    parser.add_argument(
        "--report",
        action="store_true",
        help="生成 HTML 测试报告 (需要 pytest-html)",
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="详细输出模式",
    )
    parser.add_argument(
        "-k", "--keyword",
        default=None,
        help="只运行包含关键字的测试用例",
    )
    parser.add_argument(
        "-m", "--marker",
        default=None,
        help="只运行带指定标记的测试用例",
    )
    return parser.parse_args()


def check_dependencies():
    """检查依赖是否安装"""
    missing = []
    try:
        import selenium
    except ImportError:
        missing.append("selenium")
    try:
        import pytest
    except ImportError:
        missing.append("pytest")

    if missing:
        print("[ERROR] 缺少依赖包: " + ", ".join(missing))
        print("请运行: pip install " + " ".join(missing))
        return False
    return True


def set_headless_mode():
    """通过环境变量设置无头模式 (config.py 读取)"""
    os.environ["WEB_TEST_HEADLESS"] = "1"
    # 直接修改 config.py 中的 headless 配置
    config_path = os.path.join(SCRIPT_DIR, "config.py")
    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            content = f.read()
        content = content.replace('"headless": False', '"headless": True')
        with open(config_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("[INFO] 已启用无头模式")


def build_pytest_command(args):
    """构建 pytest 命令"""
    cmd = [sys.executable, "-m", "pytest"]

    # 测试目标
    if args.module:
        if args.module not in TEST_MODULES:
            print(f"[ERROR] 未知测试模块: {args.module}")
            print(f"可用模块: {', '.join(TEST_MODULES.keys())}")
            sys.exit(1)
        test_file = os.path.join(TESTCASES_DIR, TEST_MODULES[args.module])
        cmd.append(test_file)
    else:
        cmd.append(TESTCASES_DIR)

    # 详细输出
    if args.verbose:
        cmd.append("-v")
    else:
        cmd.append("-q")

    # 关键字过滤
    if args.keyword:
        cmd.extend(["-k", args.keyword])

    # 标记过滤
    if args.marker:
        cmd.extend(["-m", args.marker])

    # HTML 报告
    if args.report:
        report_dir = os.path.join(SCRIPT_DIR, "reports")
        os.makedirs(report_dir, exist_ok=True)
        report_file = os.path.join(report_dir, "report.html")
        cmd.extend([f"--html={report_file}", "--self-contained-html"])
        print(f"[INFO] 报告将生成到: {report_file}")

    # 常用选项
    cmd.extend([
        "--tb=short",           # 简短回溯
        "--no-header",          # 不显示头部
        "-rA",                  # 显示所有测试结果摘要
        f"--rootdir={SCRIPT_DIR}",
    ])

    return cmd


def main():
    args = parse_args()

    print("=" * 60)
    print("  汽车销售网站 Web 自动化测试")
    print("=" * 60)
    print(f"  测试目录: {SCRIPT_DIR}")
    print(f"  用例目录: {TESTCASES_DIR}")

    # 依赖检查
    if not check_dependencies():
        sys.exit(1)

    # 无头模式
    if args.headless:
        set_headless_mode()

    # 构建命令
    cmd = build_pytest_command(args)
    print(f"  运行命令: {' '.join(cmd)}")
    print("-" * 60)

    # 运行测试
    try:
        result = subprocess.run(cmd, cwd=SCRIPT_DIR)
        print("-" * 60)
        if result.returncode == 0:
            print("[SUCCESS] 所有测试通过")
        else:
            print(f"[FAILED] 测试未全部通过 (退出码: {result.returncode})")
        sys.exit(result.returncode)
    except KeyboardInterrupt:
        print("\n[INFO] 测试被用户中断")
        sys.exit(130)
    except Exception as e:
        print(f"[ERROR] 运行测试时出错: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
