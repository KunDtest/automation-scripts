from base.base_Page import *

class PageReportsWithdraw(Base):
    def __init__(self,driver):
        super().__init__(driver)

    # 点击Reports模块
    def page_click_reports(self):
        log.info("[page_reports_withdraw]:执行{}元素点击操作".format(page.reports))
        self.base_click(page.reports)

    # 点击Reports-Withdraw模块
    def page_click_reports_withdraw(self):
        log.info("[page_reports_withdraw]:执行{}元素点击操作".format(page.reports_withdraw))
        self.base_click(page.reports_withdraw)

    # 点击Withdraw ID输入框
    def page_input_reports_withdraw_id(self,withdraw_id):
        log.info('[page_reports_withdraw]:对{}元素 输入搜索值{}操作'.format(page.reports_withdraw_id, withdraw_id))
        self.base_input(page.reports_withdraw_id, withdraw_id)

    # 点击Status下拉框
    def page_click_reports_withdraw_status(self):
        log.info('[page_reports_withdraw]:正在对{}元素执行点击操作'.format(page.reports_withdraw_status))
        self.base_click(page.reports_withdraw_status)

    # 点击Status-Transfering方式
    def page_click_reports_withdraw_status_transfering(self):
        log.info('[page_reports_withdraw]:正在对{}元素执行点击操作'.format(
            page.reports_withdraw_status_transfering))
        self.base_click(page.reports_withdraw_status_transfering)

    # 点击Status-Done方式
    def page_click_reports_withdraw_status_done(self):
        log.info('[page_reports_withdraw]:正在对{}元素执行点击操作'.format(page.reports_withdraw_status_done))
        self.base_click(page.reports_withdraw_status_done)

    # 点击Status-Error方式
    def page_click_reports_withdraw_status_error(self):
        log.info('[page_reports_withdraw]:正在对{}元素执行点击操作'.format(page.reports_withdraw_status_error))
        self.base_click(page.reports_withdraw_status_error)

    # 点击Search按钮
    def page_click_reports_withdraw_search(self):
        log.info('[page_reports_withdraw]:正在对{}元素执行点击操作'.format(page.reports_withdraw_search))
        self.base_click(page.reports_withdraw_search)

    # 点击Reset按钮
    def page_click_reports_withdraw_reset(self):
        log.info('[page_reports_withdraw]:正在对{}元素执行点击操作'.format(page.reports_withdraw_reset))
        self.base_click(page.reports_withdraw_reset)

    # 点击Export as CSV File按钮
    def page_click_reports_withdraw_export_csv(self):
        log.info('[page_reports_withdraw]:正在对{}元素执行点击操作'.format(page.reports_withdraw_export_csv))
        self.base_click(page.reports_withdraw_export_csv)

    # 组合业务方法 针对已存在Trade记录查询直接调用
    def page_reports_withdraw_id_search(self,withdraw_id):
        self.page_input_reports_withdraw_id(withdraw_id)
        self.page_click_reports_withdraw_status()
        self.page_click_reports_withdraw_status_transfering()
        self.page_click_reports_withdraw_status_done()
        self.page_click_reports_withdraw_status_error()
        self.page_click_reports_withdraw_status_transfering()
        self.page_click_reports_withdraw_status_done()
        self.page_click_reports_withdraw_search()



    # 组合业务方法 针对已查询Trade内容导出直接调用
    def page_reports_withdraw_id_export(self,withdraw_id):
        self.page_input_reports_withdraw_id(withdraw_id)
        self.page_click_reports_withdraw_status()
        self.page_click_reports_withdraw_status_transfering()
        self.page_click_reports_withdraw_status_done()
        self.page_click_reports_withdraw_status_error()
        self.page_click_reports_withdraw_status_transfering()
        self.page_click_reports_withdraw_status_done()
        self.page_click_reports_withdraw_search()
        self.page_click_reports_withdraw_export_csv()

