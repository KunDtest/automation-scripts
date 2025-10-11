from base.get_driver import GetDriver
from page.page_login import PageLogin
from page.page_register import PageRegister
import pytest

class TestRegister:
    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageLogin(self.driver)

        yield
        # 以下单行优化
        self.driver.quit()

    # 1、邮箱为空
    def test001_register_email_empty(self,fixture_yield,pwd='DK3492947989dk#',confirm_pwd='DK3492947989dk#',expectRes='Please enter email'):
        PageRegister(self.driver).page_register_email_empty(pwd,confirm_pwd,expectRes)

    # 2、密码为空
    def test002_register_pwd_empty(self,fixture_yield,email='706952306@163.com',confirm_pwd='DK3492947989dk#',expectRes='Please enter password'):
        PageRegister(self.driver).page_register_pwd_empty(email,confirm_pwd,expectRes)

    # 3、二次密码为空
    def test003_register_confirm_pwd_empty(self,fixture_yield,email='706952306@163.com',pwd='DK3492947989dk#',expectRes='Please enter confirmPassword'):
        PageRegister(self.driver).page_register_confirm_pwd_empty(email,pwd,expectRes)

    # 4、邮箱，密码,二次密码同时为空
    def test004_register_email_pwd_confirm_empty(self,fixture_yield,expectRes1='Please enter email',expectRes2='Please enter password',expectRes3='Please enter confirmPassword'):
        PageRegister(self.driver).page_register_email_pwd_confirm_empty(expectRes1,expectRes2,expectRes3)

    # 5、两次密码输入不一致
    def test005_register_confirm_pwd_err(self,fixture_yield,email='706952306@163.com',pwd='DK3492947989dk#',confirm_pwd='DK3492947989dk',expectRes='The new password that you entered do not match!'):
        PageRegister(self.driver).page_register_confirm_pwd_err(email,pwd,confirm_pwd,expectRes)

    # 6、勾选框未勾选
    def test006_register_check_box_err(self,fixture_yield,email='706952306@163.com',pwd='DK3492947989dk#',confirm_pwd='DK3492947989dk#',expectRes='Should accept agreement'):
        PageRegister(self.driver).page_register_check_box_err(email,pwd,confirm_pwd,expectRes)

    # 7、发送邮箱正确-即注册成功
    def test007_register_send_email_success(self,fixture_yield,email='qwertyu@163.com',pwd='DK3492947989dk#',confirm_pwd='DK3492947989dk#',expectRes='Verify your email'):
        PageRegister(self.driver).page_register_send_email_success(email,pwd,confirm_pwd,expectRes)

    # 8、邮箱已注册
    def test008_register_email_registered(self,fixture_yield,email='706952306@qq.com',pwd='DK3492947989dk#',confirm_pwd='DK3492947989dk#',expectRes='The email you entered is already registered'):
        PageRegister(self.driver).page_register_email_registered(email,pwd,confirm_pwd,expectRes)

if __name__ == "__main__":
    pytest.main()
