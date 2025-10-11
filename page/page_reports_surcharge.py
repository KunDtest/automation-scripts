from base.base_Page import *

class PageReportsSurcharge(Base):
    # 点击Reports模块
    def page_click_reports(self):
        log.info("[page_reports_surcharge]:执行{}元素点击操作".format(page.reports))
        self.base_click(page.reports)

    # 点击Reports-Surcharge模块
    def page_click_reports_surcharge(self):
        log.info("[page_reports_surcharge]:执行{}元素点击操作".format(page.reports_surcharge))
        self.base_click(page.reports_surcharge)

    # 点击Type ID输入框
    def page_input_reports_surcharge_type_id(self,type_id):
        log.info('[page_reports_surcharge]:对{}元素 输入搜索值{}操作'.format(page.reports_surcharge_type_id, type_id))
        self.base_input(page.reports_surcharge_type_id, type_id)

    # 点击Status下拉框
    def page_click_reports_surcharge_status(self):
        log.info('[page_reports_surcharge]:正在对{}元素执行点击操作'.format(page.reports_surcharge_status))
        self.base_click(page.reports_surcharge_status)

    # 点击Status-Transfering方式
    def page_click_reports_surcharge_status_invoice(self):
        log.info('[page_reports_surcharge]:正在对{}元素执行点击操作'.format(
            page.reports_surcharge_status_invoice))
        self.base_click(page.reports_surcharge_status_invoice)

    # 点击Status-Done方式
    def page_click_reports_surcharge_status_withdraw(self):
        log.info('[page_reports_surcharge]:正在对{}元素执行点击操作'.format(
            page.reports_surcharge_status_withdraw))
        self.base_click(page.reports_surcharge_status_withdraw)

    # 点击Status-Error方式
    def page_click_reports_surcharge_status_trade(self):
        log.info('[page_reports_surcharge]:正在对{}元素执行点击操作'.format(
            page.reports_surcharge_status_trade))
        self.base_click(page.reports_surcharge_status_trade)

    # 点击Search按钮
    def page_click_reports_surcharge_search(self):
        log.info('[page_reports_surcharge]:正在对{}元素执行点击操作'.format(page.reports_surcharge_search))
        self.base_click(page.reports_surcharge_search)

    # 点击Reset按钮
    def page_click_reports_surcharge_reset(self):
        log.info('[page_reports_surcharge]:正在对{}元素执行点击操作'.format(page.reports_surcharge_reset))
        self.base_click(page.reports_surcharge_reset)

    # 点击Export as CSV File按钮
    def page_click_reports_surcharge_export_csv(self):
        log.info('[page_reports_surcharge]:正在对{}元素执行点击操作'.format(page.reports_surcharge_export_csv))
        self.base_click(page.reports_surcharge_export_csv)

    # 组合业务方法 针对已存在Trade记录查询直接调用
    def page_reports_surcharge_type_id_search(self,type_id):
        self.page_input_reports_surcharge_type_id(type_id)
        self.page_click_reports_surcharge_status()
        self.page_click_reports_surcharge_status_invoice()
        self.page_click_reports_surcharge_status_withdraw()
        self.page_click_reports_surcharge_status_trade()
        self.page_click_reports_surcharge_status_trade()
        self.page_click_reports_surcharge_search()



    # 组合业务方法 针对已查询Trade内容导出直接调用
    def page_reports_surcharge_type_id_export(self,type_id):
        self.page_reports_surcharge_type_id_search(type_id)
        sleep(5)
        self.page_click_reports_surcharge_export_csv()
        sleep(1)

