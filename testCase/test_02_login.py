from base.get_driver import GetDriver
from page.page_login import PageLogin
import pytest
from utils.read_get_type import Case

class TestLogin:
    @pytest.fixture()
    def fixture_yield(self):
        # 以下四行优化
        # self.driver = webdriver.Chrome()
        # self.driver.get(page.URL)
        # self.driver.maximize_window()
        # self.driver.implicitly_wait(3)
        self.driver = GetDriver().get_driver()
        self.login = PageLogin(self.driver)

        yield
        # 以下单行优化
        self.driver.quit()
        # GetDriver().quit_driver()

    # 1、邮箱为空
    def test001_login_email_empty(self,fixture_yield,pwd='DK3492947989dk#',expectRes='Please enter email'):
        self.login.page_login_email_empty(pwd,expectRes)

    # 2、密码为空
    def test002_login_pwd_empty(self,fixture_yield,email='706952306@qq.com',expectRes='Please enter password'):
        self.login.page_login_pwd_empty(email,expectRes)

    # 3、邮箱，密码同时为空
    def test003_login_email_pwd_empty(self,fixture_yield,expectRes1='Please enter email',expectRes2='Please enter password'):
        self.login.page_login_email_pwd_empty(expectRes1,expectRes2)

    case_login = Case().read_get_json("merchant_data.json",'Login')
    @pytest.mark.parametrize("email,pwd,expectRes",case_login)
    # 4、邮箱不存在或密码不符合规定
    def test004_login_email_pwd_not_rule(self,fixture_yield,email,pwd,expectRes):
        self.login.page_login_email_pwd_not_rule(email,pwd,expectRes)

    # 5、正确进入验证页面
    # @pytest.mark.parametrize(email,pwd,[('706952306@qq.com','DK3492947989dk#'),])
    def test005_login_otp(self,fixture_yield,email='706952306@qq.com',pwd='DK3492947989dk#',expectRes='Two Factor Authentication'):
        self.login.page_login_otp(email,pwd,expectRes)

    # 6、输入错误的OPT验证码
    def test007_login_otp_err(self,fixture_yield,email,pwd,otp1,otp2,otp3,otp4,otp5,otp6,expectRes):
        self.login.page_login_otp_success(email,pwd,otp1,otp2,otp3,otp4,otp5,otp6,expectRes)

    # 7、正确进入商户Home页面
    def test006_login_otp_success(self,fixture_yield,email='706952306@qq.com',pwd='DK3492947989dk#',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6,expectRes='Welcome,'):
        self.login.page_login_otp_success(email,pwd,otp1,otp2,otp3,otp4,otp5,otp6,expectRes)

if __name__ == "__main__":
    pytest.main()
