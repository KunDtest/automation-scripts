from base.get_driver import GetDriver
from base.base_Page import *
from page.page_login import PageLogin
from page.page_reports_surcharge import PageReportsSurcharge
from time import sleep
import pytest

class TestReportsSurcharge():

    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageLogin(self.driver)
        self.login.page_login_otp_success(email='706952306@qq.com',pwd='DK3492947989dk#',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6,expectRes='Welcome,')
        sleep(2)
        PageReportsSurcharge(self.driver).page_click_reports()
        sleep(1)
        PageReportsSurcharge(self.driver).page_click_reports_surcharge()
        sleep(1)

        yield
        sleep(5)
        self.driver.quit()

    # def test001_reports_surcharge_type_id_search(self,fixture_yield,type_id='74'):
    #     PageReportsSurcharge(self.driver).page_reports_surcharge_type_id_search(type_id)
    #
    # def test002_reports_surcharge_type_id_reset(self,fixture_yield,type_id='74'):
    #     PageReportsSurcharge(self.driver).page_reports_surcharge_type_id_search(type_id)
    #     PageReportsSurcharge(self.driver).page_click_reports_surcharge_reset()

    def test003_reports_surcharge_type_id_export(self,fixture_yield,type_id='74'):
        PageReportsSurcharge(self.driver).page_reports_surcharge_type_id_export(type_id)


if __name__ == '__main__':
    pytest.main()


