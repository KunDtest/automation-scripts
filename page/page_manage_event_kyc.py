from base.base_Page import *

class PageManageKyc(Base):
    def __init__(self,driver):
        super().__init__(driver)
        # 初始化跳转登录页面
        self.driver.get(page.URL1)

    # 点击Event模块
    def page_click_manage_event(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event))
        self.base_click(page.event)

    # 点击Event-KYC模块
    def page_click_manage_event_kyc(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc))
        self.base_click(page.event_kyc)

     # 输入Event-KYC-Search值
    def page_input_manage_event_kyc_nanuem(self,nanuem):
        log.info("[page_manage_kyc]:对{}元素 输入idname{}操作".format(page.event_kyc_nanuem,nanuem))
        self.base_input(page.event_kyc_nanuem, nanuem)


    # 点击Event-KYC-Search按钮
    def page_click_manage_event_kyc_search(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_search))
        self.base_click(page.event_kyc_search)

    # 点击Event-KYC-ALL标签
    def page_click_manage_event_kyc_all(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_all))
        self.base_click(page.event_kyc_all)

    # 点击Event-KYC-Detail字段（五标签共用）
    def page_click_manage_event_kyc_detail(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_detail))
        self.base_click(page.event_kyc_detail)

    # 点击Event-KYC-Pending-Verification标签
    def page_click_manage_event_kyc_pending(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_pending))
        self.base_click(page.event_kyc_pending)

    # 点击Event-KYC-Pending-Approve按钮（两标签共用）
    def page_click_manage_event_kyc_pending_approve(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_pending_approve))
        self.base_click(page.event_kyc_pending_approve)

    # 点击Event-KYC-Pending-Reject按钮（两标签共用）
    def page_click_manage_event_kyc_pending_reject(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_pending_reject))
        self.base_click(page.event_kyc_pending_reject)

    # 点击Event-KYC-Cancel按钮（三标签共用 ALL/Pending/Fail）
    def page_click_manage_event_kyc_cancel(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_cancel))
        self.base_click(page.event_kyc_cancel)

    # 点击Event-KYC-Confirm按钮（三标签共用 ALL/Pending/Fail）
    def page_click_manage_event_kyc_confirm(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_confirm))
        self.base_click(page.event_kyc_confirm)

    # 点击Event-KYC_Verified标签
    def page_click_manage_event_kyc_verified(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_verified))
        self.base_click(page.event_kyc_verified)

    # 点击Event-KYC-Verified-Suspend按钮（两标签共用）
    def page_click_manage_event_kyc_verified_suspend(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_verified_suspend))
        self.base_click(page.event_kyc_verified_suspend)

    # 点击Event-KYC_Fail标签
    def page_click_manage_event_kyc_fail(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_fail))
        self.base_click(page.event_kyc_fail)

    # 点击Event-KYC-Fail-Approve按钮（两标签共用）
    def page_click_manage_event_kyc_fail_approve(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_fail_approve))
        self.base_click(page.event_kyc_fail_approve)

    # 点击Event-KYC_Suspended标签
    def page_click_manage_event_kyc_suspended(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_suspended))
        self.base_click(page.event_kyc_suspended)

    # 点击Event-KYC-Active按钮（两标签共用）
    def page_click_manage_event_kyc_suspended_active(self):
        log.info("[page_manage_kyc]:执行{}元素点击操作".format(page.event_kyc_suspended_active))
        self.base_click(page.event_kyc_suspended_active)


    # 组合方法---检测所有方法正常执行
    # ALL标签操作
    def page_manage_event_kyc_all(self):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyc()
        sleep(2)
        self.page_click_manage_event_kyc_all()
        sleep(2)
        self.page_click_manage_event_kyc_detail()
        sleep(2)

    # Pending标签操作
    def page_manage_event_kyc_pending(self):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyc()
        sleep(2)
        self.page_click_manage_event_kyc_all()
        sleep(2)
        self.page_click_manage_event_kyc_pending()
        sleep(2)
        self.page_click_manage_event_kyc_pending_reject()
        sleep(2)
        self.page_click_manage_event_kyc_cancel()
        sleep(2)
        self.page_click_manage_event_kyc_pending_approve()
        sleep(2)
        self.page_click_manage_event_kyc_confirm()
        sleep(2)

    # Verified标签操作
    def page_manage_event_kyc_verified(self, nanuem):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyc()
        sleep(2)
        self.page_click_manage_event_kyc_verified()
        sleep(2)
        self.page_input_manage_event_kyc_nanuem(nanuem)
        sleep(2)
        self.page_click_manage_event_kyc_search()
        sleep(2)
        self.page_click_manage_event_kyc_verified_suspend()
        sleep(2)

    # Fail标签操作
    def page_manage_event_kyc_fail(self,nanuem):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyc()
        sleep(2)
        self.page_click_manage_event_kyc_fail()
        sleep(2)
        self.page_input_manage_event_kyc_nanuem(nanuem)
        sleep(2)
        self.page_click_manage_event_kyc_search()
        sleep(2)
        self.page_click_manage_event_kyc_fail_approve()
        sleep(2)
        self.page_click_manage_event_kyc_cancel()
        sleep(2)

    # Suspended标签操作
    def page_manage_event_kyc_suspended(self, nanuem):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyc()
        sleep(2)
        self.page_click_manage_event_kyc_suspended()
        sleep(2)
        self.page_input_manage_event_kyc_nanuem(nanuem)
        sleep(2)
        self.page_click_manage_event_kyc_search()
        sleep(2)
        self.page_click_manage_event_kyc_suspended_active()
        sleep(2)






















