import pytest
from test_project.config.config import screenshot_dir
import os

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """钩子函数，用于在测试失败时截图"""
    outcome = yield
    report = outcome.get_result()
    
    # 只有当测试失败时才截图
    if report.when == "call" and report.failed:
        # 获取driver实例
        driver = item.funcargs.get("main_page")
        
        if driver and hasattr(driver, 'driver'):
            # 截图并保存
            screenshot_path = driver.driver.screenshot(f"{item.name}_failed")
            
            # 打印截图路径
            print(f"测试失败，截图已保存到: {screenshot_path}")