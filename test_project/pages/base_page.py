from test_project.utils.driver import Driver
from test_project.config.config import *

class BasePage:
    def __init__(self, driver: Driver = None):
        """初始化页面类"""
        if driver:
            self.driver = driver
        else:
            self.driver = Driver()
    
    def open(self, url=None):
        """打开页面"""
        if url:
            self.driver.get(url)
        else:
            self.driver.get(base_url)
    
    def close(self):
        """关闭当前窗口"""
        self.driver.close()
    
    def quit(self):
        """退出浏览器"""
        self.driver.quit()
    
    def refresh(self):
        """刷新页面"""
        self.driver.refresh()
    
    def get_title(self):
        """获取页面标题"""
        return self.driver.get_title()
    
    def get_url(self):
        """获取当前页面URL"""
        return self.driver.get_url()