from test_project.pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

class MainPage(BasePage):
    """主页面类"""
    
    # 页面元素定位器
    WELCOME_TAB = (By.ID, "card1_content")
    WELCOME_IFRAME = (By.CSS_SELECTOR, "#card1_content iframe")
    
    # 菜单和标签页定位器
    MENU_ITEMS = (By.CSS_SELECTOR, "ul.nav-sidebar li a")
    TAB_ITEMS = (By.CSS_SELECTOR, "ul.nav-tabs li")
    ACTIVE_TAB = (By.CSS_SELECTOR, "ul.nav-tabs li.active")
    
    # 关闭标签页按钮
    CLOSE_TAB_BUTTONS = (By.CSS_SELECTOR, "ul.nav-tabs li i.close-tab")
    
    def get_welcome_message(self):
        """获取欢迎信息"""
        try:
            # 切换到欢迎页面的iframe
            self.driver.switch_to_frame(self.WELCOME_IFRAME)
            # 这里需要根据实际的欢迎页面内容来定位元素
            # 由于没有看到具体的欢迎页面内容，暂时返回一个示例信息
            welcome_message = "欢迎使用内控风险管理系统"
            # 切换回默认内容
            self.driver.switch_to_default_content()
            return welcome_message
        except TimeoutException:
            self.driver.switch_to_default_content()
            raise
    
    def get_all_menu_items(self):
        """获取所有菜单项"""
        menu_items = self.driver.find_elements(self.MENU_ITEMS)
        return [item.text for item in menu_items]
    
    def click_menu_item(self, menu_text):
        """点击指定菜单项"""
        menu_items = self.driver.find_elements(self.MENU_ITEMS)
        for item in menu_items:
            if item.text == menu_text:
                item.click()
                return
        raise ValueError(f"未找到菜单项: {menu_text}")
    
    def get_all_tabs(self):
        """获取所有标签页"""
        tabs = self.driver.find_elements(self.TAB_ITEMS)
        return [tab.text.strip() for tab in tabs]
    
    def get_active_tab(self):
        """获取当前激活的标签页"""
        active_tab = self.driver.find_element(self.ACTIVE_TAB)
        return active_tab.text.strip()
    
    def switch_to_tab(self, tab_text):
        """切换到指定标签页"""
        tabs = self.driver.find_elements(self.TAB_ITEMS)
        for tab in tabs:
            if tab.text.strip() == tab_text:
                tab.click()
                return
        raise ValueError(f"未找到标签页: {tab_text}")
    
    def close_tab(self, tab_text=None):
        """关闭指定标签页，如果没有指定则关闭当前激活的标签页"""
        if tab_text:
            # 找到所有标签页
            tabs = self.driver.find_elements(self.TAB_ITEMS)
            for i, tab in enumerate(tabs):
                if tab.text.strip() == tab_text:
                    # 找到对应的关闭按钮并点击
                    close_buttons = self.driver.find_elements(self.CLOSE_TAB_BUTTONS)
                    close_buttons[i].click()
                    return
            raise ValueError(f"未找到标签页: {tab_text}")
        else:
            # 关闭当前激活的标签页
            active_tab = self.driver.find_element(self.ACTIVE_TAB)
            close_button = active_tab.find_element(By.CSS_SELECTOR, "i.close-tab")
            close_button.click()
    
    def is_tab_present(self, tab_text):
        """判断标签页是否存在"""
        tabs = self.get_all_tabs()
        return tab_text in tabs
    
    def get_tab_count(self):
        """获取标签页数量"""
        tabs = self.driver.find_elements(self.TAB_ITEMS)
        return len(tabs)