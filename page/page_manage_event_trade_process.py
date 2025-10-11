from base.base_Page import *
from base.get_logger import *

# # 获取log日志器
log = GetLogger().get_logger()

class PageManageTradeProcess(Base):
    def __init__(self,driver):
        super().__init__(driver)
        # 初始化跳转登录页面
        self.driver.get(page.URL1)

    # 点击Event模块
    def page_click_manage_event(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event))
        self.base_click(page.event)

    # 点击Event-Trade Process模块
    def page_click_manage_event_trade_process(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event_trade_process))
        self.base_click(page.event_trade_process)

     # 输入Search值
    def page_input_manage_event_trade_process_noidname(self,noidname):
        log.info("[page_manage_event]:对{}元素 输入noidname{}操作".format(page.event_trade_process_noidname, noidname))
        self.base_input(page.event_trade_process_noidname, noidname)


    # 点击Search按钮
    def page_click_manage_event_trade_process_search(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event_trade_process_search))
        self.base_click(page.event_trade_process_search)

    # 点击Event-Trade Process-ALL标签
    def page_click_manage_event_trade_process_all(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event_trade_process_all))
        self.base_click(page.event_trade_process_all)

    # 点击Event-Trade Process-ALL-InvoiceNO字段（三标签共用）
    def page_click_manage_event_trade_process_invoiceno(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event_trade_process_invoiceno))
        self.base_click(page.event_trade_process_invoiceno)

    # 点击Event-Trade Process-Pending processing标签
    def page_click_manage_event_trade_process_pending(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event_trade_process_pending))
        self.base_click(page.event_trade_process_pending)

    # 点击Event-Trade Process-Pending processing-confirm按钮
    def page_click_manage_event_trade_process_pending_confirm(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event_trade_process_pending_confirm))
        self.base_click(page.event_trade_process_pending_confirm)

    # 点击Event-Trade Process-Pending processing-confirm-Cancel按钮
    def page_click_manage_event_trade_process_pending_confirm_cancel(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event_trade_process_pending_confirm_cancel))
        self.base_click(page.event_trade_process_pending_confirm_cancel)

    # 点击Event-Trade Process-Pending processing-confirm-confirm按钮
    def page_click_manage_event_trade_process_pending_confirm_confirm(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event_trade_process_pending_confirm_confirm))
        self.base_click(page.event_trade_process_pending_confirm_confirm)

    # 点击Event-Trade Process-Processed标签
    def page_click_manage_event_trade_process_processed(self):
        log.info("[page_manage_event]:执行{}元素点击操作".format(page.event_trade_process_processed))
        self.base_click(page.event_trade_process_processed)


    # 业务组合
    def page_event_test(self,noidname):
        self.page_click_manage_event_trade_process_all()
        sleep(1)
        # self.page_click_manage_event()
        # self.page_click_manage_event_trade_process()
        # sleep(3)

        self.page_input_manage_event_trade_process_noidname(noidname)
        sleep(1)
        self.page_click_manage_event_trade_process_search()
        sleep(1)
        self.page_click_manage_event_trade_process_pending()
        sleep(1)
        self.page_click_manage_event_trade_process_pending_confirm()
        sleep(2)
        # self.page_click_manage_event_trade_process_pending_confirm_cancel()
        # sleep(1)
        self.page_click_manage_event_trade_process_pending_confirm_confirm()
        sleep(2)

        self.page_click_manage_event_trade_process_processed()
        sleep(1)
        self.page_click_manage_event_trade_process_all()
        sleep(3)
        self.page_click_manage_event_trade_process_invoiceno()
        sleep(1)


