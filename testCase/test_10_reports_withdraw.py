from base.get_driver import GetDriver
from base.base_Page import *
from page.page_login import PageLogin
from page.page_reports_withdraw import PageReportsWithdraw
from time import sleep
import pytest

# 获取log日志器
log = GetLogger().get_logger()

class TestReportsWithdraw():

    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageLogin(self.driver)
        self.login.page_login_otp_success(email='706952306@qq.com',pwd='DK3492947989dk#',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6,expectRes='Welcome,')
        sleep(2)
        PageReportsWithdraw(self.driver).page_click_reports()
        sleep(1)
        PageReportsWithdraw(self.driver).page_click_reports_withdraw()
        sleep(1)

        yield
        sleep(5)
        self.driver.quit()

    def test001_reports_withdraw_id_search(self,fixture_yield,withdraw_id='74'):
        PageReportsWithdraw(self.driver).page_reports_withdraw_id_search(withdraw_id)

    def test002_reports_withdraw_id_reset(self,fixture_yield,withdraw_id='74'):
        PageReportsWithdraw(self.driver).page_reports_withdraw_id_search(withdraw_id)
        PageReportsWithdraw(self.driver).page_click_reports_withdraw_reset()

    def test003_reports_withdraw_id_export(self,fixture_yield,withdraw_id='74'):
        PageReportsWithdraw(self.driver).page_reports_withdraw_id_search(withdraw_id)


if __name__ == '__main__':
    pytest.main()


