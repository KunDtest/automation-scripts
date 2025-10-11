from selenium import webdriver

from base.base_Page import *
from page.page_login import PageLogin
from page.page_profile import PageProfile
from time import sleep
import pytest

class TestProfile():

    @pytest.fixture()
    def fixture_yield(self):
        self.driver = webdriver.Chrome()
        self.driver.get(page.URL)
        self.driver.maximize_window()
        self.driver.implicitly_wait(3)
        self.login = PageLogin(self.driver)
        self.login.page_login_otp_success(email='706952306@qq.com',pwd='DK3492947989dk#',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6,expectRes='Welcome,')
        sleep(2)

        yield
        sleep(5)
        self.driver.quit()

    def test001_profile_change_password(self,fixture_yield,current_password='DK3492947989dk#',new_password='DK3492947989dk@',confirm_password='DK3492947989dk@',opt=111111):
        PageProfile(self.driver).page_profile_change_password(current_password,new_password,confirm_password,opt)


if __name__ == '__main__':
    pytest.main()


