from base.base_Page import *
from base.get_logger import *

# 获取log日志器
log = GetLogger().get_logger()

class PageAccounts(Base):
    def __init__(self,driver):
        super().__init__(driver)

    # 点击Accounts模块
    def page_click_accounts(self):
        log.info("[page_accounts]:执行{}元素点击操作".format(page.accounts))
        self.base_click(page.accounts)

    # 点击Manage withdraw whitelist address按钮
    def page_click_accounts_manage_address(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_manage_address))
        self.base_click(page.accounts_manage_address)

    # 点击USDC-Change address按钮
    def page_click_accounts_usdc_change(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_usdc_change))
        self.base_click(page.accounts_usdc_change)

    # 输入USDC/T-Destination Address值
    def page_input_accounts_destination_address(self,destination_address):
        log.info("[page_accounts]:对{}元素 输入地址{}操作".format(page.accounts_destination_address, destination_address))
        self.base_input(page.accounts_destination_address, destination_address)

    # 输入USDC/T-Comment值
    def page_input_accounts_comment(self,comment):
        log.info("[page_accounts]:对{}元素 输入备注{}操作".format(page.accounts_comment, comment))
        self.base_input(page.accounts_comment, comment)

    # 输入USDC/T-2FA值
    def page_input_accounts_fa(self,fa):
        log.info("[page_accounts]:对{}元素 输入验证码{}操作".format(page.accounts_fa, fa))
        self.base_input(page.accounts_fa, fa)

    # 点击Cancel按钮
    def page_click_accounts_cancel(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_cancel))
        self.base_click(page.accounts_cancel)

    # 点击Submit按钮
    def page_click_accounts_submit(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_submit))
        self.base_click(page.accounts_submit)

    # 点击USDC-Address-Copy按钮
    def page_click_accounts_usdc_copy(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_usdc_copy))
        self.base_click(page.accounts_usdc_copy)

    # 点击USDT-Change address按钮
    def page_click_accounts_usdt_change(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_usdt_change))
        self.base_click(page.accounts_usdt_change)

    # 点击USDT-Address-Copy按钮
    def page_click_accounts_usdt_copy(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_usdt_copy))
        self.base_click(page.accounts_usdt_copy)

    # 点击Crypto Wallet Status返回按钮
    def page_click_accounts_wallet_status(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_wallet_status))
        self.base_click(page.accounts_wallet_status)

    # 点击USDC-Withdraw按钮
    def page_click_accounts_usdc_withdraw(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_usdc_withdraw))
        self.base_click(page.accounts_usdc_withdraw)

    # 点击USDT-Withdraw按钮
    def page_click_accounts_usdt_withdraw(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_usdt_withdraw))
        self.base_click(page.accounts_usdt_withdraw)

    # 点击USDC-wallet-address按钮
    def page_click_accounts_usdc_address(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_usdc_address))
        self.base_click(page.accounts_usdc_address)

    # 点击USDT-wallet-address按钮
    def page_click_accounts_usdt_address(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_usdt_address))
        self.base_click(page.accounts_usdt_address)

    # 点击USDC/T-wallet_address_copy按钮
    def page_click_accounts_address_copy(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_address_copy))
        self.base_click(page.accounts_address_copy)

    # 点击USDC/T-wallet_address_Refresh按钮
    def page_click_accounts_address_refresh(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_address_refresh))
        self.base_click(page.accounts_address_refresh)

    # 点击USDC/T-Close按钮
    def page_click_accounts_wallet_address_close(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_wallet_address_close))
        self.base_click(page.accounts_wallet_address_close)

    # 输入Withdraw Amount值
    def page_input_accounts_withdraw_amount(self,withdraw_amount):
        log.info("[page_accounts]:对{}元素 输入提现金额{}操作".format(page.accounts_withdraw_amount, withdraw_amount))
        self.base_input(page.accounts_withdraw_amount, withdraw_amount)

    # 输入Withdraw Comment值
    def page_input_accounts_withdraw_comment(self,withdraw_comment):
        log.info("[page_accounts]:对{}元素 输入提现备注{}操作".format(page.accounts_withdraw_comment, withdraw_comment))
        self.base_input(page.accounts_withdraw_comment, withdraw_comment)

    # 输入Withdraw 2FA值
    def page_input_accounts_withdraw_otp(self,withdraw_otp):
        log.info("[page_accounts]:对{}元素 输入提现验证码{}操作".format(page.accounts_withdraw_otp, withdraw_otp))
        self.base_input(page.accounts_withdraw_otp, withdraw_otp)

    # 点击Start Transaction按钮
    def page_click_accounts_start_transaction(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_start_transaction))
        self.base_click(page.accounts_start_transaction)

    # 点击Withdraw Refresh按钮
    def page_click_accounts_withdraw_refresh(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_withdraw_refresh))
        self.base_click(page.accounts_withdraw_refresh)

    # 点击Withdraw Refresh按钮
    def page_click_accounts_detail(self):
        log.info("[page_accounts]:正在执行{}元素点击操作".format(page.accounts_detail))
        self.base_click(page.accounts_detail)

    # 组合业务方法 修改USDC钱包地址直接调用
    def page_accounts_update_usdc_address(self,destination_address,comment,fa):
        log.info("[page_accounts]:正在执行修改USDC钱包地址操作，地址：{}，备注：{}，验证码：{}".format(destination_address,comment,fa))
        self.page_click_accounts_manage_address()
        sleep(2)
        self.page_click_accounts_usdc_change()
        sleep(1)
        self.page_input_accounts_destination_address(destination_address)
        self.page_input_accounts_comment(comment)
        self.page_input_accounts_fa(fa)
        self.page_click_accounts_submit()

    # 组合业务方法 修改USDT钱包地址直接调用
    def page_accounts_update_usdt_address(self,destination_address,comment,fa):
        log.info(
            "[page_accounts]:正在执行修改USDT钱包地址操作，地址：{}，备注：{}，验证码：{}".format(destination_address,
                                                                                            comment, fa))
        self.page_click_accounts_manage_address()
        sleep(2)
        self.page_click_accounts_usdt_change()
        sleep(1)
        self.page_input_accounts_destination_address(destination_address)
        self.page_input_accounts_comment(comment)
        self.page_input_accounts_fa(fa)
        self.page_click_accounts_submit()
