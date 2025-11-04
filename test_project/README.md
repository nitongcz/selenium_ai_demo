# 内控风险管理系统自动化测试工程

## 项目结构

```
test_project/
├── config/          # 配置文件
├── pages/           # Page Object 页面类
├── tests/           # 测试用例
├── utils/           # 工具类
├── reports/         # 测试报告
├── screenshots/     # 截图
├── requirements.txt # 依赖包
└── README.md        # 项目说明
```

## 技术栈

- Python 3.x
- Selenium WebDriver
- pytest 测试框架
- Page Object 设计模式

## 安装步骤

1. 安装 Python 3.x
2. 克隆项目到本地
3. 安装依赖包：
   ```
   pip install -r requirements.txt
   ```
4. 下载对应浏览器的 WebDriver，并将其添加到系统 PATH 中
   - Chrome: https://sites.google.com/chromium.org/driver/
   - Firefox: https://github.com/mozilla/geckodriver/releases
   - Edge: https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/

## 运行测试

1. 进入测试工程目录：
   ```
   cd test_project
   ```
2. 运行所有测试用例：
   ```
   pytest tests/ -v
   ```
3. 生成 HTML 测试报告：
   ```
   pytest tests/ -v --html-report=reports/test_report.html
   ```

## 项目说明

- `config/config.py`: 测试配置文件，包含浏览器类型、URL、超时设置等
- `utils/driver.py`: WebDriver 封装类，包含常用的浏览器操作方法
- `pages/base_page.py`: 基础 Page 类，所有页面类的父类
- `pages/main_page.py`: 主页面类，封装了页面的元素和操作方法
- `tests/test_main_page.py`: 主页面的测试用例
- `tests/conftest.py`: pytest 配置文件，包含测试报告和截图功能

## 注意事项

1. 请确保已正确安装浏览器和对应的 WebDriver
2. 可以在 `config/config.py` 中修改浏览器类型和其他配置
3. 测试失败时会自动截图并保存到 `screenshots` 目录
4. 测试报告默认生成在 `reports` 目录中