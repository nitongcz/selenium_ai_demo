# 测试配置文件

# 浏览器配置
browser = 'safari'  # 可以是 'chrome', 'firefox', 'edge', 'safari' 等
# 驱动路径
# 如果驱动已经在系统PATH中，可以不设置
# driver_path = {
#     'chrome': '/path/to/chromedriver',
#     'firefox': '/path/to/geckodriver',
#     'edge': '/path/to/msedgedriver'
# }

# 测试页面URL
base_url = 'file:///Users/nitong/Desktop/work/pythonProject/ai-selenium/neikongfengxian/内控风险管理系统.html'

# 超时设置
implicitly_wait = 10
explicitly_wait = 20

# 测试报告配置
report_title = '内控风险管理系统自动化测试报告'
report_description = '使用Python+Selenium+pytest+Page Object模式的自动化测试报告'
report_name = 'test_report.html'

# 截图配置
screenshot_dir = 'screenshots'