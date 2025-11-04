from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.safari.options import Options as SafariOptions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import os
import time
from test_project.config.config import *

class Driver:
    def __init__(self):
        """初始化浏览器驱动"""
        self.driver = self._get_driver()
        self.wait = WebDriverWait(self.driver, explicitly_wait)
        self.driver.implicitly_wait(implicitly_wait)
        self.driver.maximize_window()
    
    def _get_driver(self):
        """根据配置获取浏览器驱动"""
        if browser == 'chrome':
            options = ChromeOptions()
            # 添加 Chrome 选项
            # options.add_argument('--headless')  # 无头模式
            # options.add_argument('--disable-gpu')  # 禁用 GPU
            # options.add_argument('--no-sandbox')  # 非沙箱模式
            return webdriver.Chrome(options=options)
        elif browser == 'firefox':
            options = FirefoxOptions()
            # 添加 Firefox 选项
            # options.add_argument('--headless')
            return webdriver.Firefox(options=options)
        elif browser == 'edge':
            options = EdgeOptions()
            # 添加 Edge 选项
            # options.add_argument('--headless')
            return webdriver.Edge(options=options)
        elif browser == 'safari':
            options = SafariOptions()
            # 添加 Safari 选项
            # options.add_argument('--headless')
            return webdriver.Safari(options=options)
        else:
            raise ValueError(f"不支持的浏览器: {browser}")
    
    def get(self, url):
        """打开指定 URL"""
        self.driver.get(url)
    
    def find_element(self, locator, timeout=None):
        """查找单个元素，支持显式等待"""
        try:
            if timeout:
                wait = WebDriverWait(self.driver, timeout)
                return wait.until(EC.presence_of_element_located(locator))
            else:
                return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            raise NoSuchElementException(f"未找到元素: {locator}")
    
    def find_elements(self, locator, timeout=None):
        """查找多个元素，支持显式等待"""
        try:
            if timeout:
                wait = WebDriverWait(self.driver, timeout)
                return wait.until(EC.presence_of_all_elements_located(locator))
            else:
                return self.wait.until(EC.presence_of_all_elements_located(locator))
        except TimeoutException:
            return []
    
    def click(self, locator, timeout=None):
        """点击元素"""
        element = self.find_element(locator, timeout)
        element.click()
    
    def send_keys(self, locator, text, timeout=None):
        """向元素输入文本"""
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator, timeout=None):
        """获取元素文本"""
        element = self.find_element(locator, timeout)
        return element.text
    
    def get_attribute(self, locator, attribute, timeout=None):
        """获取元素属性值"""
        element = self.find_element(locator, timeout)
        return element.get_attribute(attribute)
    
    def is_element_present(self, locator, timeout=None):
        """判断元素是否存在"""
        try:
            self.find_element(locator, timeout)
            return True
        except NoSuchElementException:
            return False
    
    def switch_to_frame(self, locator_or_id, timeout=None):
        """切换到iframe"""
        if isinstance(locator_or_id, tuple):
            frame = self.find_element(locator_or_id, timeout)
            self.driver.switch_to.frame(frame)
        else:
            self.driver.switch_to.frame(locator_or_id)
    
    def switch_to_default_content(self):
        """切换回默认内容"""
        self.driver.switch_to.default_content()
    
    def switch_to_window(self, window_handle=None):
        """切换到指定窗口，如果没有指定则切换到最新打开的窗口"""
        if window_handle:
            self.driver.switch_to.window(window_handle)
        else:
            self.driver.switch_to.window(self.driver.window_handles[-1])
    
    def get_current_window_handle(self):
        """获取当前窗口句柄"""
        return self.driver.current_window_handle
    
    def get_all_window_handles(self):
        """获取所有窗口句柄"""
        return self.driver.window_handles
    
    def screenshot(self, name=None):
        """截图并保存到指定目录"""
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)
        
        if name:
            filename = f"{name}_{time.strftime('%Y%m%d_%H%M%S')}.png"
        else:
            filename = f"screenshot_{time.strftime('%Y%m%d_%H%M%S')}.png"
        
        filepath = os.path.join(screenshot_dir, filename)
        self.driver.save_screenshot(filepath)
        return filepath
    
    def close(self):
        """关闭当前窗口"""
        self.driver.close()
    
    def quit(self):
        """退出浏览器"""
        self.driver.quit()
    
    def get_title(self):
        """获取页面标题"""
        return self.driver.title
    
    def get_url(self):
        """获取当前页面URL"""
        return self.driver.current_url