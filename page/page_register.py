from base.base_Page import *

class PageRegister(Base):
    def __init__(self,driver):
        super().__init__(driver)

    # 点击 Register按钮
    def page_click_register(self):
        log.info("[page_register]:执行{}元素点击操作".format(page.register))
        self.base_click(page.register)

    # 输入注册邮箱地址
    def page_input_register_email(self, register_email):
        log.info("[page_register]:对{}元素 输入用户名{}操作".format(page.register_email, register_email))
        self.base_input(page.register_email, register_email)

    # 输入注册密码
    def page_input_register_pwd(self, pwd):
        log.info("[page_register]:对{}元素 输入密码{}操作".format(page.register_pwd, pwd))
        self.base_input(page.register_pwd, pwd)

    # 点击注册密码显隐按钮
    def page_click_register_pwd_eye(self):
        log.info("[page_register]:执行{}元素点击操作".format(page.register_pwd_eye))
        self.base_click(page.register_pwd_eye)

    # 输入二次密码确认
    def page_input_register_confirm_pwd(self, confirm_pwd):
        log.info("[page_register]:对{}元素 输入密码{}操作".format(page.register_confirm_pwd,confirm_pwd))
        self.base_input(page.register_confirm_pwd,confirm_pwd)

    # 点击二次密码确认显隐按钮
    def page_click_register_confirm_pwd_eye(self):
        log.info("[page_register]:执行{}元素点击操作".format(page.register_confirm_pwd_eye ))
        self.base_click(page.register_confirm_pwd_eye )

    # 点击勾选框
    def page_click_register_check_box(self):
        log.info("[page_register]:执行{}元素点击操作".format(page.register_check_box))
        self.base_click(page.register_check_box)

    # 点击Privacy Policy协议
    def page_click_register_privacy_policy(self):
        log.info("[page_register]:执行{}元素点击操作".format(page.register_privacy_policy))
        self.base_click(page.register_privacy_policy)

    # 点击Privacy Consent协议
    def page_click_register_privacy_consent(self):
        log.info("[page_register]:执行{}元素点击操作".format(page.register_privacy_consent))
        self.base_click(page.register_privacy_consent)

    # 点击Terms and Conditions协议
    def page_click_register_terms_conditions(self):
        log.info("[page_register]:执行{}元素点击操作".format(page.register_terms_conditions))
        self.base_click(page.register_terms_conditions)

    # 点击Financial Services Guide协议
    def page_click_register_financial_services_guide(self):
        log.info("[page_register]:执行{}元素点击操作".format(page.register_financial_services_guide))
        self.base_click(page.register_financial_services_guide)

    # 点击Create按钮
    def page_click_register_create(self):
        log.info("[page_register]:执行{}元素点击操作".format(page.register_create))
        self.base_click(page.register_create)

    # 获取邮箱为空提示信息
    def page_get_register_email_empty_info_text(self):
        return self.base_get_text(page.register_email_empty_info)

    # 获取密码为空提示信息
    def page_get_register_pwd_empty_info_text(self):
        return self.base_get_text(page.register_pwd_empty_info)

    # 获取密码二次确认为空信息提示
    def page_get_register_confirm_pwd_empty_info_text(self):
        return self.base_get_text(page.register_confirm_pwd_empty_info)

    # 获取勾选框提示语
    def page_get_register_check_box_info_text(self):
        return self.base_get_text(page.register_check_box_info)

    # 获取错误提示框信息
    def page_get_register_err_info_text(self):
        return self.base_get_text(page.register_err_info)

    # 获取邮件发送成功信息提示
    def page_get_register_send_email_success(self):
        return self.base_get_text(page.register_send_email_success)



    # 组合业务方法 登录业务直接调用
    # 1、邮箱为空
    def page_register_email_empty(self,pwd,confirm_pwd,expectRes):
        log.info("[page_login]:正在执行注册操作，密码：{}，二次密码：{}，预期结果：{}".format(pwd,confirm_pwd,expectRes))
        self.page_click_register()
        sleep(1)
        self.page_input_register_pwd(pwd)
        self.page_click_register_pwd_eye()
        self.page_input_register_confirm_pwd(confirm_pwd)
        self.page_click_register_confirm_pwd_eye()
        self.page_click_register_check_box()
        self.page_click_register_create()
        sleep(2)
        actualRes = self.page_get_register_email_empty_info_text()
        print(actualRes)
        assert expectRes in actualRes

    # 2、密码为空
    def page_register_pwd_empty(self, email,confirm_pwd,expectRes):
        log.info(
            "[page_login]:正在执行注册操作，邮箱：{}，二次密码：{}，预期结果：{}".format(email, confirm_pwd, expectRes))
        self.page_click_register()
        sleep(1)
        self.page_input_register_email(email)
        self.page_input_register_confirm_pwd(confirm_pwd)
        self.page_click_register_confirm_pwd_eye()
        self.page_click_register_check_box()
        self.page_click_register_create()
        sleep(2)
        actualRes = self.page_get_register_pwd_empty_info_text()
        print(actualRes)
        assert expectRes in actualRes

    # 3、二次密码为空
    def page_register_confirm_pwd_empty(self, email,pwd,expectRes):
        log.info(
            "[page_login]:正在执行注册操作，邮箱：{}，密码：{}，预期结果：{}".format(email, pwd, expectRes))
        self.page_click_register()
        sleep(1)
        self.page_input_register_email(email)
        self.page_input_register_pwd(pwd)
        self.page_click_register_pwd_eye()
        self.page_click_register_check_box()
        self.page_click_register_create()
        sleep(2)
        actualRes = self.page_get_register_confirm_pwd_empty_info_text()
        print(actualRes)
        assert expectRes in actualRes

    # 4、邮箱，密码,二次密码同时为空
    def page_register_email_pwd_confirm_empty(self,expectRes1,expectRes2,expectRes3):
        log.info("[page_login]:正在执行登录操作,预期结果1：{}，预期结果2：{}，预期结果3：{}".format(expectRes1,expectRes2,expectRes3))
        self.page_click_register()
        sleep(1)
        self.page_click_register_check_box()
        self.page_click_register_create()
        sleep(2)
        actualRes1 = self.page_get_register_email_empty_info_text()
        assert expectRes1 in actualRes1
        actualRes2 = self.page_get_register_pwd_empty_info_text()
        assert expectRes2 in actualRes2
        actualRes3 = self.page_get_register_confirm_pwd_empty_info_text()
        assert expectRes3 in actualRes3

    # 5、两次密码输入不一致
    def page_register_confirm_pwd_err(self, email,pwd,confirm_pwd,expectRes):
        log.info(
            "[page_login]:正在执行注册操作，邮箱：{}，密码：{}，二次密码：{}，预期结果：{}".format(email, pwd,confirm_pwd, expectRes))
        self.page_click_register()
        sleep(1)
        self.page_input_register_email(email)
        self.page_click_register_pwd_eye()
        self.page_input_register_pwd(pwd)
        self.page_click_register_pwd_eye()
        self.page_input_register_confirm_pwd(confirm_pwd)
        self.page_click_register_confirm_pwd_eye()
        sleep(2)
        actualRes = self.page_get_register_confirm_pwd_empty_info_text()
        print(actualRes)
        assert expectRes in actualRes

    # 6、勾选框未勾选
    def page_register_check_box_err(self, email,pwd,confirm_pwd,expectRes):
        log.info(
            "[page_login]:正在执行注册操作，邮箱：{}，密码：{}，二次密码：{}，预期结果：{}".format(email, pwd,confirm_pwd, expectRes))
        self.page_click_register()
        sleep(1)
        self.page_input_register_email(email)
        self.page_click_register_pwd_eye()
        self.page_input_register_pwd(pwd)
        self.page_click_register_pwd_eye()
        self.page_input_register_confirm_pwd(confirm_pwd)
        self.page_click_register_confirm_pwd_eye()
        self.page_click_register_create()
        sleep(2)
        actualRes = self.page_get_register_check_box_info_text()
        print(actualRes)
        assert expectRes in actualRes

    # 7、发送邮箱正确
    def page_register_send_email_success(self, email,pwd,confirm_pwd,expectRes):
        log.info(
            "[page_login]:正在执行注册操作，邮箱：{}，密码：{}，二次密码：{}，预期结果：{}".format(email, pwd,confirm_pwd, expectRes))
        self.page_click_register()
        sleep(1)
        self.page_input_register_email(email)
        self.page_click_register_pwd_eye()
        self.page_input_register_pwd(pwd)
        self.page_click_register_pwd_eye()
        self.page_input_register_confirm_pwd(confirm_pwd)
        self.page_click_register_confirm_pwd_eye()
        self.page_click_register_check_box()
        self.page_click_register_create()
        sleep(2)
        actualRes = self.page_get_register_send_email_success()
        print(actualRes)
        assert expectRes in actualRes

    # 8、邮箱已注册
    def page_register_email_registered(self, email, pwd, confirm_pwd, expectRes):
        log.info(
            "[page_login]:正在执行注册操作，邮箱：{}，密码：{}，二次密码：{}，预期结果：{}".format(email, pwd, confirm_pwd,
                                                                                           expectRes))
        self.page_click_register()
        sleep(1)
        self.page_input_register_email(email)
        self.page_click_register_pwd_eye()
        self.page_input_register_pwd(pwd)
        self.page_click_register_pwd_eye()
        self.page_input_register_confirm_pwd(confirm_pwd)
        self.page_click_register_confirm_pwd_eye()
        self.page_click_register_check_box()
        self.page_click_register_create()
        sleep(2)
        actualRes = self.page_get_register_err_info_text()
        print(actualRes)
        assert expectRes in actualRes
