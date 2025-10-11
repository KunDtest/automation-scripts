from base.base_Page import *

class PageReportsInvoice(Base):
    def __init__(self,driver):
        super().__init__(driver)

    # 点击Reports模块
    def page_click_reports(self):
        log.info("[page_home]:执行{}元素点击操作".format(page.reports))
        self.base_click(page.reports)

    # 点击Reports-Invoice模块
    def page_click_reports_invoice(self):
        log.info("[page_home]:执行{}元素点击操作".format(page.reports_invoice))
        self.base_click(page.reports_invoice)

    # 点击invoice No/To输入框
    def page_input_reports_invoice_noto(self,invoice_noto):
        log.info('[page_reports_invoice]:对{}元素 输入搜索值{}操作'.format(page.reports_invoice_noto, invoice_noto))
        self.base_input(page.reports_invoice_noto, invoice_noto)

    # 点击Settlement Method下拉框
    def page_click_reports_invoice_method(self):
        log.info('[page_reports_invoice]:正在对{}元素执行点击操作'.format(page.reports_invoice_method))
        self.base_click(page.reports_invoice_method)

    # 点击Settlement Method-Crypto方式
    def page_click_reports_invoice_method_crypto(self):
        log.info('[page_reports_invoice]:正在对{}元素执行点击操作'.format(page.reports_invoice_method_crypto))
        self.base_click(page.reports_invoice_method_crypto)

    # 点击Settlement Method-FIAT方式
    def page_click_reports_invoice_method_fiat(self):
        log.info('[page_reports_invoice]:正在对{}元素执行点击操作'.format(page.reports_invoice_method_fiat))
        self.base_click(page.reports_invoice_method_fiat)

    # 点击Status下拉框
    def page_click_reports_invoice_status(self):
        log.info('[page_reports_invoice]:正在对{}元素执行点击操作'.format(page.reports_invoice_status))
        self.base_click(page.reports_invoice_status)

    # 点击Status-Complete方式
    def page_click_reports_invoice_status_complete(self):
        log.info('[page_reports_invoice]:正在对{}元素执行点击操作'.format(page.reports_invoice_status_complete))
        self.base_click(page.reports_invoice_status_complete)

    # 点击Status-Fail方式
    def page_click_reports_invoice_status_fail(self):
        log.info('[page_reports_invoice]:正在对{}元素执行点击操作'.format(page.reports_invoice_status_fail))
        self.base_click(page.reports_invoice_status_fail)

    # 点击Search按钮
    def page_click_reports_invoice_search(self):
        log.info('[page_reports_invoice]:正在对{}元素执行点击操作'.format(page.reports_invoice_search))
        self.base_click(page.reports_invoice_search)

    # 点击Reset按钮
    def page_click_reports_invoice_reset(self):
        log.info('[page_reports_invoice]:正在对{}元素执行点击操作'.format(page.reports_invoice_reset))
        self.base_click(page.reports_invoice_reset)

    # 点击Export as CSV File按钮
    def page_click_reports_invoice_export_csv(self):
        log.info('[page_reports_invoice]:正在对{}元素执行点击操作'.format(page.reports_invoice_export_csv))
        self.base_click(page.reports_invoice_export_csv)

    # 组合业务方法 针对已存在记录查询直接调用
    def page_reports_invoice_note_search(self,invoice_note):
        self.page_input_reports_invoice_noto(invoice_note)
        sleep(2)
        self.page_click_reports_invoice_method()
        sleep(1)
        self.page_click_reports_invoice_method_crypto()
        sleep(1)
        self.page_click_reports_invoice_status()
        sleep(1)
        self.page_click_reports_invoice_status_fail()
        sleep(1)
        self.page_click_reports_invoice_search()
        sleep(1)


    # 组合业务方法 针对已查询内容导出直接调用
    def page_reports_invoice_note_export(self, invoice_note):
        self.page_input_reports_invoice_noto(invoice_note)
        sleep(2)
        self.page_click_reports_invoice_method()
        sleep(1)
        self.page_click_reports_invoice_method_crypto()
        sleep(1)
        self.page_click_reports_invoice_status()
        sleep(1)
        self.page_click_reports_invoice_status_fail()
        sleep(1)
        self.page_click_reports_invoice_search()
        sleep(1)
        self.page_click_reports_invoice_export_csv()
        sleep(2)




