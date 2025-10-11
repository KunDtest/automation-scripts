from base.base_Page import *

from base.get_logger import *

# # 获取log日志器
log = GetLogger().get_logger()

class PageManageLogin(Base):
    def __init__(self,driver):
        super().__init__(driver)
        # 初始化跳转登录页面
        self.driver.get(page.URL1)

    # 输入邮箱地址
    def page_input_manage_name(self, name):
        log.info("[page_login]:对{}元素 输入用户名{}操作".format(page.manage_login_name, name))
        self.base_input(page.manage_login_name, name)

    # 输入邮箱密码
    def page_input_manage_pwd(self, pwd):
        log.info("[page_login]:对{}元素 输入密码{}操作".format(page.manage_login_pwd, pwd))
        self.base_input(page.manage_login_pwd, pwd)

    # 点击 Sign In登录
    def page_click_manage_login_sign_in(self):
        log.info("[page_login]:执行{}元素点击操作".format(page.manage_login_sign_in))
        self.base_click(page.manage_login_sign_in)

    # 输入验证码
    def page_input_manage_verify_code1(self, otp1):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.manage_login_otp1, otp1))
        self.base_input(page.manage_login_otp1, otp1)

    def page_input_manage_verify_code2(self, otp2):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.manage_login_otp2, otp2))
        self.base_input(page.manage_login_otp2, otp2)

    def page_input_manage_verify_code3(self, otp3):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.manage_login_otp3, otp3))
        self.base_input(page.manage_login_otp3, otp3)

    def page_input_manage_verify_code4(self, otp4):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.manage_login_otp4, otp4))
        self.base_input(page.manage_login_otp4, otp4)

    def page_input_manage_verify_code5(self, otp5):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.manage_login_otp5, otp5))
        self.base_input(page.manage_login_otp5, otp5)

    def page_input_manage_verify_code6(self, otp6):
        log.info("[page_login]:对{}元素 输入验证码{}操作".format(page.manage_login_otp6, otp6))
        self.base_input(page.manage_login_otp6, otp6)


    # 组合业务方法 登录业务直接调用
    def page_manage_login(self, name, pwd):
        log.info("[page_login]:正在执行登录操作，用户名：{}，密码：{}".format(name,pwd))
        self.page_input_manage_name(name)
        self.page_input_manage_pwd(pwd)
        self.page_click_manage_login_sign_in()


    def page_manage_login_verify(self, name,pwd,otp1,otp2,otp3,otp4,otp5,otp6):
        log.info(
            "[page_login]:正在执行登录操作，用户名：{}，密码：{}，验证码1：{}，验证码2：{}，验证码3：{}，验证码4：{}，验证码5：{}，验证码6：{}".format(
                name, pwd, otp1, otp2, otp3, otp4, otp5, otp6))
        self.page_input_manage_name(name)
        self.page_input_manage_pwd(pwd)
        self.page_click_manage_login_sign_in()
        self.page_input_manage_verify_code1(otp1)
        self.page_input_manage_verify_code2(otp2)
        self.page_input_manage_verify_code3(otp3)
        self.page_input_manage_verify_code4(otp4)
        self.page_input_manage_verify_code5(otp5)
        self.page_input_manage_verify_code6(otp6)
        sleep(3)



