from base.get_driver import GetDriver
from page.page_manage_login import PageManageLogin
from page.page_manage_event_kyb import PageManageKyb
import pytest

class TestManageEventKyb:
    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageManageLogin(self.driver)

        yield
        GetDriver().quit_driver()

    def test001_manage_event_kyb_all(self,fixture_yield,name='dingkun',pwd='admin',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6):
        self.login.page_manage_login_verify(name,pwd,otp1,otp2,otp3,otp4,otp5,otp6)
        PageManageKyb(self.driver).page_manage_event_kyb_all()

    def test002_manage_event_kyb_pending(self, fixture_yield, name='dingkun', pwd='admin', otp1=1, otp2=2, otp3=3, otp4=4,
                                     otp5=5, otp6=6):
        self.login.page_manage_login_verify(name, pwd, otp1, otp2, otp3, otp4, otp5, otp6)
        PageManageKyb(self.driver).page_manage_event_kyb_pending()

    def test003_manage_event_kyb_fail(self, fixture_yield, name='dingkun', pwd='admin', otp1=1, otp2=2, otp3=3, otp4=4,
                                     otp5=5, otp6=6,idname=225):
        self.login.page_manage_login_verify(name, pwd, otp1, otp2, otp3, otp4, otp5, otp6)
        PageManageKyb(self.driver).page_manage_event_kyb_fail(idname)

    def test004_manage_event_kyb_verified(self, fixture_yield, name='dingkun', pwd='admin', otp1=1, otp2=2, otp3=3, otp4=4,
                                     otp5=5, otp6=6,idname=226):
        self.login.page_manage_login_verify(name, pwd, otp1, otp2, otp3, otp4, otp5, otp6)
        PageManageKyb(self.driver).page_manage_event_kyb_verified(idname)

    def test005_manage_event_kyb_suspended(self, fixture_yield, name='dingkun', pwd='admin', otp1=1, otp2=2, otp3=3, otp4=4,
                                     otp5=5, otp6=6,idname=226):
        self.login.page_manage_login_verify(name, pwd, otp1, otp2, otp3, otp4, otp5, otp6)
        PageManageKyb(self.driver).page_manage_event_kyb_suspended(idname)

    def test006_manage_event_kyb_other(self, fixture_yield, name='dingkun', pwd='admin', otp1=1, otp2=2, otp3=3, otp4=4,
                                     otp5=5, otp6=6,idname=134):
        self.login.page_manage_login_verify(name, pwd, otp1, otp2, otp3, otp4, otp5, otp6)
        PageManageKyb(self.driver).page_manage_event_kyb_other(idname)

if __name__ == "__main__":
    pytest.main()

