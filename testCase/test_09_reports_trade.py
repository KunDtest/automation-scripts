from base.get_driver import GetDriver
from base.base_Page import *
from page.page_login import PageLogin
from page.page_reports_trade import PageReportsTrade
from time import sleep
import pytest

# 获取log日志器
log = GetLogger().get_logger()

class TestReportsTrade():

    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageLogin(self.driver)
        self.login.page_login_otp_success(email='706952306@qq.com', pwd='DK3492947989dk#', otp1=1, otp2=2, otp3=3,
                                          otp4=4, otp5=5, otp6=6, expectRes='Welcome,')
        sleep(2)
        PageReportsTrade(self.driver).page_click_reports()
        sleep(1)
        PageReportsTrade(self.driver).page_click_reports_trade()
        sleep(3)

        yield
        self.driver.quit()

    def test001_reports_trade_id_search(self,fixture_yield,trade_id='80'):
        PageReportsTrade(self.driver).page_reports_trade_id_search(trade_id)

    def test002_reports_trade_id_reset(self,fixture_yield,trade_id='80'):
        PageReportsTrade(self.driver).page_reports_trade_id_search(trade_id)
        PageReportsTrade(self.driver).page_click_reports_trade_reset()

    def test003_reports_trade_id_export(self,fixture_yield,trade_id='80'):
        PageReportsTrade(self.driver).page_reports_trade_id_search(trade_id)

if __name__ == '__main__':
    pytest.main()


