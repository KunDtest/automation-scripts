from base.base_Page import *
from base.get_logger import *

# # 获取log日志器
log = GetLogger().get_logger()

class PageManageBankVerification(Base):
    def __init__(self,driver):
        super().__init__(driver)
        # 初始化跳转登录页面
        self.driver.get(page.URL1)

    # 点击Event模块
    def page_click_manage_event(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event))
        self.base_click(page.event)

    # 点击Event-Bank Verification模块
    def page_click_manage_event_bank_verification(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification))
        self.base_click(page.event_bank_verification)

     # 输入Event-Bank Verification-Search值
    def page_input_manage_event_bank_verification_nanum(self,nanum):
        log.info("[page_manage_bank_verification]:对{}元素 输入nanum{}操作".format(page.event_bank_verification_nanum, nanum))
        self.base_input(page.event_bank_verification_nanum, nanum)


    # 点击Event-Bank Verification-Search按钮
    def page_click_manage_event_bank_verification_search(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_search))
        self.base_click(page.event_bank_verification_search)

    # 点击Event-Bank Verification-ALL标签
    def page_click_manage_event_bank_verification_all(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_all))
        self.base_click(page.event_bank_verification_all)

    # 点击Event-Bank Verification-Statement字段（四标签共用）
    def page_click_manage_event_bank_verification_statement(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_statement))
        self.base_click(page.event_bank_verification_statement)

    # 点击Event-Bank Verification-Pending-Approve按钮（两标签共用）
    def page_click_manage_event_bank_verification_pending_approve(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_pending_approve))
        self.base_click(page.event_bank_verification_pending_approve)

    # 点击Event-Bank Verification-Pending-Reject按钮（两标签共用）
    def page_click_manage_event_bank_verification_pending_reject(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_pending_reject))
        self.base_click(page.event_bank_verification_pending_reject)

    # 点击Event-Bank Verification-Verified-Pasued按钮（两标签共用）
    def page_click_manage_event_bank_verification_verified_paused(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_verified_paused))
        self.base_click(page.event_bank_verification_verified_paused)

    # 点击Event-Bank Verification-Paused-Resume按钮（两标签共用）
    def page_click_manage_event_bank_verification_paused_resume(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_paused_resume))
        self.base_click(page.event_bank_verification_paused_resume)

    # 点击Event-Bank Verification-Cancel按钮（四标签共用）
    def page_click_manage_event_bank_verification_cancel(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_cancel))
        self.base_click(page.event_bank_verification_cancel)

    # 点击Event-Bank Verification-Confirm按钮（四标签共用）
    def page_click_manage_event_bank_verification_confirm(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_confirm))
        self.base_click(page.event_bank_verification_confirm)

    # 点击Event-Bank Verification-Pending标签
    def page_click_manage_event_bank_verification_pending(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_pending))
        self.base_click(page.event_bank_verification_pending)

    # 点击Event-Bank Verification_Fail标签
    def page_click_manage_event_bank_verification_fail(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_fail))
        self.base_click(page.event_bank_verification_fail)

    # 点击Event-Bank Verification_Verified标签
    def page_click_manage_event_bank_verification_verified(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_verified))
        self.base_click(page.event_bank_verification_verified)

    # 点击Event-Bank Verification_Paused标签
    def page_click_manage_event_bank_verification_paused(self):
        log.info("[page_manage_bank_verification]:执行{}元素点击操作".format(page.event_bank_verification_paused))
        self.base_click(page.event_bank_verification_paused)

    # 组合方法---检测所有方法正常执行
    def page_manage_event_bank_verification_all(self,nanum):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_bank_verification()
        sleep(2)
        self.page_click_manage_event_bank_verification_fail()
        sleep(2)
        self.page_click_manage_event_bank_verification_verified()
        sleep(2)
        self.page_click_manage_event_bank_verification_verified_paused()
        sleep(2)
        self.page_click_manage_event_bank_verification_paused()
        sleep(2)
        self.page_click_manage_event_bank_verification_paused_resume()
        sleep(2)
        self.page_input_manage_event_bank_verification_nanum(nanum)
        sleep(2)
        self.page_click_manage_event_bank_verification_search()
        sleep(2)
        self.page_click_manage_event_bank_verification_all()
        sleep(2)
        self.page_click_manage_event_bank_verification_pending_reject()
        sleep(2)
        self.page_click_manage_event_bank_verification_cancel()
        sleep(2)
        self.page_click_manage_event_bank_verification_pending()
        sleep(2)
        self.page_click_manage_event_bank_verification_pending_approve()
        sleep(2)
        self.page_click_manage_event_bank_verification_confirm()
        sleep(2)
        self.page_click_manage_event_bank_verification_all()
        sleep(2)
        self.page_click_manage_event_bank_verification_statement()
        sleep(2)


















