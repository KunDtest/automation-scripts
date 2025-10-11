from base.base_Page import *
from base.get_logger import *

# # 获取log日志器
log = GetLogger().get_logger()

class PageHome(Base):
    def __init__(self,driver):
        super().__init__(driver)
    # 点击New Invoice按钮
    def page_click_home_new_invoice(self):
        log.info("[page_home]:执行{}元素点击操作".format(page.home_new_invoice))
        self.base_click(page.home_new_invoice)

     # 点击Add Bank Account按钮
    def page_click_home_add_bank_account(self):
        log.info("[page_home]:执行{}元素点击操作".format(page.home_add_bank_account))
        self.base_click(page.home_add_bank_account)

    # 点击Add Contact按钮
    def page_click_home_add_contact(self):
        log.info("[page_home]:执行{}元素点击操作".format(page.home_add_contact))
        self.base_click(page.home_add_contact)
