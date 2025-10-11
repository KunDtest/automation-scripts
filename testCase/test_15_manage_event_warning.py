from base.get_driver import GetDriver
from page.page_manage_login import PageManageLogin
from page.page_manage_event_warning import PageManageWarning
import pytest

class TestManageEventWarning:
    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageManageLogin(self.driver)

        yield
        GetDriver().quit_driver()

    def test001_manage_event_warning(self,fixture_yield,name='dingkun',pwd='admin',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6,noname='JQHDG00000545'):
        self.login.page_manage_login_verify(name,pwd,otp1,otp2,otp3,otp4,otp5,otp6)
        PageManageWarning(self.driver).page_warning_test(noname)


if __name__ == "__main__":
    pytest.main()

