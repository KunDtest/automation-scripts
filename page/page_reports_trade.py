from base.base_Page import *

class PageReportsTrade(Base):
    def __init__(self,driver):
        super().__init__(driver)

    # 点击Reports模块
    def page_click_reports(self):
        log.info("[page_home]:执行{}元素点击操作".format(page.reports))
        self.base_click(page.reports)

    # 点击Reports-Trade模块
    def page_click_reports_trade(self):
        log.info("[page_home]:执行{}元素点击操作".format(page.reports_trade))
        self.base_click(page.reports_trade)

    # 点击Trade ID输入框
    def page_input_reports_trade_id(self,trade_id):
        log.info('[page_reports_trade]:对{}元素 输入搜索值{}操作'.format(page.reports_trade_id, trade_id))
        self.base_input(page.reports_trade_id, trade_id)

    # 点击Status下拉框
    def page_click_reports_trade_status(self):
        log.info('[page_reports_trade]:正在对{}元素执行点击操作'.format(page.reports_trade_status))
        self.base_click(page.reports_trade_status)

    # 点击Status-Done方式
    def page_click_reports_trade_status_done(self):
        log.info('[page_reports_trade]:正在对{}元素执行点击操作'.format(page.reports_trade_status_done))
        self.base_click(page.reports_trade_status_done)

    # 点击Status-Pending方式
    def page_click_reports_trade_status_pending(self):
        log.info('[page_reports_trade]:正在对{}元素执行点击操作'.format(page.reports_trade_status_pending))
        self.base_click(page.reports_trade_status_pending)

    # 点击Search按钮
    def page_click_reports_trade_search(self):
        log.info('[page_reports_trade]:正在对{}元素执行点击操作'.format(page.reports_trade_search))
        self.base_click(page.reports_trade_search)

    # 点击Reset按钮
    def page_click_reports_trade_reset(self):
        log.info('[page_reports_trade]:正在对{}元素执行点击操作'.format(page.reports_trade_reset))
        self.base_click(page.reports_trade_reset)

    # 点击Export as CSV File按钮
    def page_click_reports_trade_export_csv(self):
        log.info('[page_reports_trade]:正在对{}元素执行点击操作'.format(page.reports_trade_export_csv))
        self.base_click(page.reports_trade_export_csv)

    # 组合业务方法 针对已存在Trade记录查询直接调用
    def page_reports_trade_id_search(self,trade_id):
        self.page_input_reports_trade_id(trade_id)
        sleep(2)
        self.page_click_reports_trade_status()
        sleep(1)
        self.page_click_reports_trade_status_pending()
        sleep(1)
        self.page_click_reports_trade_search()
        sleep(1)


    # 组合业务方法 针对已查询Trade内容导出直接调用
    def page_reports_trade_id_export(self,trade_id):
        self.page_input_reports_trade_id(trade_id)
        sleep(2)
        self.page_click_reports_trade_status()
        sleep(1)
        self.page_click_reports_trade_status_done()
        sleep(1)
        self.page_click_reports_trade_status_pending()
        sleep(1)
        self.page_click_reports_trade_status_done()
        sleep(1)
        self.page_click_reports_trade_search()
        sleep(1)
        self.page_click_reports_trade_export_csv()
        sleep(2)