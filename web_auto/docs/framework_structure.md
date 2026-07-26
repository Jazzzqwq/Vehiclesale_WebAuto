# AutoMart 自动化测试框架结构说明

## 目录树

```
tests/web_auto/
├── base_page.py              # Page Object 基类, 封装 WebDriver 通用操作
├── config.py                 # 真实配置 (git 忽略, 需自行创建)
├── config.example.py         # 配置示例模板 (提交到仓库)
├── conftest.py               # pytest fixtures (driver/页面对象注入)
├── run_tests.py              # 测试运行入口脚本
├── requirements.txt          # Python 依赖清单
├── pages/                    # PO 模式 - 页面对象层
│   ├── __init__.py
│   ├── login_page.py         # 登录页 (手机号+密码)
│   ├── register_page.py      # 注册页 (表单验证+注册流程)
│   ├── home_page.py          # 首页 (Banner/热门车型/导航)
│   ├── vehicle_list_page.py  # 车辆列表 (筛选/搜索/分页/对比)
│   ├── vehicle_detail_page.py# 车辆详情 (参数/颜色/选装包/评价)
│   └── order_confirm_page.py # 订单确认 (选配/门店/意向金/下单)
├── testcases/                # 测试用例层 (与页面解耦)
│   ├── test_01_register.py   # 注册模块 8 条
│   ├── test_02_login.py      # 登录模块 7 条
│   ├── test_03_home.py       # 首页模块 13 条
│   ├── test_04_vehicle_list.py   # 车辆列表 12 条
│   ├── test_05_vehicle_detail.py# 车辆详情 14 条
│   └── test_06_order_flow.py # 订单流程 10 条
├── reports/                  # 测试报告输出 (git 忽略)
│   └── report.html
└── screenshots/              # 失败截图 (git 忽略)
```

## 分层架构

```
┌─────────────────────────────────────────┐
│  testcases/  测试用例层                   │  
│  (test_01 ~ test_06)                    │
├─────────────────────────────────────────┤
│  pages/  页面对象层 (PO)                  │  封装元素定位 + 页面操作
│  (login_page, home_page ...)            │  页面改版只需维护本层
├─────────────────────────────────────────┤
│  base_page.py  基类                      │  封装 WebDriver 通用操作
│  (find/click/input/wait/message)        │  + Element Plus 组件方法
├─────────────────────────────────────────┤
│  conftest.py  pytest fixtures           │  driver 创建 + 页面对象注入
│  config.py    全局配置                   │  URL/账号/浏览器/报告
└─────────────────────────────────────────┘
```

## 三层结构示例 (以登录页为例)

页面对象内部采用三层组织:

1. **元素定位层**: 常量定义,与 `.vue` 源文件行号对应,页面改版时只改这里
2. **页面操作层**: 单个操作 (input_username / click_login)
3. **业务流程层**: 组合操作 (login_as_user = 输入手机号 + 输入密码 + 点击登录)

```python
class LoginPage(BasePage):
    # 1. 元素定位
    USERNAME_INPUT = (By.CSS_SELECTOR, "input[placeholder='手机号']")
    LOGIN_BTN = (By.XPATH, "//button[contains(@class,'login-btn')]")

    # 2. 页面操作
    def input_username(self, username): ...
    def click_login(self): ...

    # 3. 业务流程
    def login_as_user(self, phone=None, password=None):
        self.input_username(phone)
        self.input_password(password)
        self.click_login()
```

## Element Plus 组件封装

`base_page.py` 针对项目前端 (Vue3 + Element Plus) 封装了通用组件操作:

- `el_select_option`: el-select 下拉选择
- `el_radio_select`: el-radio 单选
- `el_menu_item`: el-menu 菜单点击
- `wait_loading_dismiss`: v-loading 遮罩等待
- `get_success_message / get_error_message`: el-message 消息获取
- `get_form_error`: el-form-item 表单验证错误
