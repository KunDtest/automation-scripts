from base.base_Page import Base
from base.base_Page import GetLogger
from time import sleep
import page

# 获取log日志器
log = GetLogger().get_logger()

class PageTrade(Base):
    def __init__(self,driver):
        super().__init__(driver)

    # 点击Trade模块
    def page_click_trade(self):
        log.info("[page_trade]:执行{}元素点击操作".format(page.trade))
        self.base_click(page.trade)

    # 点击Select_Crypto下拉框
    def page_click_trade_select_crypto(self):
        log.info("[page_trade]：执行{}元素点击操作".format(page.trade_select_crypto))
        self.base_click(page.trade_select_crypto)

    # 点击Select_Crypto_Usdc下拉框
    def page_click_trade_select_usdc(self):
        log.info("[page_trade]：执行{}元素点击操作".format(page.trade_select_usdc))
        self.base_click(page.trade_select_usdc)
        
    # 点击Select_Crypto_Usdt下拉框
    def page_click_trade_select_usdt(self):
        log.info("[page_trade]: 执行{}元素点击操作".format(page.trade_select_usdt))
        self.base_click(page.trade_select_usdt)
        
    # 输入2FA值
    def page_input_trade_fa(self,FA):
        log.info("[page_trade]:正在给{}元素输入内容".format(page.trade_2fa, FA))
        self.base_input(page.trade_2fa, FA)

    # 点击To下拉框
    def page_click_trade_to(self):
        log.info("[page_trade]：执行{}元素点击操作".format(page.trade_to))
        self.base_click(page.trade_to)
    
    # 点击第一个法定账号
    def page_click_trade_to_one(self):
        log.info("[page_trade]: 执行{}元素点击操作".format(page.trade_to_one))
        self.base_click(page.trade_to_one)
    
    # 点击第二个法定账号
    def page_click_trade_to_two(self):
        log.info("[page_trade]: 执行{}元素点击操作".format(page.trade_to_two))
        self.base_click(page.trade_to_two)

    # 点击第三个法定账号
    def page_click_trade_to_three(self):
        log.info("[page_trade]: 执行{}元素点击操作".format(page.trade_to_three))
        self.base_click(page.trade_to_three)

    # 点击Trade按钮
    def page_click_trade_trade(self):
        log.info("[page_trade]: 执行{}元素点击操作".format(page.trade_trade))
        self.base_click(page.trade_trade)

    # 点击See More按钮
    def page_click_trade_see_more(self):
        log.info("[page_trade]: 执行{}元素点击操作".format(page.trade_see_more))
        self.base_click(page.trade_see_more)

    # 点击钱包USDC(ERC20)
    def page_click_trade_wallet_usdc(self):
        log.info("[page_trade]: 执行{}元素点击操作".format(page.trade_wallet_usdc))
        self.base_click(page.trade_wallet_usdc)

    # 点击钱包USDT(ERC20)
    def page_click_trade_wallet_usdt(self):
        log.info("[page_trade]: 执行{}元素点击操作".format(page.trade_wallet_usdt))
        self.base_click(page.trade_wallet_usdt)

    # 复制第一个钱包地址
    def page_click_trade_wallet_copy(self):
        log.info("[page_trade]: 执行{}元素点击操作".format(page.trade_wallet_copy))
        self.base_click(page.trade_wallet_copy)

    # 点击close按钮
    def page_click_trade_close(self):
        log.info("[page_trade]: 执行{}元素点击操作".format(page.trade_close))
        self.base_click(page.trade_close)

    # 组合业务方法 USDC提现直接调用
    def page_trade_usdc_to_one(self,FA):
        log.info("[page_trade]：正在执行创建usdc提现操作，2FA：{}".format(FA))
        self.page_click_trade_select_crypto()
        sleep(2)
        self.page_click_trade_select_usdc()
        sleep(5)
        self.page_input_trade_fa(FA)
        self.page_click_trade_to()
        self.page_click_trade_to_one()
        self.page_click_trade_trade()
        sleep(2)

    def page_trade_usdc_to_two(self,FA):
        log.info("[page_trade]：正在执行创建usdc提现操作，2FA：{}".format(FA))
        self.page_click_trade_select_crypto()
        sleep(2)
        self.page_click_trade_select_usdc()
        sleep(5)
        self.page_input_trade_fa(FA)
        self.page_click_trade_to()
        self.page_click_trade_to_two()
        self.page_click_trade_trade()
        sleep(2)

    def page_trade_usdc_to_three(self,FA):
        log.info("[page_trade]：正在执行创建usdc提现操作，2FA：{}".format(FA))
        self.page_click_trade_select_crypto()
        sleep(2)
        self.page_click_trade_select_usdc()
        sleep(5)
        self.page_input_trade_fa(FA)
        self.page_click_trade_to()
        self.page_click_trade_to_three()
        self.page_click_trade_trade()
        sleep(2)

    def page_trade_usdt_to_one(self,FA):
        log.info("[page_trade]：正在执行创建usdc提现操作，2FA：{}".format(FA))
        self.page_click_trade_select_crypto()
        sleep(2)
        self.page_click_trade_select_usdt()
        sleep(5)
        self.page_input_trade_fa(FA)
        self.page_click_trade_to()
        self.page_click_trade_to_one()
        self.page_click_trade_trade()
        sleep(2)

    def page_trade_usdt_to_two(self,FA):
        log.info("[page_trade]：正在执行创建usdc提现操作，2FA：{}".format(FA))
        self.page_click_trade_select_crypto()
        sleep(2)
        self.page_click_trade_select_usdt()
        sleep(5)
        self.page_input_trade_fa(FA)
        self.page_click_trade_to()
        self.page_click_trade_to_two()
        self.page_click_trade_trade()
        sleep(2)

    def page_trade_usdt_to_three(self,FA):
        log.info("[page_trade]：正在执行创建usdc提现操作，2FA：{}".format(FA))
        self.page_click_trade_select_crypto()
        sleep(1)
        self.page_click_trade_select_usdt()
        sleep(5)
        self.page_input_trade_fa(FA)
        self.page_click_trade_to()
        self.page_click_trade_to_three()
        self.page_click_trade_trade()
        sleep(2)




