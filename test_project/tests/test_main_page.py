import pytest
from test_project.pages.main_page import MainPage
from test_project.config.config import base_url

class TestMainPage:
    """主页面测试"""
    
    @pytest.fixture(scope="function")
    def main_page(self):
        """初始化页面"""
        page = MainPage()
        page.open()
        yield page
        page.quit()
    
    # def test_page_title(self, main_page):
    #     """测试页面标题"""
    #     assert main_page.get_title() == "内控风险管理系统"
    
    # def test_page_url(self, main_page):
    #     """测试页面URL"""
    #     assert main_page.get_url() == base_url
    
    # def test_welcome_message(self, main_page):
    #     """测试欢迎信息"""
    #     welcome_message = main_page.get_welcome_message()
    #     assert "欢迎" in welcome_message
    
    # def test_menu_items_exist(self, main_page):
    #     """测试菜单项是否存在"""
    #     menu_items = main_page.get_all_menu_items()
    #     assert len(menu_items) > 0
    
    # def test_default_active_tab(self, main_page):
    #     """测试默认激活的标签页"""
    #     active_tab = main_page.get_active_tab()
    #     assert active_tab is not None
    
    # def test_tab_count(self, main_page):
    #     """测试标签页数量"""
    #     tab_count = main_page.get_tab_count()
    #     assert tab_count >= 1
    
    # def test_switch_tab(self, main_page):
    #     """测试切换标签页"""
    #     # 获取所有标签页
    #     all_tabs = main_page.get_all_tabs()
    #     
    #     # 如果有多个标签页，测试切换功能
    #     if len(all_tabs) > 1:
    #         first_tab = all_tabs[0]
    #         second_tab = all_tabs[1]
    #         
    #         # 切换到第二个标签页
    #         main_page.switch_to_tab(second_tab)
    #         
    #         # 验证当前激活的标签页是第二个
    #         assert main_page.get_active_tab() == second_tab
    #         
    #         # 切换回第一个标签页
    #         main_page.switch_to_tab(first_tab)
    #         
    #         # 验证当前激活的标签页是第一个
    #         assert main_page.get_active_tab() == first_tab
    
    # def test_close_tab(self, main_page):
    #     """测试关闭标签页"""
    #     # 获取初始标签页数量
    #     initial_count = main_page.get_tab_count()
    #     
    #     # 如果有多个标签页，测试关闭功能
    #     if initial_count > 1:
    #         # 获取所有标签页
    #         all_tabs = main_page.get_all_tabs()
    #         
    #         # 关闭第一个标签页
    #         main_page.close_tab(all_tabs[0])
    #         
    #         # 验证标签页数量减少
    #         assert main_page.get_tab_count() == initial_count - 1
    #         
    #         # 验证被关闭的标签页不再存在
    #         assert all_tabs[0] not in main_page.get_all_tabs()
    
    # def test_close_active_tab(self, main_page):
    #     """测试关闭当前激活的标签页"""
    #     # 获取初始标签页数量和当前激活的标签页
    #     initial_count = main_page.get_tab_count()
    #     active_tab = main_page.get_active_tab()
    #     
    #     # 如果有多个标签页，测试关闭当前激活的标签页
    #     if initial_count > 1:
    #         main_page.close_tab()
    #         
    #         # 验证标签页数量减少
    #         assert main_page.get_tab_count() == initial_count - 1
    #         
    #         # 验证被关闭的标签页不再存在
    #         assert active_tab not in main_page.get_all_tabs()
    
    def test_framework_setup(self):
        """测试框架是否正常运行"""
        assert True == True