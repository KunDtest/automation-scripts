from base.get_driver import GetDriver
from page.page_login import PageLogin
from page.page_trade import PageTrade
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

        yield
        self.driver.quit()

    # 选择USDC币种提现
    def test001_trade_usdc_to_one(self,fixture_yield,FA=123456):
        PageTrade(self.driver).page_click_trade()
        sleep(5)
        PageTrade(self.driver).page_trade_usdc_to_one(FA)

    def test002_trade_usdc_to_two(self,fixture_yield,FA=123456):
        PageTrade(self.driver).page_click_trade()
        sleep(5)
        PageTrade(self.driver).page_trade_usdc_to_two(FA)

    def test003_trade_usdc_to_three(self,fixture_yield,FA=123456):
        PageTrade(self.driver).page_click_trade()
        sleep(5)
        PageTrade(self.driver).page_trade_usdc_to_three(FA)

    # 选择USDC币种提现
    def test004_trade_usdt_to_one(self,fixture_yield,FA=123456):
        PageTrade(self.driver).page_click_trade()
        sleep(5)
        PageTrade(self.driver).page_trade_usdt_to_one(FA)

    def test005_trade_usdt_to_two(self,fixture_yield,FA=123456):
        PageTrade(self.driver).page_click_trade()
        sleep(5)
        PageTrade(self.driver).page_trade_usdt_to_two(FA)

    def test006_trade_usdt_to_three(self,fixture_yield,FA=123456):
        PageTrade(self.driver).page_click_trade()
        sleep(5)
        PageTrade(self.driver).page_trade_usdt_to_three(FA)

    # 点击See More按钮查看更多
    def test007_trade_see_more(self,fixture_yield):
        PageTrade(self.driver).page_click_trade()
        sleep(5)
        PageTrade(self.driver).page_click_trade_see_more()
        sleep(2)

    # 查看USDC(ERC20)钱包
    def test008_trade_wallet_usdc(self,fixture_yield):
        PageTrade(self.driver).page_click_trade()
        PageTrade(self.driver).page_click_trade_wallet_usdc()
        PageTrade(self.driver).page_click_trade_close()

    def test009_trade_wallet_usdt(self,fixture_yield):
        PageTrade(self.driver).page_click_trade()
        PageTrade(self.driver).page_click_trade_wallet_usdt()
        PageTrade(self.driver).page_click_trade_close()

    # 检查钱包复制功能
    def test010_trade_wallet_usdc(self, fixture_yield):
        PageTrade(self.driver).page_click_trade()
        PageTrade(self.driver).page_click_trade_wallet_usdc()
        sleep(10)
        PageTrade(self.driver).page_click_trade_wallet_copy()
        PageTrade(self.driver).page_click_trade_close()


if __name__ == '__main__':
    pytest.main()