from base.base_Page import *

class PageManageKyb(Base):
    def __init__(self,driver):
        super().__init__(driver)
        # 初始化跳转登录页面
        self.driver.get(page.URL1)

    # 点击Event模块
    def page_click_manage_event(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event))
        self.base_click(page.event)

    # 点击Event-KYB模块
    def page_click_manage_event_kyb(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb))
        self.base_click(page.event_kyb)

     # 输入Event-KYB-Search值
    def page_input_manage_event_kyb_idname(self,idname):
        log.info("[page_manage_kyb]:对{}元素 输入idname{}操作".format(page.event_kyb_idname,idname))
        self.base_input(page.event_kyb_idname, idname)


    # 点击Event-KYB-Search按钮
    def page_click_manage_event_kyb_search(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_search))
        self.base_click(page.event_kyb_search)

    # 点击Event-KYB-ALL标签
    def page_click_manage_event_kyb_all(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_all))
        self.base_click(page.event_kyb_all)

    # 点击Event-KYB-Detail字段（四标签共用）
    def page_click_manage_event_kyb_detail(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_detail))
        self.base_click(page.event_kyb_detail)

    # 点击Event-KYB-Detail页面Back按钮（四标签共用）
    def page_click_manage_event_kyb_detail_back(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_detail_back))
        self.base_click(page.event_kyb_detail_back)

    # 点击Event-KYB-Detail页面Directors-Detail按钮（四标签共用）
    def page_click_manage_event_kyb_detail_directors_detail_one(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_detail_directors_detail_one))
        self.base_click(page.event_kyb_detail_directors_detail_one)

    # 点击Event-KYB-Detail页面Directors-Shareholders_Detail页面-X按钮
    def page_click_manage_event_kyb_detail_directors_shareholders_detail_x(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_detail_directors_shareholders_detail_x))
        self.base_click(page.event_kyb_detail_directors_shareholders_detail_x)

    # 点击Event-KYB-Detail页面Shareholders-Detail按钮（四标签共用）
    def page_click_manage_event_kyb_detail_Shareholders_detail_one(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_detail_shareholders_detail_one))
        self.base_click(page.event_kyb_detail_shareholders_detail_one)

    # 点击Event-KYB-Detail页面Back_to_hone_page按钮（四标签共用）
    def page_click_manage_event_kyb_detail_back_to_hone_page(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_detail_back_to_hone_page))
        self.base_click(page.event_kyb_detail_back_to_hone_page)

    # 点击Event-KYB-Pending-Verification标签
    def page_click_manage_event_kyb_pending(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_pending))
        self.base_click(page.event_kyb_pending)

    # 点击Event-KYB-Pending-Approve按钮（两标签共用）
    def page_click_manage_event_kyb_pending_approve(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_pending_approve))
        self.base_click(page.event_kyb_pending_approve)

    # 点击Event-KYB-Pending-Reject按钮（两标签共用）
    def page_click_manage_event_kyb_pending_reject(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_pending_reject))
        self.base_click(page.event_kyb_pending_reject)

    # 点击Event-KYB-Cancel按钮（三标签共用 ALL/Pending/Fail）
    def page_click_manage_event_kyb_cancel(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_cancel))
        self.base_click(page.event_kyb_cancel)

    # 点击Event-KYB-Confirm按钮（三标签共用 ALL/Pending/Fail）
    def page_click_manage_event_kyb_confirm(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_confirm))
        self.base_click(page.event_kyb_confirm)

    # 点击Event-KYB_Fail标签
    def page_click_manage_event_kyb_fail(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_fail))
        self.base_click(page.event_kyb_fail)

    # 点击Event-KYB-Fail-Approve按钮（两标签共用）
    def page_click_manage_event_kyb_fail_approve(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_fail_approve))
        self.base_click(page.event_kyb_fail_approve)

    # 点击Event-KYB_Verified标签
    def page_click_manage_event_kyb_verified(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_verified))
        self.base_click(page.event_kyb_verified)

    # 点击Event-KYB-Verified-Suspend按钮（两标签共用）
    def page_click_manage_event_kyb_verified_suspend(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_verified_suspend))
        self.base_click(page.event_kyb_verified_suspend)

    # 点击Event-KYB_Suspended标签
    def page_click_manage_event_kyb_suspended(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_suspended))
        self.base_click(page.event_kyb_suspended)

    # 点击Event-KYB-Active按钮（两标签共用）
    def page_click_manage_event_kyb_suspended_active(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_suspended_active))
        self.base_click(page.event_kyb_suspended_active)

    # 点击Event-KYB_Other标签
    def page_click_manage_event_kyb_other(self):
        log.info("[page_manage_kyb]:执行{}元素点击操作".format(page.event_kyb_other))
        self.base_click(page.event_kyb_other)

    # 组合方法---检测所有方法正常执行
    # ALL标签操作
    def page_manage_event_kyb_all(self):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyb()
        sleep(2)
        self.page_click_manage_event_kyb_all()
        sleep(2)
        self.page_click_manage_event_kyb_detail()
        sleep(2)
        self.page_click_manage_event_kyb_detail_directors_detail_one()
        sleep(2)
        self.page_click_manage_event_kyb_detail_directors_shareholders_detail_x()
        sleep(2)
        self.page_click_manage_event_kyb_detail_Shareholders_detail_one()
        sleep(2)
        self.page_click_manage_event_kyb_detail_directors_shareholders_detail_x()
        sleep(2)
        self.page_click_manage_event_kyb_detail_back_to_hone_page()
        sleep(2)

    # Pending标签操作
    def page_manage_event_kyb_pending(self):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyb()
        sleep(2)
        self.page_click_manage_event_kyb_all()
        sleep(2)
        self.page_click_manage_event_kyb_pending()
        sleep(2)
        self.page_click_manage_event_kyb_pending_reject()
        sleep(2)
        self.page_click_manage_event_kyb_cancel()
        sleep(2)
        self.page_click_manage_event_kyb_pending_approve()
        sleep(2)
        self.page_click_manage_event_kyb_confirm()
        sleep(2)

    # Fail标签操作
    def page_manage_event_kyb_fail(self,idname):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyb()
        sleep(2)
        self.page_click_manage_event_kyb_fail()
        sleep(2)
        self.page_input_manage_event_kyb_idname(idname)
        sleep(2)
        self.page_click_manage_event_kyb_search()
        sleep(2)
        self.page_click_manage_event_kyb_fail_approve()
        sleep(2)
        self.page_click_manage_event_kyb_cancel()
        sleep(2)

    # Verified标签操作
    def page_manage_event_kyb_verified(self, idname):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyb()
        sleep(2)
        self.page_click_manage_event_kyb_verified()
        sleep(2)
        self.page_input_manage_event_kyb_idname(idname)
        sleep(2)
        self.page_click_manage_event_kyb_search()
        sleep(2)
        self.page_click_manage_event_kyb_verified_suspend()
        sleep(2)


    # Suspended标签操作
    def page_manage_event_kyb_suspended(self, idname):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyb()
        sleep(2)
        self.page_click_manage_event_kyb_suspended()
        sleep(2)
        self.page_input_manage_event_kyb_idname(idname)
        sleep(2)
        self.page_click_manage_event_kyb_search()
        sleep(2)
        self.page_click_manage_event_kyb_suspended_active()
        sleep(2)

    # Other标签操作
    def page_manage_event_kyb_other(self,idname):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyb()
        sleep(2)
        self.page_click_manage_event_kyb_other()
        sleep(2)
        self.page_input_manage_event_kyb_idname(idname)
        sleep(2)
        self.page_click_manage_event_kyb_search()
        sleep(2)
        self.page_click_manage_event_kyb_detail()
        sleep(2)
        self.page_click_manage_event_kyb_detail_back()
        sleep(2)






















