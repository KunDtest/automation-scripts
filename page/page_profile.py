from base.base_Page import *

class PageProfile(Base):

    # 点击商户图标
    def page_click_profile_merchant_icon(self):
        log.info('[page_profile]:正在对{}元素执行点击操作'.format(page.profile_merchant_icon))
        self.base_click(page.profile_merchant_icon)

    # 点击Logout按钮
    def page_click_profile_logout(self):
        log.info('[page_profile]:正在对{}元素执行点击操作'.format(page.profile_logout))
        self.base_click(page.profile_logout)

    # 点击Change Password按钮
    def page_click_profile_change_password(self):
        log.info('[page_profile]:正在对{}元素执行点击操作'.format(page.profile_change_password))
        self.base_click(page.profile_change_password)

    # 输入Manage Password页面Current Password值
    def page_input_profile_current_password(self,current_password):
        log.info('[page_profile]:对{}元素 输入搜索值{}操作'.format(page.profile_current_password, current_password))
        self.base_input(page.profile_current_password, current_password)

    # 输入Manage Password页面New Password值
    def page_input_profile_new_password(self,new_password):
        log.info('[page_profile]:对{}元素 输入搜索值{}操作'.format(page.profile_new_password, new_password))
        self.base_input(page.profile_new_password, new_password)

    # 输入Manage Password页面Confirm Password值
    def page_input_profile_confirm_password(self,confirm_password):
        log.info('[page_profile]:对{}元素 输入搜索值{}操作'.format(page.profile_confirm_password, confirm_password))
        self.base_input(page.profile_confirm_password, confirm_password)

    # 输入Manage Password页面2FA值
    def page_input_profile_password_opt(self,opt):
        log.info('[page_profile]:对{}元素 输入搜索值{}操作'.format(page.profile_password_opt, opt))
        self.base_input(page.profile_password_opt, opt)

    # 点击Manage Password页面Cancel按钮
    def page_click_profile_password_cancel(self):
        log.info('[page_profile]:正在对{}元素执行点击操作'.format(page.profile_password_cancel))
        self.base_click(page.profile_password_cancel)

    # 点击Manage Password页面Submit按钮
    def page_click_profile_password_submit(self):
        log.info('[page_profile]:正在对{}元素执行点击操作'.format(page.profile_password_submit))
        self.base_click(page.profile_password_submit)

    # 点击Manage Password页面Close按钮
    def page_click_profile_password_close(self):
        log.info('[page_profile]:正在对{}元素执行点击操作'.format(page.profile_password_close))
        self.base_click(page.profile_password_close)



    # # 点击Invoice Page Configuration按钮
    # def page_click_profile_invoice_configuration(self):
    #     log.info('[page_profile]:正在对{}元素执行点击操作'.format(page.profile_invoice_configuration))
    #     self.base_click(page.profile_invoice_configuration)
    #
    #
    # # 点击Add External AUD Bank Account按钮
    # def page_click_profile_add_bank_account(self):
    #     log.info('[page_profile]:正在对{}元素执行点击操作'.format(page.profile_add_bank_account))
    #     self.base_click(page.profile_add_bank_account)


    # 组合业务方法 profile修改密码直接调用
    def page_profile_change_password(self,current_password,new_password,confirm_password,opt):
        self.page_click_profile_merchant_icon()
        self.page_click_profile_change_password()
        self.page_input_profile_current_password(current_password)
        self.page_input_profile_new_password(new_password)
        self.page_input_profile_confirm_password(confirm_password)
        self.page_input_profile_password_opt(opt)
        self.page_click_profile_password_submit()
        self.page_click_profile_password_close()


