from base.base_Page import *

class PageManageKyt(Base):
    def __init__(self,driver):
        super().__init__(driver)
        # 初始化跳转登录页面
        self.driver.get(page.URL1)

    # 点击Event模块
    def page_click_manage_event(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event))
        self.base_click(page.event)

    # 点击Event-KYT模块
    def page_click_manage_event_kyt(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt))
        self.base_click(page.event_kyt)

     # 输入Event-KYT-Search值
    def page_input_manage_event_kyt_noid(self,noid):
        log.info("[page_manage_kyt]:对{}元素 输入noname{}操作".format(page.event_kyt_noid, noid))
        self.base_input(page.event_kyt_noid, noid)


    # 点击Event-KYT-Search按钮
    def page_click_manage_event_kyt_search(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_search))
        self.base_click(page.event_kyt_search)

    # 点击Event-KYT-ALL标签
    def page_click_manage_event_kyt_all(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_all))
        self.base_click(page.event_kyt_all)

    # 点击Event-KYT-InvoiceNO字段（四标签共用）
    def page_click_manage_event_kyt_invoiceno(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_invoiceno))
        self.base_click(page.event_kyt_invoiceno)

    # 点击Event-KYT-Detail字段（四标签共用）
    def page_click_manage_event_kyt_detail(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_detail))
        self.base_click(page.event_kyt_detail)

    # 点击Event-KYT-Detail页面Close按钮（四标签共用）
    def page_click_manage_event_kyt_detail_close(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_detail_close))
        self.base_click(page.event_kyt_detail_close)

    # 点击Event-KYT-Detail页面X按钮（四标签共用）
    def page_click_manage_event_kyt_detail_x(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_detail_x))
        self.base_click(page.event_kyt_detail_x)

    # 点击Event-KYT-Handle下拉框（两标签共用）
    def page_click_manage_event_kyt_handle(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_handle))
        self.base_click(page.event_kyt_handle)

    # 点击Event-KYT-Handle-Accepted下拉框（两标签共用）
    def page_click_manage_event_kyt_handle_accepted(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_handle_accepted))
        self.base_click(page.event_kyt_handle_accepted)

    # 点击Event-KYT-Handle-Close下拉框（两标签共用）
    def page_click_manage_event_kyt_handle_close(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_handle_close))
        self.base_click(page.event_kyt_handle_close)

    # 点击Event-KYT-Cancel按钮（两标签共用ALL/Pending）
    def page_click_manage_event_kyt_cancel(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_cancel))
        self.base_click(page.event_kyt_cancel)

    # 点击Event-KYT-Confirm按钮（两标签共用ALL/Pending）
    def page_click_manage_event_kyt_confirm(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_confirm))
        self.base_click(page.event_kyt_confirm)

    # 点击Event-KYT-Pending标签
    def page_click_manage_event_kyt_pending(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_pending))
        self.base_click(page.event_kyt_pending)

    # 点击Event-KYT_Accepted标签
    def page_click_manage_event_kyt_accepted(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_accepted))
        self.base_click(page.event_kyt_accepted)

    # 点击Event-KYT_Closed标签
    def page_click_manage_event_kyt_closed(self):
        log.info("[page_manage_kyt]:执行{}元素点击操作".format(page.event_kyt_closed))
        self.base_click(page.event_kyt_closed)

# 业务组合
    def page_manage_kyt_test_all(self,noid):
        self.page_click_manage_event()
        sleep(2)
        self.page_click_manage_event_kyt()
        sleep(2)
        self.page_click_manage_event_kyt_closed()
        sleep(2)
        self.page_click_manage_event_kyt_pending()
        sleep(2)
        self.page_click_manage_event_kyt_accepted()
        sleep(2)
        self.page_click_manage_event_kyt_detail()
        sleep(2)
        self.page_click_manage_event_kyt_detail_close()
        sleep(2)
        self.page_click_manage_event_kyt_all()
        sleep(2)
        self.page_click_manage_event_kyt_detail()
        sleep(2)
        self.page_click_manage_event_kyt_detail_x()
        sleep(2)
        self.page_input_manage_event_kyt_noid(noid)
        sleep(2)
        self.page_click_manage_event_kyt_search()
        sleep(2)
        self.page_click_manage_event_kyt_handle()
        sleep(2)
        self.page_click_manage_event_kyt_handle_close()
        sleep(2)
        self.page_click_manage_event_kyt_cancel()
        sleep(2)
        self.page_click_manage_event_kyt_handle()
        sleep(2)
        self.page_click_manage_event_kyt_handle_accepted()
        sleep(2)
        self.page_click_manage_event_kyt_confirm()
        sleep(1)
        self.page_click_manage_event_kyt_invoiceno()
        sleep(2)








