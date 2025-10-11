from base.base_Page import *
from base.get_logger import *

# # 获取log日志器
log = GetLogger().get_logger()

class PageManageWarning(Base):
    def __init__(self,driver):
        super().__init__(driver)
        # 初始化跳转登录页面
        self.driver.get(page.URL1)

    # 点击Event模块
    def page_click_manage_event(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event))
        self.base_click(page.event)

    # 点击Event-Trade Process模块
    def page_click_manage_event_warning(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning))
        self.base_click(page.event_warning)

     # 输入Event-Warning-Search值
    def page_input_manage_event_warning_noname(self,noname):
        log.info("[page_manage_warning]:对{}元素 输入noname{}操作".format(page.event_warning_noname, noname))
        self.base_input(page.event_warning_noname, noname)


    # 点击Event-Warning-Search按钮
    def page_click_manage_event_warning_search(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_search))
        self.base_click(page.event_warning_search)

    # 点击Event-Warning-ALL标签
    def page_click_manage_event_warning_all(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_all))
        self.base_click(page.event_warning_all)

    # 点击Event-Warning-InvoiceNO字段（四标签共用）
    def page_click_manage_event_warning_invoiceno(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_invoiceno))
        self.base_click(page.event_warning_invoiceno)

    # 点击Event-Warning-Wallet_Address-Copy按钮（四标签共用）
    def page_click_manage_event_warning_wallet_address_copy(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_wallet_address_copy))
        self.base_click(page.event_warning_wallet_address_copy)

    # 点击Event-Warning-Destination_Address-Copy按钮（四标签共用）
    def page_click_manage_event_warning_destination_address_copy(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_destination_address_copy))
        self.base_click(page.event_warning_destination_address_copy)

    # 点击Event-Warning-Handle下拉框（四标签共用）
    def page_click_manage_event_warning_handle(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_handle))
        self.base_click(page.event_warning_handle)

    # 点击Event-Warning-Handle-Accepted下拉框（四标签共用）
    def page_click_manage_event_warning_handle_accepted(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_handle_accepted))
        self.base_click(page.event_warning_handle_accepted)

    # 点击Event-Warning-Handle-Refunded下拉框（四标签共用）
    def page_click_manage_event_warning_handle_refunded(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_handle_refunded))
        self.base_click(page.event_warning_handle_refunded)

    # 点击Event-Warning-Cancel按钮（四标签共用ALL/Pending）
    def page_click_manage_event_warning_cancel(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_cancel))
        self.base_click(page.event_warning_cancel)

    # 点击Event-Warning-Confirm按钮（四标签共用ALL/Pending）
    def page_click_manage_event_warning_confirm(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_confirm))
        self.base_click(page.event_warning_confirm)

    # 点击Event-Warning-Pending标签
    def page_click_manage_event_warning_pending(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_pending))
        self.base_click(page.event_warning_pending)

    # 点击Event-Warning_Accepted标签
    def page_click_manage_event_warning_accepted(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_accepted))
        self.base_click(page.event_warning_accepted)

    # 点击Event-Warning_Refunded标签
    def page_click_manage_event_warning_refunded(self):
        log.info("[page_manage_warning]:执行{}元素点击操作".format(page.event_warning_refunded))
        self.base_click(page.event_warning_refunded)

# 业务组合
    def page_warning_test(self,noname):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_warning()
        sleep(2)
        self.page_click_manage_event_warning_refunded()
        sleep(2)
        self.page_click_manage_event_warning_pending()
        sleep(2)
        self.page_click_manage_event_warning_accepted()
        sleep(2)
        self.page_click_manage_event_warning_wallet_address_copy()
        sleep(2)
        self.page_click_manage_event_warning_destination_address_copy()
        sleep(2)
        self.page_click_manage_event_warning_all()
        sleep(2)
        self.page_input_manage_event_warning_noname(noname)
        sleep(2)
        self.page_click_manage_event_warning_search()
        sleep(2)
        self.page_click_manage_event_warning_handle()
        sleep(2)
        self.page_click_manage_event_warning_handle_refunded()
        sleep(2)
        self.page_click_manage_event_warning_cancel()
        sleep(2)
        self.page_click_manage_event_warning_handle()
        sleep(2)
        self.page_click_manage_event_warning_handle_accepted()
        sleep(2)
        self.page_click_manage_event_warning_confirm()
        sleep(1)
        self.page_click_manage_event_warning_invoiceno()
        sleep(2)








