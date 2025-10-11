from base.get_driver import GetDriver
from page.page_login import PageLogin
from page.page_accounts import PageAccounts
from base.base_Page import *
from time import sleep
import pytest

# 获取log日志器
log = GetLogger().get_logger()

class TestTrade():
    @pytest.fixture()
    def fixture_yield(self):
        self.driver = GetDriver().get_driver()
        self.login = PageLogin(self.driver)
        self.login.page_login_otp_success(email='706952306@qq.com',pwd='DK3492947989dk#',otp1=1,otp2=2,otp3=3,otp4=4,otp5=5,otp6=6,expectRes='Welcome,')

        sleep(2)
        PageAccounts(self.driver).page_click_accounts()
        sleep(5)

        yield
        self.driver.quit()

    # 修改USDC钱包地址
    def test001_accounts_update_usdc_address(self, fixture_yield,destination_address=12345678,comment='test',fa=222222):
        PageAccounts(self.driver).page_accounts_update_usdc_address(destination_address,comment,fa)

    # 修改USDT钱包地址
    def test002_accounts_update_usdt_address(self, fixture_yield,destination_address=12345678, comment='test', fa=222222):
        PageAccounts(self.driver).page_accounts_update_usdc_address(destination_address,comment,fa)

    # 取消修改USDC钱包地址
    def test003_accounts_cancel_usdc_address(self, fixture_yield, destination_address=12345678, comment='test',fa=222222):
        PageAccounts(self.driver).page_accounts_update_usdc_address(destination_address, comment,fa)
        PageAccounts(self.driver).page_click_accounts_cancel()

    # 修改USDT钱包地址
    def test004_accounts_cancel_usdt_address(self, fixture_yield, destination_address=12345678, comment='test', fa=222222):
        PageAccounts(self.driver).page_accounts_update_usdc_address(destination_address, comment, fa)
        PageAccounts(self.driver).page_click_accounts_cancel()

    # 复制USDC钱包地址,且返回Accounts首页
    def test005_accounts_copy_usdc_address(self, fixture_yield):
        PageAccounts(self.driver).page_click_accounts_manage_address()
        sleep(2)
        PageAccounts(self.driver).page_click_accounts_usdc_copy()
        sleep(2)
        PageAccounts(self.driver).page_click_accounts_wallet_status()

    # 复制USDT钱包地址，且返回Accounts首页
    def test006_accounts_copy_usdt_address(self, fixture_yield):
        PageAccounts(self.driver).page_click_accounts_manage_address()
        sleep(2)
        PageAccounts(self.driver).page_click_accounts_usdt_copy()
        PageAccounts(self.driver).page_click_accounts_wallet_status()

    # 在usdc钱包地址页面进行复制、刷新、关闭操作
    def test007_accounts_copy_usdc_address(self, fixture_yield):
        sleep(5)
        PageAccounts(self.driver).page_click_accounts_usdc_address()
        sleep(10)
        PageAccounts(self.driver).page_click_accounts_address_copy()
        sleep(2)
        PageAccounts(self.driver).page_click_accounts_address_refresh()
        sleep(2)
        PageAccounts(self.driver).page_click_accounts_wallet_address_close()

    # 在usdt钱包地址页面进行复制、刷新、关闭操作
    def test008_accounts_copy_usdc_address(self, fixture_yield):
        sleep(5)
        PageAccounts(self.driver).page_click_accounts_usdt_address()
        sleep(10)
        PageAccounts(self.driver).page_click_accounts_address_copy()
        sleep(2)
        PageAccounts(self.driver).page_click_accounts_address_refresh()
        sleep(2)
        PageAccounts(self.driver).page_click_accounts_wallet_address_close()

    # 在usdt币种进行提现操作
    def test009_accounts_usdc_withdraw(self, fixture_yield,withdraw_amount=1000,withdraw_comment='testing',withdraw_otp=333333):
        PageAccounts(self.driver).page_click_accounts_usdc_withdraw()
        sleep(10)
        PageAccounts(self.driver).page_input_accounts_withdraw_amount(withdraw_amount)
        PageAccounts(self.driver).page_input_accounts_withdraw_comment(withdraw_comment)
        PageAccounts(self.driver).page_input_accounts_withdraw_otp(withdraw_otp)
        PageAccounts(self.driver).page_click_accounts_withdraw_refresh()
        sleep(1)
        PageAccounts(self.driver).page_click_accounts_start_transaction()
        sleep(2)

    # 点击Detail查看详情
    def test010_accounts_detail(self, fixture_yield):
        PageAccounts(self.driver).page_click_accounts_detail()

if __name__ == '__main__':
    pytest.main()