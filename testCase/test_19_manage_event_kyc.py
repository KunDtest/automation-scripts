from base.get_driver import GetDriver
from page.page_manage_login import PageManageLogin
from page.page_manage_event_kyc import PageManageKyc
import pytest

class TestManageEventKyc:
    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageManageLogin(self.driver)

        yield
        GetDriver().quit_driver()

    def test001_manage_event_kyc_all(self,fixture_yield,name='dingkun',pwd='admin',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6):
        self.login.page_manage_login_verify(name,pwd,otp1,otp2,otp3,otp4,otp5,otp6)
        PageManageKyc(self.driver).page_manage_event_kyc_all()

    def test002_manage_event_kyc_pending(self, fixture_yield, name='dingkun', pwd='admin', otp1=1, otp2=2, otp3=3, otp4=4,
                                     otp5=5, otp6=6):
        self.login.page_manage_login_verify(name, pwd, otp1, otp2, otp3, otp4, otp5, otp6)
        PageManageKyc(self.driver).page_manage_event_kyc_pending()

    def test003_manage_event_kyc_verified(self, fixture_yield, name='dingkun', pwd='admin', otp1=1, otp2=2, otp3=3, otp4=4,
                                     otp5=5, otp6=6,nanuem='test003'):
        self.login.page_manage_login_verify(name, pwd, otp1, otp2, otp3, otp4, otp5, otp6)
        PageManageKyc(self.driver).page_manage_event_kyc_verified(nanuem)

    def test004_manage_event_kyc_fail(self, fixture_yield, name='dingkun', pwd='admin', otp1=1, otp2=2, otp3=3, otp4=4,
                                     otp5=5, otp6=6,nanuem='a1b'):
        self.login.page_manage_login_verify(name, pwd, otp1, otp2, otp3, otp4, otp5, otp6)
        PageManageKyc(self.driver).page_manage_event_kyc_fail(nanuem)

    def test005_manage_event_kyc_suspended(self, fixture_yield, name='dingkun', pwd='admin', otp1=1, otp2=2, otp3=3, otp4=4,
                                     otp5=5, otp6=6,idname='test003'):
        self.login.page_manage_login_verify(name, pwd, otp1, otp2, otp3, otp4, otp5, otp6)
        PageManageKyc(self.driver).page_manage_event_kyc_suspended(idname)


if __name__ == "__main__":
    pytest.main()

