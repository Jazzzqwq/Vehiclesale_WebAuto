# AutoMart 在线汽车销售平台 - Web 自动化测试框架

> 基于 Selenium + Python + pytest 的 Page Object 模式自动化测试项目，覆盖注册、登录、首页、车辆列表、车辆详情、订单流程 6 大核心模块，共 **64 条** 测试用例。

## 项目简介

本项目针对 AutoMart 在线汽车销售平台（B2C 汽车销售服务，技术栈 Vue3 + Element Plus + Spring Boot）的 Web 端进行 UI 自动化测试。采用 **PO（Page Object）模式** 实现页面结构与测试逻辑解耦，页面改版时只需维护定位器层，无需修改测试用例。

测试范围覆盖用户完整购车链路：注册账号 → 登录 → 浏览首页 → 车辆列表筛选 → 查看车辆详情 → 下单，包含正向流程、表单验证、异常场景、状态流转四类用例。

## 技术栈

| 类别 | 技术 |
| --- | --- |
| 自动化框架 | Selenium WebDriver 4.1 |
| 编程语言 | Python 3.12 |
| 测试框架 | pytest 9.1 |
| 设计模式 | Page Object (三层结构) |
| 测试报告 | pytest-html 4.2 / Allure |
| 被测前端 | Vue3 + Element Plus + Vite |

## 框架结构

```
tests/web_auto/
├── base_page.py              # PO 基类, 封装 WebDriver 通用操作 + Element Plus 组件方法
├── config.py                 # 真实配置 (git 忽略, 从 example 复制)
├── config.example.py         # 配置示例模板
├── conftest.py               # pytest fixtures (driver/页面对象注入)
├── run_tests.py              # 测试运行入口脚本
├── requirements.txt          # Python 依赖清单
├── pages/                    # PO 页面对象层
│   ├── login_page.py         # 登录页
│   ├── register_page.py      # 注册页
│   ├── home_page.py          # 首页
│   ├── vehicle_list_page.py  # 车辆列表
│   ├── vehicle_detail_page.py# 车辆详情
│   └── order_confirm_page.py # 订单确认
├── testcases/                # 测试用例层 (与页面解耦)
│   ├── test_01_register.py   # 注册 8 条
│   ├── test_02_login.py      # 登录 7 条
│   ├── test_03_home.py       # 首页 13 条
│   ├── test_04_vehicle_list.py   # 车辆列表 12 条
│   ├── test_05_vehicle_detail.py# 车辆详情 14 条
│   └── test_06_order_flow.py # 订单流程 10 条
├── docs/                     # 框架说明文档
└── reports/                  # 测试报告输出 (git 忽略)
```

> 完整框架结构说明见 [`docs/framework_structure.md`](docs/framework_structure.md)

## 核心设计

### 1. PO 模式三层结构

页面对象内部按"定位器 → 页面操作 → 业务流程"三层组织，实现页面与测试解耦：

- **元素定位层**：常量定义，注释标注对应 `.vue` 源文件行号，页面改版时只改这里
- **页面操作层**：单个原子操作（如 `input_username`、`click_login`）
- **业务流程层**：组合操作（如 `login_as_user` = 输入手机号 + 密码 + 点击登录）

### 2. Element Plus 组件封装

`base_page.py` 针对项目前端（Vue3 + Element Plus）封装了通用组件操作方法，避免在每个页面重复编写：

- `el_select_option`：el-select 下拉选择
- `el_radio_select`：el-radio 单选
- `el_menu_item`：el-menu 菜单点击
- `wait_loading_dismiss`：v-loading 遮罩等待
- `get_success_message / get_error_message`：el-message 消息获取
- `get_form_error`：el-form-item 表单验证错误

### 3. 浏览器自动化特征隐藏

通过 CDP 注入脚本隐藏 `navigator.webdriver` 等自动化特征，避免被前端检测机制拦截：

```python
driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
    "source": "Object.defineProperty(navigator, 'webdriver', { get: () => undefined }); ..."
})
```

### 4. 可靠输入操作

针对浏览器自动填充/前端"记住密码"导致的输入残留问题，封装了"聚焦 + clear + Ctrl+A 全选 + Delete 删除"的可靠清空方法，确保输入框彻底清空后再输入新值。

## 测试报告

运行 `--report` 参数后，会在 `reports/` 目录生成自包含的 HTML 报告（`report.html`），可直接用浏览器打开查看。报告包含：

- **Environment**：Python 版本、pytest/selenium 版本、操作系统等环境信息
- **Summary**：测试总数、通过/失败/错误数、总耗时
- **Results**：每条用例的名称、结果、耗时，失败用例可展开查看完整堆栈

如需生成 Allure 报告（支持趋势图、用例分类、步骤详情）：

```bash
pytest testcases/ --alluredir=allure-results
allure serve allure-results
```

## 快速开始

### 环境准备

```bash
# 1. 安装依赖
cd tests/web_auto
pip install -r requirements.txt

# 2. 准备配置文件
cp config.example.py config.py
# 编辑 config.py, 填写真实的 BASE_URL 和测试账号

# 3. 启动被测系统 (AutoMart 前端开发服务器需运行在 config.py 配置的地址)
```

### 运行测试

```bash
# 运行全部测试
python run_tests.py

# 运行指定模块 (register/login/home/vehicle_list/vehicle_detail/order_flow)
python run_tests.py login

# 无头模式运行 (CI 推荐)
python run_tests.py --headless

# 生成 HTML 测试报告
python run_tests.py --report

# 只运行包含关键字的用例
python run_tests.py -k "登录成功"

# 详细输出
python run_tests.py -v
```

### 直接使用 pytest

```bash
# 运行全部用例并生成报告
pytest testcases/ --html=reports/report.html --self-contained-html

# 运行单个模块
pytest testcases/test_02_login.py -v

# 运行单个用例
pytest testcases/test_02_login.py::TestLogin::test_02_user_login_success -v
```

## 测试覆盖

| 模块 | 用例数 | 覆盖场景 |
| --- | --- | --- |
| 用户注册 | 8 | 页面加载、手机号/密码表单验证、正常注册、重复注册、登录跳转 |
| 用户登录 | 7 | 页面加载、正常登录、密码错误、空字段、手机号格式、登录态保持、退出登录 |
| 首页 | 13 | 页面加载、统计数据、Banner、热门车型、文章资讯、导航菜单、搜索、未登录态 |
| 车辆列表 | 12 | 列表加载、搜索、价格/状态筛选、清除筛选、分页、跳转详情、车辆对比、筛选标签 |
| 车辆详情 | 14 | 详情加载、基本信息、技术参数、颜色、选装包、评价、购买/预约/收藏/分享按钮、预约跳转、异常访问、未登录购买 |
| 订单流程 | 10 | 订单确认页、颜色选择、选装包、门店选择、意向金、价格计算、未选门店提交、完整下单、带选装包下单、未登录访问 |
| **合计** | **64** | |

## 项目成果

- 交付 **64 条** 测试用例，覆盖 **6 个** 核心业务模块，含正向流程、表单验证、异常场景、状态流转四类
- 独立搭建 PO 模式框架，封装 BasePage 基类与 Element Plus 组件操作方法，页面改版时只需维护定位器层
- 支持按模块执行、无头模式、HTML 报告输出、关键字过滤等灵活运行方式
- 测试过程中发现并协助修复 3 处边界校验缺失：选装包差价为负数时订单总额计算异常、车辆对比接口未校验 id 上限、订单退款权限标识与编辑操作不一致
