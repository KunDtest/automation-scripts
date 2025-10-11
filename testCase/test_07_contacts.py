from base.get_driver import GetDriver
from page.page_login import PageLogin
from page.page_contacts import PageContacts
from base.base_Page import *
from time import sleep
import pytest

# 获取log日志器
log = GetLogger().get_logger()

class TestContacts():
    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageLogin(self.driver)
        self.login.page_login_otp_success(email='706952306@qq.com',pwd='DK3492947989dk#',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6,expectRes='Welcome,')
        sleep(3)
        PageContacts(self.driver).page_click_contacts()
        sleep(5)
        yield
        self.driver.quit()

    # 新增客户
    def test001_contacts_create_contact(self, fixture_yield,create_name='test001',create_email='dingktester3@163.com',create_number='1234567890',create_address='Shanghai,CHINA',create_notes='合作伙伴'):
        PageContacts(self.driver).page_contacts_create_contact(create_name,create_email,create_number,create_address,create_notes)

    # 编辑客户-地址
    def test002_contacts_edit_contact_all(self, fixture_yield,create_name='test002',create_number='1234567890',create_address='NanJing,CHINA',create_notes='合伙人'):
        PageContacts(self.driver).page_contacts_edit_contact_all(create_name,create_number,create_address,create_notes)

    # 删除客户
    def test003_contacts_delete_contact(self, fixture_yield):
        PageContacts(self.driver).page_click_contacts_delete()
        sleep(2)
        PageContacts(self.driver).page_click_contacts_delete_ok()
        sleep(2)

    # 根据Name提交进行查询
    def test004_contacts_name_search(self,fixture_yield,name='dingktester22222'):
        PageContacts(self.driver).page_input_contacts_search_value(name)
        PageContacts(self.driver).page_click_contacts_search()
        sleep(2)

    # 根据Email进行查询
    def test005_contacts_email_search(self,fixture_yield,email="dingktester2@163.com"):
        PageContacts(self.driver).page_input_contacts_search_value(email)
        PageContacts(self.driver).page_click_contacts_search()
        sleep(2)

    # 根据Number进行查询
    def test006_contacts_number_search(self,fixture_yield,number="123456"):
        PageContacts(self.driver).page_input_contacts_search_value(number)
        PageContacts(self.driver).page_click_contacts_search()
        sleep(2)


    # 切换Verification Fail标签---相关操作同All
    def test007_contacts_fail_label(self,fixture_yield):
        PageContacts(self.driver).page_click_contacts_fail_label()
        sleep(1)
        PageContacts(self.driver).page_click_contacts_edit()
        sleep(2)

    # 切换Verified标签---相关操作同All
    def test008_contacts_Verified_label(self,fixture_yield):
        PageContacts(self.driver).page_click_contacts_verified_label()
        sleep(1)
        PageContacts(self.driver).page_click_contacts_edit()
        sleep(2)

    # 切换Suspended标签---相关操作同All
    def test009_contacts_suspended_label(self,fixture_yield):
        PageContacts(self.driver).page_click_contacts_suspended_label()
        sleep(5)
        PageContacts(self.driver).page_click_contacts_edit()
        sleep(2)
        PageContacts(self.driver).page_click_contacts_close()
        sleep(2)

if __name__ == '__main__':
    pytest.main()