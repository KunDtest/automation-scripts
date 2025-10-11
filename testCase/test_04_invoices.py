from base.get_driver import GetDriver
from page.page_login import PageLogin
from page.page_invoice import PageInvoice
from base.base_Page import *
from utils.read_get_type import Case
import pytest

# 获取log日志器
log = GetLogger().get_logger()

class TestInvoice():
    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageLogin(self.driver)
        self.login.page_login_otp_success(email='706952306@qq.com',pwd='DK3492947989dk#',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6,expectRes='Welcome,')

        yield
        self.driver.quit()

    # # 创建crypto草稿账单
    # def test001_invoice_crypto_draft(self,fixture_yield,reference=10001,description="测试自动化",quantity=5,price=240,notes="This is testing",expectRes='Draft'):
    #     PageInvoice(self.driver).page_invoice_crypto_draft(reference,description,quantity,price,notes,expectRes)

    # # 创建invoice_crypto_usdc_merchant
    # def test002_invoice_crypto_usdc_merchant_success(self,fixture_yield,reference=10002,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_crypto_usdc_merchant',body='测试invoicec创建',expectRes='Crypto'):
    #     PageInvoice(self.driver).page_invoice_crypto_usdc_merchant_success(reference,description,quantity,price,notes,title,body,expectRes)
    #
    # # 创建invoice_crypto_usdc_contact
    # def test003_invoice_crypto_usdc_contact_success(self,fixture_yield,reference=10003,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_crypto_usdc_contact',body='测试invoicec创建',expectRes='Crypto'):
    #     PageInvoice(self.driver).page_invoice_crypto_usdc_contact_success(reference,description,quantity,price,notes,title,body,expectRes)
    #
    # # 创建invoice_crypto_usdt_merchant
    # def test004_invoice_crypto_usdt_merchant_success(self,fixture_yield,reference=10004,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_crypto_usdt_merchant',body='测试invoicec创建',expectRes='Crypto'):
    #     PageInvoice(self.driver).page_invoice_crypto_usdt_merchant_success(reference,description,quantity,price,notes,title,body,expectRes)
    #
    # # 创建invoice_crypto_usdt_contact
    # def test005_invoice_crypto_usdt_contact_success(self,fixture_yield,reference=10005,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_crypto_usdt_contact',body='测试invoicec创建',expectRes='Crypto'):
    #     PageInvoice(self.driver).page_invoice_crypto_usdt_contact_success(reference,description,quantity,price,notes,title,body,expectRes)
    #
    # # 创建fiat草稿账单
    # def test006_invoice_fiat_draft(self,fixture_yield,reference=10006,description="测试自动化",quantity=5,price=240,notes="This is testing",expectRes='Draft'):
    #     PageInvoice(self.driver).page_invoice_fiat_draft(reference,description,quantity,price,notes,expectRes)
    #
    # # 创建invoice_fiat_bankone_merchant
    # def test007_invoice_fiat_bankone_merchant_success(self,fixture_yield,reference=10007,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_fiat_bankone_merchant',body='测试invoicec创建',expectRes='Fiat'):
    #     PageInvoice(self.driver).page_invoice_fiat_bankone_merchant_success(reference,description,quantity,price,notes,title,body,expectRes)
    #
    # # 创建invoice_fiat_bankone_contact
    # def test008_invoice_fiat_bankone_contact_success(self,fixture_yield,reference=10008,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_fiat_bankone_contact',body='测试invoicec创建',expectRes='Fiat'):
    #     PageInvoice(self.driver).page_invoice_fiat_bankone_contact_success(reference,description,quantity,price,notes,title,body,expectRes)
    #
    # # 创建invoice_fiat_banktwo_merchant
    # def test009_invoice_fiat_banktwo_merchant_success(self,fixture_yield,reference=10009,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_fiat_banktwo_merchant',body='测试invoicec创建',expectRes='Fiat'):
    #     PageInvoice(self.driver).page_invoice_fiat_banktwo_merchant_success(reference,description,quantity,price,notes,title,body,expectRes)
    #
    # # 创建invoice_fiat_banktwo_contact
    # def test010_invoice_fiat_banktwo_contact_success(self,fixture_yield,reference=10010,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_fiat_banktwo_contact',body='测试invoicec创建',expectRes='Fiat'):
    #     PageInvoice(self.driver).page_invoice_fiat_banktwo_contact_success(reference,description,quantity,price,notes,title,body,expectRes)
    #
    # # 创建invoice_fiat_bankthree_merchant
    # def test011_invoice_fiat_bankthree_merchant_success(self,fixture_yield,reference=10011,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_fiat_bankthree_merchant',body='测试invoicec创建',expectRes='Fiat'):
    #     PageInvoice(self.driver).page_invoice_fiat_bankthree_merchant_success(reference,description,quantity,price,notes,title,body,expectRes)
    #
    # # 创建invoice_fiat_bankthree_contact
    # def test012_invoice_fiat_bankthree_contact_success(self,fixture_yield,reference=10012,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_fiat_bankthree_contact',body='测试invoicec创建',expectRes='Fiat'):
    #     PageInvoice(self.driver).page_invoice_fiat_bankthree_contact_success(reference,description,quantity,price,notes,title,body,expectRes)
    #
    # # 查看已发送账单详情
    # def test013_invoice_success_detail(self,fixture_yield,reference=10013,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_crypto_usdc_merchant',body='测试invoicec创建',expectRes='Crypto'):
    #     PageInvoice(self.driver).page_invoice_crypto_usdc_merchant_success(reference,description,quantity,price,notes,title,body,expectRes)
    #     sleep(5)
    #     PageInvoice(self.driver).page_click_invoice_detail()
    #     sleep(3)
    #     PageInvoice(self.driver).page_click_invoice_back()
    #     sleep(1)
    #
    # # 预览已发送账单PDF详情
    # def test014_invoice_success_detail(self,fixture_yield,reference=10014,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_crypto_usdc_merchant',body='测试invoicec创建',expectRes='Crypto'):
    #     PageInvoice(self.driver).page_invoice_crypto_usdc_merchant_success(reference,description,quantity,price,notes,title,body,expectRes)
    #     sleep(5)
    #     PageInvoice(self.driver).page_click_invoice_detail()
    #     sleep(3)
    #     PageInvoice(self.driver).page_click_invoice_preview_pdf()
    #     sleep(2)
    #
    # # invoice详情页面重新发送Email
    # def test015_invoice_success_detail(self,fixture_yield,reference=10015,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_crypto_usdc_merchant',body='测试invoicec创建',expectRes='Crypto',title2="This is testing2",body2='This is testing2'):
    #     PageInvoice(self.driver).page_invoice_crypto_usdc_merchant_success(reference,description,quantity,price,notes,title,body,expectRes)
    #     sleep(5)
    #     PageInvoice(self.driver).page_click_invoice_detail()
    #     sleep(3)
    #     PageInvoice(self.driver).page_click_invoice_resend_email()
    #     sleep(1)
    #     PageInvoice(self.driver).page_input_invoice_title(title2)
    #     PageInvoice(self.driver).page_input_invoice_body(body2)
    #     PageInvoice(self.driver).page_click_invoice_send()
    #     sleep(3)
    #
    #
    # # 对已发送账单进行撤销
    # def test016_invoice_revoke(self,fixture_yield,reference=10016,description="测试自动化",quantity=5,price=240,notes="This is testing",title='创建invoice_crypto_usdc_merchant',body='测试invoicec创建',expectRes='Crypto',expectRes2='VOID'):
    #     PageInvoice(self.driver).page_invoice_crypto_usdc_merchant_success(reference,description,quantity,price,notes,title,body,expectRes)
    #     sleep(5)
    #     PageInvoice(self.driver).page_click_invoice_revoke()
    #     PageInvoice(self.driver).page_click_invoice_revoke_ok()
    #     sleep(3)
    #     actualRes = PageInvoice(self.driver).page_get_invoice_status_text()
    #     assert expectRes2 in actualRes
    #
    case_invoice = Case().read_get_json("merchant_data.json","Invoice")
    @pytest.mark.parametrize("noto,expectRes",case_invoice)
    # 对invoice进行查询
    def test017_invoice_search(self,fixture_yield,noto,expectRes):
        PageInvoice(self.driver).page_click_invoice()
        PageInvoice(self.driver).page_input_invoice_noto(noto)
        PageInvoice(self.driver).page_click_invoice_search()
        sleep(5)
        actualRes = PageInvoice(self.driver).page_get_invoice_no_text()
        assert expectRes in actualRes

if __name__ == "__main__":
    pytest.main()




