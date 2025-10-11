from base.get_driver import GetDriver
from page.page_login import PageLogin
from page.page_home import PageHome
from base.base_Page import *
import pytest

# 获取log日志器
log = GetLogger().get_logger()

class TestHome():
    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageLogin(self.driver)
        self.login.page_login_otp_success(email='706952306@qq.com',pwd='DK3492947989dk#',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6,expectRes='Welcome,')
        yield
        self.driver.quit()

    def test001_home_new_invoice(self,fixture_yield):
        PageHome(self.driver).page_click_home_new_invoice()

    def test002_home_add_bank_account(self,fixture_yield):
        PageHome(self.driver).page_click_home_add_bank_account()

    def test003_home_add_contact(self,fixture_yield):
        PageHome(self.driver).page_click_home_add_contact()

if __name__=="__main__":
    # pytest.main()
    pytest.main(['-s','--setup-show','test_03_home.py'])
