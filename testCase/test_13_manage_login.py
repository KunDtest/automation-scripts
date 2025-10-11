from selenium import webdriver
import page
from base.get_driver import GetDriver
from page.page_manage_login import PageManageLogin
import pytest

class TestLogin:
    @pytest.fixture()
    def fixture_yield(self):
        # 以下四行优化
        self.driver = webdriver.Chrome()
        self.driver.get(page.URL)
        self.driver.maximize_window()
        self.driver.implicitly_wait(3)
        # self.driver = GetDriver().get_driver()
        self.login = PageManageLogin(self.driver)

        yield
        # 以下单行优化
        self.driver.quit()
        # GetDriver().quit_driver()

    def test001_manage_login(self,fixture_yield,name='dingkun',pwd='admin',):
        self.login.page_manage_login(name,pwd)

    def test002_login_verify(self,fixture_yield,name='dingkun',pwd='admin',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6):
        self.login.page_manage_login_verify(name,pwd,otp1,otp2,otp3,otp4,otp5,otp6)


if __name__ == "__main__":
    pytest.main()
