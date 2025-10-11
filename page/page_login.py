from base.base_Page import *

from base.get_logger import *

# # 获取log日志器
log = GetLogger().get_logger()

class PageLogin(Base):
    def __init__(self,driver):
        super().__init__(driver)
    # 输入邮箱地址
    def page_input_email(self, email):
        log.info("[page_login]:对{}元素 输入用户名{}操作".format(page.login_email, email))
        self.base_input(page.login_email, email)

    # 输入邮箱密码
    def page_input_pwd(self, pwd):
        log.info("[page_login]:对{}元素 输入密码{}操作".format(page.login_pwd, pwd))
        self.base_input(page.login_pwd, pwd)

    # 点击 Sign In登录
    def page_click_login_sign_in(self):
        log.info("[page_login]:执行{}元素点击操作".format(page.login_sign_in))
        self.base_click(page.login_sign_in)

    # 输入验证码
    def page_input_otp1(self, otp1):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.login_otp1, otp1))
        self.base_input(page.login_otp1, otp1)

    def page_input_otp2(self, otp2):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.login_otp2, otp2))
        self.base_input(page.login_otp2, otp2)

    def page_input_otp3(self, otp3):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.login_otp3, otp3))
        self.base_input(page.login_otp3, otp3)

    def page_input_otp4(self, otp4):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.login_otp4, otp4))
        self.base_input(page.login_otp4, otp4)

    def page_input_otp5(self, otp5):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.login_otp5, otp5))
        self.base_input(page.login_otp5, otp5)

    def page_input_otp6(self, otp6):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.login_otp6, otp6))
        self.base_input(page.login_otp6, otp6)

    # 获取邮箱为空提示信息
    def page_get_email_empty_info_text(self):
        return self.base_get_text(page.login_email_empty_info)

    # 获取密码为空提示信息
    def page_get_pwd_empty_info_text(self):
        return self.base_get_text(page.login_pwd_empty_info)

    # 获取错误提示框信息
    def page_get_err_info_text(self):
        return self.base_get_text(page.login_err_info)

    # 获取验证码页面信息
    def page_get_otp_info(self):
        return self.base_get_text(page.login_otp_info)

    # 获取登录成功页面信息
    def page_login_success(self):
        return self.base_get_text(page.login_success_link)

    # 判断是否登录成功（也可以是第二种验证登录成功方式）
    def page_if_login_success(self):
        # 注意 一定要将找元素的结果返回，True：存在
        return self.base_element_is_exist(page.login_success_link)

    # 组合业务方法 登录业务直接调用
    # 1、邮箱为空
    def page_login_email_empty(self,pwd,expectRes):
        log.info("[page_login]:正在执行登录操作，密码：{}，预期结果：{}".format(pwd,expectRes))
        self.page_input_pwd(pwd)
        self.page_click_login_sign_in()
        sleep(2)
        actualRes = self.page_get_email_empty_info_text()
        print(actualRes)
        assert expectRes in actualRes

    # 2、密码为空
    def page_login_pwd_empty(self, email,expectRes):
        log.info("[page_login]:正在执行登录操作，用户名：{}，预期结果：{}".format(email,expectRes))
        self.page_input_email(email)
        self.page_click_login_sign_in()
        sleep(2)
        actualRes = self.page_get_pwd_empty_info_text()
        print(actualRes)
        assert expectRes in actualRes

    # 3、邮箱，密码同时为空
    def page_login_email_pwd_empty(self,expectRes1,expectRes2):
        log.info("[page_login]:正在执行登录操作,预期结果1：{}，预期结果2：{}".format(expectRes1,expectRes2))
        self.page_click_login_sign_in()
        sleep(2)
        actualRes1 = self.page_get_email_empty_info_text()
        assert expectRes1 in actualRes1
        actualRes2 = self.page_get_pwd_empty_info_text()
        assert expectRes2 in actualRes2

    # 4、邮箱不存在或密码不符合规定
    def page_login_email_pwd_not_rule(self, email, pwd,expectRes):
        log.info("[page_login]:正在执行登录操作，用户名：{}，密码：{}，预期结果：{}".format(email,pwd,expectRes))
        self.page_input_email(email)
        self.page_input_pwd(pwd)
        self.page_click_login_sign_in()
        sleep(2)
        actualRes = self.page_get_err_info_text()
        assert expectRes in actualRes

    # 5、正确进入验证页面
    def page_login_otp(self, email, pwd, expectRes):
        log.info("[page_login]:正在执行登录操作，用户名：{}，密码：{}，预期结果：{}".format(email,pwd,expectRes))
        self.page_input_email(email)
        self.page_input_pwd(pwd)
        self.page_click_login_sign_in()
        actualRes = self.page_get_otp_info()
        assert expectRes in actualRes

    # 6、正确进入商户Home页面
    def page_login_otp_success(self, email,pwd,otp1,otp2,otp3,otp4,otp5,otp6,expectRes):
        log.info(
            "[page_login]:正在执行登录操作，用户名：{}，密码：{}，验证码1：{}，验证码2：{}，验证码3：{}，验证码4：{}，验证码5：{}，验证码6：{}，预期结果：{}".format(
                email, pwd, otp1, otp2, otp3, otp4, otp5, otp6,expectRes))
        self.page_input_email(email)
        self.page_input_pwd(pwd)
        self.page_click_login_sign_in()
        sleep(1)
        self.page_input_otp1(otp1)
        self.page_input_otp2(otp2)
        self.page_input_otp3(otp3)
        self.page_input_otp4(otp4)
        self.page_input_otp5(otp5)
        self.page_input_otp6(otp6)
        sleep(3)
        actualRes = self.page_login_success()
        assert expectRes in actualRes