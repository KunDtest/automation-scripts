from base.get_driver import GetDriver
from page.page_manage_login import PageManageLogin
from page.page_manage_event_kyt import PageManageKyt
import pytest

class TestManageEventKyt:
    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageManageLogin(self.driver)

        yield
        GetDriver().quit_driver()

    def test001_manage_event_kyt_all(self,fixture_yield,name='dingkun',pwd='admin',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6,noid='JQHDG00000546'):
        self.login.page_manage_login_verify(name,pwd,otp1,otp2,otp3,otp4,otp5,otp6)
        PageManageKyt(self.driver).page_manage_kyt_test_all(noid)

if __name__ == "__main__":
    pytest.main()

