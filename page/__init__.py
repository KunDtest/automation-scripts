from page import page_manage_login,page_home,page_invoice
from selenium.webdriver.common.by import By

""" 以下为项目服务器地址 """
# URL = "https://w3p-web.vercel.app/account/login"
URL = "https://w3p-web-dev.zhiandev.com"

URL1 = "https://w3p-admin-dev.zhiandev.com"


# """ 以下为登录模块涉及元素 配置信息"""
# 注册按钮
register = By.XPATH,'//*[@id="__next"]/div/div/main/h5/a'

# 注册邮箱
register_email = By.XPATH,'//*[@id="email"]'

# 注册密码
register_pwd = By.XPATH,'//*[@id="password"]'

# 注册密码显隐按钮
register_pwd_eye = By.XPATH,'//*[@id="__next"]/div/div/main/div/div/form/div[2]/div/div/div/div/span/span'

# 二次密码确认
register_confirm_pwd = By.XPATH,'//*[@id="confirmPassword"]'

# 二次密码确认显隐按钮
register_confirm_pwd_eye = By.XPATH,'//*[@id="__next"]/div/div/main/div/div/form/div[3]/div/div/div/div/span/span'

# 勾选框
register_check_box = By.XPATH,'//*[@id="__next"]/div/div/main/div/div/form/div[4]/div/div/div/div/label/span[1]'

# Privacy Policy协议
register_privacy_policy = By.XPATH,'//*[@id="__next"]/div/div/main/div/div/form/div[4]/div[1]/div/div[1]/div/label/span[2]/a[1]'

# Privacy Consent协议
register_privacy_consent = By.XPATH,'//*[@id="__next"]/div/div/main/div/div/form/div[4]/div[1]/div/div[1]/div/label/span[2]/a[2]'

# Terms and Conditions协议
register_terms_conditions = By.XPATH,'//*[@id="__next"]/div/div/main/div/div/form/div[4]/div[1]/div/div[1]/div/label/span[2]/a[3]'

# Financial Services Guide协议
register_financial_services_guide = By.XPATH,'//*[@id="__next"]/div/div/main/div/div/form/div[4]/div[1]/div/div[1]/div/label/span[2]/a[4]'

# Create按钮
register_create = By.XPATH,'//*[@id="__next"]/div/div/main/div/div/form/div[5]/div/div/div'

# 邮箱为空信息提示
register_email_empty_info = By.XPATH,'//*[@id="email_help"]/div'

# 密码为空信息提示
register_pwd_empty_info = By.XPATH,'//*[@id="password_help"]/div'

# 密码二次确认为空信息提示
register_confirm_pwd_empty_info = By.XPATH,'//*[@id="confirmPassword_help"]/div'

# 勾选框提示语
register_check_box_info = By.XPATH,'//*[@id="agreement_help"]/div'

# 错误提示框信息
register_err_info = By.XPATH,'/html/body/div[2]/div/div/div/div/span[2]'

# 邮件发送成功信息提示
register_send_email_success = By.XPATH,'//*[@id="__next"]/div/div/main/div/div/div/h1'



# """ 以下为登录模块涉及元素 配置信息"""
# 邮箱地址
login_email = By.ID,"email"
# 密码
login_pwd = By.ID,"password"
# signIn按钮
login_sign_in = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > form > div:nth-child(4) > div > div > div > div > button"
# 6位验证码
login_otp1 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(1)"
login_otp2 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(2)"
login_otp3 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(3)"
login_otp4 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(4)"
login_otp5 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(5)"
login_otp6 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(6)"
# 邮箱为空信息提示
login_email_empty_info = By.XPATH,'//*[@id="email_help"]/div'
# 密码为空信息提示
login_pwd_empty_info = By.XPATH,'//*[@id="password_help"]/div'
# 错误提示框信息
login_err_info = By.XPATH,'/html/body/div[2]/div/div/div/div/span[2]'
# 验证码页面信息
login_otp_info = By.XPATH,'//*[@id="__next"]/div/div/main/div/div/div/h1'
# 登录成功信息提示
login_success_link = By.XPATH,'/html/body/div/div/div/main/div/div[1]/div/div/div/div/div/span'



# """ 以下为Home模块涉及元素 配置信息"""
# New Invoice按钮
home_new_invoice = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div/div/button/span'

# Add Bank Account按钮
home_add_bank_account = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div/div/div[2]/button/span'

# Add Contact按钮
home_add_contact = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[2]/div[1]/div/div[2]/button/span'



# """ 以下为Invoice模块涉及元素 配置信息"""
# 点击Invoice模块
# invoice = By.XPATH,"#__next > div > div > main > div > div.flex.items-center.gap-4.mb-6 > button > span"
invoice = By.XPATH,'//*[@id="__next"]/div/div/header/ul/li[2]/span'

# Invoice_noto搜索输入框
invoice_noto = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/span/span/input'

# Invoice模块search按钮
invoice_search = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/span/span/span/button'

# Now Invoice按钮
invoice_new_invoice = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/button/span'

# 选择联系人输入框
invoice_contact_to = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/form/div[1]/div[1]/div/div[2]/div/div/div/input'

# 点击所选联系人
invoice_select_contact = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div/div[2]/div/div/div/div/div/table/tbody/tr[11]/td[3]'

# Reference值
invoice_reference = By.XPATH,"/html/body/div[1]/div/div/main/div/div[2]/div/form/div[1]/div[3]/div/div[2]/div/div/input"

# Item值描述
invoice_item_description= By.XPATH,'//*[@id="items"]/div/div[2]/table/tbody/tr[2]/td[2]/div/div/div/span/div/div/span/input'

# 商品数量
invoice_quantity = By.XPATH,'//*[@id="items"]/div/div[2]/table/tbody/tr[2]/td[3]/div/div/div/span/div/div/div/div[2]/input'

# 商品单价
invoice_price = By.XPATH,'//*[@id="items"]/div/div[2]/table/tbody/tr[2]/td[4]/div/div/div/span/div/div/div/div/div[2]/input'

# 选择GST_No_Tax
invoice_no_tax = By.XPATH,'//*[@id="items"]/div/div[2]/table/tbody/tr[2]/td[5]/div/div/div/div/div/div/div/span[2]'

# New Item按钮
invoice_new_item = By.XPATH,"/html/body/div[1]/div/div/main/div/div[2]/div/form/div[2]/div/div/div/div/div/button"

# Notes信息
invoice_notes = By.XPATH,'//*[@id="notes"]'

# 点击Settlement Method-Crypto
invoice_crypto = By.XPATH,'//*[@id="settlementMethod"]/label[1]/span[2]'

# 点击Settlement Method-FIAT
invoice_fiat = By.XPATH,'//*[@id="settlementMethod"]/label[2]/span[2]'

# Currency选择框
invoice_currency = By.CSS_SELECTOR,'#currency'

# Currency-USDC(ERC20)
invoice_currency_usdc = By.XPATH,'//div[@title="USDC(ERC20)"]'
# Currency-USDT(ERC20)
invoice_currency_usdt = By.XPATH,'//div[@title="USDT(ERC20)"]'

# Payer of Transaction fee选择框
invoice_pay_fee = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/form/div[3]/div[1]/div[2]/div[3]/div/div[2]/div/div/div/div/span[2]'

# Payer of Transaction fee-Merchant
invoice_payer_merchant = By.XPATH,'//div[@title="Merchant"]'

# Payer of Transaction fee-Contact
invoice_payer_contact = By.XPATH,'//div[@title="Contact"]'

# Bank Account选择框
invoice_bank_account = By.XPATH,'//*[@id="bankAccountId"]'

# Bank_One
invoice_bank_one = By.XPATH,'/html/body/div[4]/div/div/div[2]/div/div/div/div[1]/div'

# Bank_Two
invoice_bank_two = By.XPATH, '/html/body/div[4]/div/div/div[2]/div/div/div/div[2]/div'

# Bank_Three
invoice_bank_three = By.XPATH, '/html/body/div[4]/div/div/div[2]/div/div/div/div[3]/div'

# Save&Close按钮
invoice_save_close = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/button[1]/span'

# 点击Create&Email按钮
invoice_create_email = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/button[2]'

# Title标签
invoice_title = By.XPATH,'//*[@id="sub"]'

# Body正文
invoice_body = By.XPATH,'//*[@id="msg"]'

# 取消cancel按钮
invoice_cancel = By.XPATH,'//div/div[2]/div/div[2]/div[2]/button[1]/span'

# 发送send按钮
invoice_send = By.XPATH,'//div/div[2]/div/div[2]/div[2]/button[2]/span'

# 点击关闭X按钮
invoice_close_x = By.XPATH,'//div/div[2]/div/div[2]/button/span'

# 非完成类详情（Detail）按钮 (Unpaid/Paratially paid)
invoice_detail = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[12]/div/div[1]/span'

# 撤销按钮
invoice_revoke = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[12]/div/div[2]/span'

# 撤销-OK按钮
invoice_revoke_ok = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div/div/div[2]/button[2]/span'

# 撤销-Cancel按钮
invoice_revoke_cancel = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div/div/div[2]/button[1]/span'

# Back按钮
invoice_back = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/button[1]'

# Preview PDF按钮
invoice_preview_pdf = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/button[2]'

# Resend Email按钮
invoice_resend_email = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/button[3]'

# 联系人为空提示信息
invoice_to_empty_info = By.XPATH,'//*[@id="toContactId_help"]/div'

# Issue Date错误提示信息
invoice_issue_date_error_info = By.XPATH,'//*[@id="issueDate_help"]/div'

# Due Date错误提示信息
invoice_due_date_error_info = By.XPATH,'//*[@id="dueDate_help"]/div'

# Description为空提示信息
invoice_description_empty_info = By.XPATH,'//*[@id="items_0_description_help"]/div'

# Quantity为空提示信息
invoice_quantity_empty_info = By.XPATH,'//*[@id="items_0_quantity_help"]/div'

# Price为空提示信息
invoice_price_empty_info = By.XPATH,'//*[@id="items_0_price_help"]/div'

# Bank Account为空提示信息
invoice_bank_account_empty_info = By.XPATH,'//*[@id="bankAccountId_help"]/div'

# Currency为空提示信息
invoice_currency_empty_info = By.XPATH,'//*[@id="currency_help"]/div'

# Settlement Method文本信息
invoice_settlement_method = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[3]'

# Invoice_Status文本信息
invoice_status = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[9]'

# Invoice No断言字段文本信息
invoice_no_info = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[1]'

# Invoice No Data断言字段文本信息
invoice_nodata_info = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td/div/div/div[2]'

# """ 以下为Trade模块涉及元素 配置信息"""
# 点击Trade模块
trade = By.XPATH, '//*[@id="__next"]/div/div/header/ul/li[3]/span'

# 选择Select_Crypto下拉框
trade_select_crypto = By.XPATH,'//*[@id="rc_select_0"]'

# 选择USDC币种
trade_select_usdc = By.XPATH,'/html/body/div[2]/div/div/div[2]/div/div/div/div[1]/div'

# 选择USDC币种
trade_select_usdt = By.XPATH,'/html/body/div[2]/div/div/div[2]/div/div/div/div[2]/div'

# 选择2FA输入框
trade_2fa = By.XPATH,'//*[@id="2fa"]'

# 选择To下拉框
trade_to = By.XPATH,'//*[@id="bankId"]'

# 选择第一个法定账号
trade_to_one = By.XPATH,'/html/body/div[2]/div/div/div[2]/div/div/div/div[1]/div'

# 选择第二个法定账号
trade_to_two = By.XPATH,'/html/body/div[2]/div/div/div[2]/div/div/div/div[2]/div'

# 选择第三个法定账号
trade_to_three = By.XPATH,'/html/body/div[2]/div/div/div[2]/div/div/div/div[3]/div'

# 选择Trade按钮
trade_trade = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div/button/span'

# See More按钮
trade_see_more = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[2]/div[1]/div[1]/div/div[2]/button/span'

# USDC(ERC20)钱包弹框
trade_wallet_usdc = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[2]/div[2]/div[1]/div[1]/div/div/div'

# USDT(ERC20)钱包弹框
trade_wallet_usdt = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[2]/div[2]/div[2]/div[1]/div/div/div'

# 第一个钱包复制
trade_wallet_copy = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div[1]/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[1]/div/div'

# close 按钮
trade_close = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div[2]/button'



# """ 以下为Accounts模块涉及元素 配置信息"""
# 点击Accounts模块
accounts = By.XPATH, '//*[@id="__next"]/div/div/header/ul/li[4]/span'

# Manage withdraw whitelist address按钮
accounts_manage_address = By.CSS_SELECTOR,'#__next > div > div > main > div > div.flex.items-center.gap-2.mb-8 > button > span'

# USDC-Change address按钮
accounts_usdc_change = By.CSS_SELECTOR,'#__next > div > div > main > div > div.grid.grid-cols-3.gap-6.mt-6 > div:nth-child(1) > div.ant-card-head > div > div.ant-card-extra > button > span'

# USDC/T-Destination Address输入框
accounts_destination_address = By.CSS_SELECTOR,'#address'

# USDC/T-Comment输入框
accounts_comment = By.CSS_SELECTOR,'#comment'

# USDC/T-2FA输入框
accounts_fa = By.CSS_SELECTOR,'#otp'

# Cancel按钮
accounts_cancel = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div[2]/button[1]/span'

# Submit按钮
accounts_submit = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div[2]/button[2]/span'

# USDC-Address-Copy按钮
accounts_usdc_copy = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div[2]/div[1]/div/div'

# USDT-Change address按钮
accounts_usdt_change = By.CSS_SELECTOR,'#__next > div > div > main > div > div.grid.grid-cols-3.gap-6.mt-6 > div:nth-child(2) > div.ant-card-head > div > div.ant-card-extra > button > span'

# USDT-Address-Copy按钮
accounts_usdt_copy = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[2]/div[2]/div[1]/div/div'

# Crypto Wallet Status返回按钮
accounts_wallet_status = By.CSS_SELECTOR,'#__next > div > div > main > div > div.flex.items-center.justify-between.mb-8 > button > span'

# USDC-Withdraw按钮
accounts_usdc_withdraw = By.CSS_SELECTOR,'#__next > div > div > main > div > div.grid.grid-cols-3.gap-6.mt-6 > div:nth-child(1) > div.ant-card-head > div > div.ant-card-extra > button'

# USDT-Withdraw按钮
accounts_usdt_withdraw = By.CSS_SELECTOR,'#__next > div > div > main > div > div.grid.grid-cols-3.gap-6.mt-6 > div:nth-child(2) > div.ant-card-head > div > div.ant-card-extra > button'

# USDC-wallet-address按钮
accounts_usdc_address = By.CSS_SELECTOR,'#__next > div > div > main > div > div.grid.grid-cols-3.gap-6.mt-6 > div:nth-child(1) > div.ant-card-body > div.flex.justify-between.items-center > button > span'

# USDT-wallet-address按钮
accounts_usdt_address = By.CSS_SELECTOR,'#__next > div > div > main > div > div.grid.grid-cols-3.gap-6.mt-6 > div:nth-child(2) > div.ant-card-body > div.flex.justify-between.items-center > button > span'

# USDC/T-wallet_address_copy按钮
accounts_address_copy = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div[1]/div[3]/div/div/div/div/div[2]/table/tbody/tr[2]/td[1]/div/div'

# USDC/T-wallet_address_Refresh按钮
accounts_address_refresh = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div[1]/div[2]/button'

# USDC/T-Close按钮
accounts_wallet_address_close = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div[2]/button'

# Withdraw Amount输入框
accounts_withdraw_amount = By.CSS_SELECTOR,'#withdrawAmount'

# Withdraw Comment输入框
accounts_withdraw_comment = By.CSS_SELECTOR,'#comment'

# Withdraw 2FA输入框
accounts_withdraw_otp = By.CSS_SELECTOR,'#otp'

# Start Transaction按钮
accounts_start_transaction = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div/form/div[10]/div/div/div/div/div/button/span'

# Withdraw Refresh按钮
accounts_withdraw_refresh = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div/div/button/span'

# Detail按钮
accounts_detail = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[2]/button/span'


# """ 以下为Contacts模块涉及元素 配置信息"""
# 点击Contacts模块
# contacts = By.XPATH, '//*[@id="__next"]/div/div/header/ul/li[5]/span'
contacts = By.XPATH,'//*[@id="__next"]/div/div/header/ul/li[3]/span'

# New Contact按钮
contacts_new_contact = By.CSS_SELECTOR,'#__next > div > div > main > div > div.flex.items-center.gap-4.mb-6 > button'

# Contact Name输入框
contacts_create_name = By.CSS_SELECTOR,'#name'

# Contact Email输入框
contacts_create_email = By.CSS_SELECTOR,'#email'

# Contact Number输入框
contacts_create_number = By.CSS_SELECTOR,'#number'

# Contact Address输入框
contacts_create_address = By.CSS_SELECTOR,'#address'

# Contact Notes输入框
contacts_create_notes = By.CSS_SELECTOR,'#note'

# Submit按钮
contacts_submit = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div[3]/button[2]'

# Cancel按钮
contacts_cancel = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div[3]/button[1]'

# 关闭（X）按钮
contacts_close = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/button/span'

# 编辑图标按钮
contacts_edit = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[9]/div/div[1]'

# 删除图标按钮
contacts_delete = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[9]/div/div[2]'

# 删除二次弹窗Cancel按钮
contacts_delete_cancel = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div/div/div[2]/button[1]'

# 删除二次弹窗OK按钮
contacts_delete_ok = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div/div/div[2]/button[2]'

# All标签
contacts_all_label = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[1]'

# Pending Verification标签
contacts_pending_label = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[2]'

# Verification Fail标签
contacts_fail_label = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[3]'

# Verified标签
contacts_verified_label = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[4]'

# Suspended标签
contacts_suspended_label = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[5]'

# 搜索输入框
contacts_search_value = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/span/span/input'

# 搜索按钮
contacts_search = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/span/span/span/button'




# """ 以下为Reports—Invoice模块涉及元素 配置信息"""
# 点击Reports模块
# reports = By.XPATH, '//*[@id="__next"]/div/div/header/ul/li[6]/div'
reports = By.XPATH, '//*[@id="__next"]/div/div/header/ul/li[4]/div/span'

# 点击Reports-Invoice模块
reports_invoice = By.XPATH, '/html/body/div[2]/div/ul/li[1]/span'

# invoice No/To输入框
reports_invoice_noto = By.XPATH,'//*[@id="search"]'

# Settlement Method下拉框
reports_invoice_method = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[3]/div/div/div/div/div'

# Settlement Method-Crypto方式
reports_invoice_method_crypto = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[1]/div'

# Settlement Method-FIAT方式
reports_invoice_method_fiat = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[2]/div'

# Status下拉框
reports_invoice_status = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[4]/div/div/div/div/div/div'

# Status-Complete方式
reports_invoice_status_complete = By.XPATH,'/html/body/div[4]/div/div/div[2]/div/div/div/div[1]/div'

# Status-Fail方式
reports_invoice_status_fail = By.XPATH,'/html/body/div[4]/div/div/div[2]/div/div/div/div[2]/div'

# Search按钮
reports_invoice_search = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[5]/div/div/div/div/div/div[1]'

# Reset按钮
reports_invoice_reset = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[5]/div/div/div/div/div/div[2]'

# Export as CSV File按钮
reports_invoice_export_csv = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div[3]/button'



# """ 以下为Reports—Trade模块涉及元素 配置信息"""
# 点击Reports-Trade模块
reports_trade = By.XPATH, '/html/body/div[2]/div/ul/li[2]/span'

# Trade ID输入框
reports_trade_id = By.XPATH,'//*[@id="tradeId"]'

# Status下拉框
reports_trade_status = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[3]/div/div/div/div/div/div/div'

# Status-Done方式
reports_trade_status_done = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[1]/div'

# Status-Pending方式
reports_trade_status_pending = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[2]/div'

# Search按钮
reports_trade_search = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[4]/div/div/div/div/div/div[1]'

# Reset按钮
reports_trade_reset = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[4]/div/div/div/div/div/div[2]'

# Export as CSV File按钮
reports_trade_export_csv = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div[3]/button'



# """ 以下为Reports—Withdraw模块涉及元素 配置信息"""
# 点击Reports-Withdraw模块
reports_withdraw = By.XPATH, '/html/body/div[2]/div/ul/li[3]/span'

# Withdraw ID输入框
reports_withdraw_id = By.XPATH,'//*[@id="id"]'

# Status下拉框
reports_withdraw_status = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[3]/div/div/div/div/div/div/div'

# Status-Transfering方式
reports_withdraw_status_transfering = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[1]/div'
# reports_withdraw_status_trans = By.CSS_SELECTOR,'body > div:nth-child(10) > div > div > div.rc-virtual-list > div > div > div > div.ant-select-item.ant-select-item-option.ant-select-item-option-active.ant-select-item-option-selected > div'

# Status-Done方式
reports_withdraw_status_done = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[2]/div'

# Status-Error方式
reports_withdraw_status_error = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[3]/div'

# Search按钮
reports_withdraw_search = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[4]/div/div/div/div/div/div[1]'

# Reset按钮
reports_withdraw_reset = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[4]/div/div/div/div/div/div[2]'

# Export as CSV File按钮
reports_withdraw_export_csv = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div[3]/button'



# """ 以下为Reports—Surcharge模块涉及元素 配置信息"""
# 点击Reports-Surcharge模块
# reports_surcharge = By.XPATH, '/html/body/div[2]/div/ul/li[4]/span'
reports_surcharge = By.XPATH, '/html/body/div[2]/div/ul/li[2]/span'

# Type ID输入框
reports_surcharge_type_id = By.XPATH,'//*[@id="typeId"]'

# Status下拉框
reports_surcharge_status = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[3]/div/div/div/div/div/div/div'

# Status-Invoice方式
reports_surcharge_status_invoice = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[1]/div'

# Status-Withdraw方式
reports_surcharge_status_withdraw = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[2]/div'

# Status-Trade方式
reports_surcharge_status_trade = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[3]/div'

# Search按钮
reports_surcharge_search = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[4]/div/div/div/div/div/div[1]'

# Reset按钮
reports_surcharge_reset = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/form/div[4]/div/div/div/div/div/div[2]'

# Export as CSV File按钮
reports_surcharge_export_csv = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div[3]/button'




# """ 以下为Profile模块涉及元素 配置信息"""
# 商户图标
profile_merchant_icon = By.XPATH,'//*[@id="__next"]/div/div/header/a/span'

# Logout按钮
profile_logout = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/button'

# Change Password按钮
profile_change_password = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[2]/div[1]/div[2]/div[1]/button'

# Manage Password页面Current Password输入框
profile_current_password = By.XPATH,'//*[@id="currentPwd"]'

# Manage Password页面New Password输入框
profile_new_password = By.XPATH,'//*[@id="newPwd"]'

# Manage Password页面Confirm Password输入框
profile_confirm_password = By.XPATH,'//*[@id="confirmPwd"]'

# Manage Password页面2FA输入框
profile_password_opt = By.XPATH,'//*[@id="otp"]'

# Manage Password页面Cancel按钮
profile_password_cancel = By.XPATH,'/html/body/div[3]/div/div[2]/div/div[2]/div[3]/button[1]/span'

# Manage Password页面Submit按钮
profile_password_submit = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div[3]/button[2]/span'

# Manage Password页面Close按钮
profile_password_close = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/button/span'

'''-------------------------------------------------------------------------------------------------'''
# Invoice Page Configuration按钮
profile_configuration = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[2]/div[1]/div[2]/div[2]/button'

# Invoice Page Configuration页面Save按钮
profile_configuration_save = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div[1]/div/div[2]/button/span'

# Invoice Page Configuration页面Logo按钮
profile_configuration_logo_yesno = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div[2]/form/div[1]/div/div[2]/div/div/button/span'

# Invoice Page Configuration页面Font下拉框
profile_configuration_font = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div[2]/form/div[3]/div/div[2]/div/div/div/div'

# Invoice Page Configuration页面Font-Calibri标签
profile_configuration_font_calibri = By.XPATH,'/html/body/div[2]/div/div/div[2]/div/div/div/div[1]/div'

# Invoice Page Configuration页面Font-Arial标签
profile_configuration_font_arial = By.XPATH,'/html/body/div[2]/div/div/div[2]/div/div/div/div[2]/div'

# Invoice Page Configuration页面Font-Century标签
profile_configuration_font_century = By.XPATH,'/html/body/div[2]/div/div/div[2]/div/div/div/div[3]/div'

# Invoice Page Configuration页面Font-Impact标签
profile_configuration_font_impact = By.XPATH,'/html/body/div[2]/div/div/div[2]/div/div/div/div[4]/div'

# Invoice Page Configuration页面Heading Font Size下拉框
profile_configuration_hending_size = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div[2]/form/div[4]/div/div[2]/div/div/div/div'

# Invoice Page Configuration页面Heading Font Size-15标签
profile_configuration_heading_one = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[1]/div'

# Invoice Page Configuration页面Heading Font Size-16标签
profile_configuration_heading_two = By.XPATH,'/html/body/div[3]/div/div/div[2]/div/div/div/div[2]/div'

# Invoice Page Configuration页面Content Font Size下拉框
profile_configuration_content_size = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div[2]/form/div[5]/div/div[2]/div/div/div/div'

# Invoice Page Configuration页面Content Font Size-12标签
profile_configuration_content_one = By.XPATH,'/html/body/div[4]/div/div/div[2]/div/div/div/div[1]/div'

# Invoice Page Configuration页面Content Font Size-13标签
profile_configuration_content_two = By.XPATH,'/html/body/div[4]/div/div/div[2]/div/div/div/div[2]/div'

# Invoice Page Configuration页面Terms & Payment Advice按钮
profile_configuration_advice = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div[2]/form/div[6]/div/div[2]/div/div/button/span'

# Invoice Page Configuration页面Terms & Payment Advice输入框
profile_configuration_advice_type = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div[2]/form/div[7]/div/div/div/div/span'

# Invoice Page Configuration页面Note按钮
profile_configuration_note = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div[2]/form/div[8]/div/div[2]/div/div/button/span'

# Invoice Page Configuration页面Note输入框
profile_configuration_note_type = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div[1]/div[2]/form/div[9]/div/div/div/div/span'


################----------管理后台----------###################
# """ 以下为登录模块涉及元素 配置信息"""
# 用户名
manage_login_name = By.ID,"name"
# 密码
manage_login_pwd = By.ID,"pwd"

#密码眼睛
manage_login_pwd_eye = By.ID,'//*[@id="__next"]/div/div/main/div/div/div/form/div[2]/div/div/div/div/span/span/span/svg/path[1]'

# signIn按钮
manage_login_sign_in = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > form > div:nth-child(3) > div > div > div > div > button"

# 6位验证码
manage_login_otp1 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(1)"
manage_login_otp2 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(2)"
manage_login_otp3 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(3)"
manage_login_otp4 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(4)"
manage_login_otp5 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(5)"
manage_login_otp6 = By.CSS_SELECTOR, "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(6)"



# """ 以下为Event模块涉及元素 配置信息"""
# 点击Event模块
event = By.XPATH, '//*[@id="__next"]/div/div/header/ul/li[1]/div/span/span'

# 点击Event-Trade Process模块
event_trade_process = By.XPATH, '/html/body/div[2]/div/ul/li[1]/span/span/div'

# 点击Search输入框
event_trade_process_noidname = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/span/span/input'

# 点击Search按钮
event_trade_process_search = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/span/span/span/button'

# 点击Event-Trade Process-ALL标签
event_trade_process_all = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[1]/span[2]'

# 点击Event-Trade Process-ALL-InvoiceNO字段（三标签共用）
event_trade_process_invoiceno = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[2]/a'

# 点击Event-Trade Process-Pending processing标签
event_trade_process_pending = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[2]/span[2]'

# 点击Event-Trade Process-Pending processing-confirm按钮
event_trade_process_pending_confirm = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[11]/div/button'

# 点击Event-Trade Process-Pending processing-confirm-Cancel按钮
event_trade_process_pending_confirm_cancel = By.XPATH, '/html/body/div[2]/div/div[2]/div/div[2]/div/div/div[2]/button[1]'

# 点击Event-Trade Process-Pending processing-confirm-confirm按钮
event_trade_process_pending_confirm_confirm = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div/div/div[2]/button[2]'

# 点击Event-Trade Process-Processed标签
event_trade_process_processed = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[3]/span[2]'



# """ 以下为Warning模块涉及元素 配置信息"""
# 点击Event-Warning模块
event_warning = By.XPATH,'/html/body/div[2]/div/ul/li[2]/span/span/div'

# 点击Event-Warning-Search输入框（四标签共用）
event_warning_noname = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/span/span/input'

# 点击Event-Warning-Search按钮（四标签共用）
event_warning_search = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/span/span/span/button'

# 点击Event-Warning-ALL标签
event_warning_all = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[1]'

# 点击Event-Warning-InvoiceNO字段（四标签共用）
event_warning_invoiceno = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div[1]/div[2]/table/tbody/tr[2]/td[2]/a'

# 点击Event-Warning-Wallet_Address-Copy按钮（四标签共用）
event_warning_wallet_address_copy = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div[1]/div[2]/table/tbody/tr[2]/td[3]/div/div'

# 点击Event-Warning-Destination_Address-Copy按钮（四标签共用）
event_warning_destination_address_copy = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div[1]/div[2]/table/tbody/tr[2]/td[4]/div/div'

# 点击Event-Warning-Handle下拉框（两标签共用）
event_warning_handle = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div[1]/div[2]/table/tbody/tr[2]/td[10]/div/button/div/div[1]'
#
# 点击Event-Warning-Handle-Accepted下拉框（两标签共用）
event_warning_handle_accepted = By.XPATH, '/html/body/div[3]/div/ul/li[1]/span'
#
# 点击Event-Warning-Handle-Refunded下拉框（两标签共用）
event_warning_handle_refunded = By.XPATH, '/html/body/div[3]/div/ul/li[2]/span'

# 点击Event-Warning-Cancel按钮（两标签共用ALL/Pending）
event_warning_cancel = By.XPATH, '/html/body/div[4]/div/div[2]/div/div[2]/div/div/div[2]/button[1]'

# 点击Event-Warning-Confirm按钮（两标签共用ALL/Pending）
event_warning_confirm = By.XPATH, '/html/body/div[4]/div/div[2]/div/div[2]/div/div/div[2]/button[2]'

# 点击Event-Warning-Pending标签
event_warning_pending = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[2]/span[2]'

# 点击Event-Warning_Accepted标签
event_warning_accepted = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[3]/span[2]'

# 点击Event-Warning_Refunded标签
event_warning_refunded = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[4]/span[2]'

##Setting




# """ 以下为Bank Verification模块涉及元素 配置信息"""
# 点击Event-Bank Verification模块
event_bank_verification = By.XPATH, '/html/body/div[2]/div/ul/li[3]/span/span/div'

# 点击Event-Warning-Search输入框
event_bank_verification_nanum = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/span/span/input'

# 点击Event-Warning-Search按钮
event_bank_verification_search = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/span/span/span/button'

# 点击Event-Bank Verification-ALL标签
event_bank_verification_all = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[1]'

# 点击Event-Bank Verification-Statement字段（四标签共用）
event_bank_verification_statement = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[6]/button/span'

# 点击Event-Bank Verification-Pending_Approve按钮（两标签共用）
event_bank_verification_pending_approve = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[8]/div/div/button[1]/span'

# 点击Event-Bank Verification-Pending_Reject按钮（两标签共用）
event_bank_verification_pending_reject = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[8]/div/div/button[2]/span'

# 点击Event-Bank Verification-Verified-Pasued按钮（两标签共用）
event_bank_verification_verified_paused = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[8]/div/div/button/span'

# 点击Event-Bank Verification-Paused-Resume按钮（两标签共用）
event_bank_verification_paused_resume = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[8]/div/div/button/span'

# 点击Event-Bank Verification-Cancel按钮（四标签共用）
event_bank_verification_cancel = By.XPATH,'/html/body/div[3]/div/div[2]/div/div[2]/div/div/div[2]/button[1]'

# 点击Event-Bank Verification-Confirm按钮（四标签共用）
event_bank_verification_confirm = By.XPATH,'/html/body/div[3]/div/div[2]/div/div[2]/div/div/div[2]/button[2]'

# 点击Event-Bank Verification-Pending标签
event_bank_verification_pending = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[2]'

# 点击Event-Bank Verification_Fail标签
event_bank_verification_fail = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[3]'

# 点击Event-Bank Verification_Verified标签
event_bank_verification_verified = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[4]'

# 点击Event-Bank Verification_Paused标签
event_bank_verification_paused = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[5]'



# """ 以下为KYT模块涉及元素 配置信息"""
# 点击Event-KYT模块
event_kyt = By.XPATH, '/html/body/div[2]/div/ul/li[4]/span/span/div'

# 点击Event-KYT-Search输入框（四标签共用）
event_kyt_noid = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/span/span/input'

# 点击Event-KYT-Search按钮（四标签共用）
event_kyt_search = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/span/span/span/button'

# 点击Event-KYT-ALL标签
event_kyt_all = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[1]'

# 点击Event-KYT-InvoiceNO字段（四标签共用）
event_kyt_invoiceno = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[2]/a'

# 点击Event-KYT-Detail字段（四标签共用）
event_kyt_detail = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[12]/button/span'

# 点击Event-KYT-Detail页面Close按钮（四标签共用）
event_kyt_detail_close = By.XPATH,'/html/body/div[3]/div/div[2]/div/div[2]/div[3]/button'

# 点击Event-KYT-Detail页面X按钮（四标签共用）
event_kyt_detail_x = By.XPATH,'/html/body/div[3]/div/div[2]/div/div[2]/button/span'

# 点击Event-KYT-Handle下拉框（两标签共用）
event_kyt_handle = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[13]/div/button'

# 点击Event-KYT-Handle-Accepted下拉框（两标签共用）
event_kyt_handle_accepted = By.XPATH, '/html/body/div[4]/div/ul/li[1]/span'
#
# 点击Event-KYT-Handle-Close下拉框（四标签共用）
event_kyt_handle_close = By.XPATH, '/html/body/div[4]/div/ul/li[2]/span'

# 点击Event-KYT-Cancel按钮（两标签共用ALL/Pending）
event_kyt_cancel = By.XPATH, '/html/body/div[5]/div/div[2]/div/div[2]/div/div/div[2]/button[1]'

# 点击Event-KYT-Confirm按钮（两标签共用ALL/Pending）
event_kyt_confirm = By.XPATH, '/html/body/div[5]/div/div[2]/div/div[2]/div/div/div[2]/button[2]'

# 点击Event-KYT-Pending标签
event_kyt_pending = By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[2]/span[2]'

# 点击Event-KYT_Accepted标签
event_kyt_accepted = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[3]/span[2]'

# 点击Event-KYT_Closed标签
event_kyt_closed = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[4]/span[2]'



# """ 以下为KYB模块涉及元素 配置信息"""
# 点击Event-KYB模块
event_kyb = By.XPATH, '/html/body/div[2]/div/ul/li[5]/span/span/div'

# 点击Event-KYB-Search输入框
event_kyb_idname = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/span/span/input'

# 点击Event-KYB-Search按钮
event_kyb_search = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/span/span/span/button'

# 点击Event-KYB-ALL标签
event_kyb_all = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[1]'

# 点击Event-KYB-Detail字段（四标签共用）
event_kyb_detail = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[6]/button/span'

# 点击Event-KYB-Detail页面Back按钮（四标签共用）
event_kyb_detail_back = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/button/span'

# 点击Event-KYB-Detail页面Directors-Detail按钮（四标签共用）
event_kyb_detail_directors_detail_one = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/form/div[8]/div/div/div/div/div/table/tbody/tr[2]/td[8]/div/button/span'

# 点击Event-KYB-Detail页面Directors-Shareholders_Detail页面-X按钮
event_kyb_detail_directors_shareholders_detail_x = By.XPATH,'/html/body/div[3]/div/div[2]/div/div[2]/button/span'

# 点击Event-KYB-Detail页面Shareholders-Detail按钮（四标签共用）
event_kyb_detail_shareholders_detail_one = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/form/div[10]/div/div/div/div/div/table/tbody/tr[2]/td[7]/div/button/span'

# 点击Event-KYB-Detail页面Back_to_hone_page按钮（四标签共用）
event_kyb_detail_back_to_hone_page = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/form/div[11]/div/div/div/div/div/button'

# 点击Event-KYB-Pending-Verification标签
event_kyb_pending = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[2]'

# 点击Event-KYB-Pending_Approve按钮（两标签共用）
event_kyb_pending_approve = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[7]/div/button[1]'

# 点击Event-KYB-Pending_Reject按钮（两标签共用）
event_kyb_pending_reject = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[7]/div/button[2]'

# 点击Event-KYB-Cancel按钮（三标签共用 ALL/Pending/Fail）
event_kyb_cancel = By.XPATH,'/html/body/div[3]/div/div[2]/div/div[2]/div/div/div[2]/button[1]'

# 点击Event-KYB-Confirm按钮（三标签共用 ALL/Pending/Fail）
event_kyb_confirm = By.XPATH,'/html/body/div[2]/div/div[2]/div/div[2]/div/div/div[2]/button[2]'

# 点击Event-KYB_Fail标签
event_kyb_fail = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[3]'

# 点击Event-KYB-Fail_Approve按钮（两标签共用）
event_kyb_fail_approve = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[7]/div/button'

# 点击Event-KYB_Verified标签
event_kyb_verified = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[4]'

# 点击Event-KYB-Suspend按钮（两标签共用）
event_kyb_verified_suspend = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[7]/div/button'

# 点击Event-KYB_Suspended标签
event_kyb_suspended = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[5]'

# 点击Event-KYB-Active按钮（两标签共用）
event_kyb_suspended_active = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[7]/div/button'

# 点击Event-KYB_Other标签
event_kyb_other = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[6]'



# """ 以下为KYC模块涉及元素 配置信息"""
# 点击Event-KYC模块
event_kyc = By.XPATH, '/html/body/div[2]/div/ul/li[6]/span/span/div'

# 点击Event-KYC-Search输入框
event_kyc_nanuem = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/span/span/input'

# 点击Event-KYC-Search按钮
event_kyc_search = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/span/span/span/button'

# 点击Event-KYC-ALL标签
event_kyc_all = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[1]'

# 点击Event-KYC-Detail字段（五标签共用）
event_kyc_detail = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[8]/button/span'

# 点击Event-KYC-Pending-Verification标签
event_kyc_pending = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[2]'

# 点击Event-KYC-Pending_Approve按钮（两标签共用）
event_kyc_pending_approve = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[9]/div/button[1]'

# 点击Event-KYC-Pending_Reject按钮（两标签共用）
event_kyc_pending_reject = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[9]/div/button[2]'

# 点击Event-KYC-Cancel按钮（三标签共用 ALL/Pending/Fail）
event_kyc_cancel = By.XPATH,'/html/body/div[3]/div/div[2]/div/div[2]/div/div/div[2]/button[1]'

# 点击Event-KYC-Confirm按钮（三标签共用 ALL/Pending/Fail）
event_kyc_confirm = By.XPATH,'/html/body/div[3]/div/div[2]/div/div[2]/div/div/div[2]/button[2]'

# 点击Event-KYC_Verified标签
event_kyc_verified = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[3]'

# 点击Event-KYC-Suspend按钮（两标签共用）
event_kyc_verified_suspend = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[9]/div/button'

# 点击Event-KYC_Fail标签
event_kyc_fail = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[4]'

# 点击Event-KYC-Fail_Approve按钮（两标签共用）
event_kyc_fail_approve = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[9]/div/button'

# 点击Event-KYC_Suspended标签
event_kyc_suspended = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[1]/div[1]/label[5]'

# 点击Event-KYC-Active按钮（两标签共用）
event_kyc_suspended_active = By.XPATH,'//*[@id="__next"]/div/div/main/div/div[2]/div/div/div/div/div[2]/table/tbody/tr[2]/td[9]/div/button'



# # New Contact按钮
# # 错误提示信息
# login_err_info = By.CSS_SELECTOR, ".layui-layer-content"
# # 错误提示框 确定按钮
# login_err_ok_btn = By.CSS_SELECTOR, ".layui-layer-btn0"
# # 安全退出 按钮
# login_logout_link = By.PARTIAL_LINK_TEXT, "安全退出"
#
# """ 以下数据为购物车配置数据 """
# # 搜索框
# cart_search = By.CSS_SELECTOR, "#q"
# # 搜索按钮
# cart_search_btn = By.CSS_SELECTOR, ".ecsc-search-button"
# # 添加购物车 --> 跳转到详情页面
# cart_add_info = By.CSS_SELECTOR, ".p-btn>a"
# # 添加购物车
# cart_add = By.CSS_SELECTOR, "#join_cart"
# # iframe 表单名称
# cart_frame_name = By.CSS_SELECTOR, "layui-layer-iframe1"
# # id 属性 定义元素
# cart_frame_id = By.CSS_SELECTOR, "#layui-layer-iframe1"
# # 获取添加购物车结果
# cart_add_result = By.CSS_SELECTOR, ".conect-title>span"
# # 关闭提示窗口
# cart_close_window = By.CSS_SELECTOR, ".layui-layer-close"
#
# """ 以下数据为订单页面配置数据 """
# # 我的购物车
# order_my_cart = By.CSS_SELECTOR, ".c-n"
# # 全选
# order_all = By.CSS_SELECTOR, ".checkCartAll"
# # 去结算
# order_account = By.CSS_SELECTOR, ".gwc-qjs"
# # 收货人 备用
# order_person = By.CSS_SELECTOR, ".consignee>b"
# # 提交订单
# order_submit = By.CSS_SELECTOR, ".Sub-orders"
# # 获取提交订单结果
# order_submit_result = By.CSS_SELECTOR, ".erhuh>h3"
#
# """ 以下数据为支付模块配置数据 """
# # 我的订单
# pay_my_order = By.PARTIAL_LINK_TEXT, "我的订单"
# # 我的订单页面title 注意：此处为变量，不要By
# pay_my_order_title = "我的订单"
# # 立即支付
# pay_now_payment = By.CSS_SELECTOR, ".ps_lj"
# # 支付页面title
# pay_payment_title = "订单支付-开源商城 | B2C商城 |..."
# # 货到付款
# pay_on_delivery = By.CSS_SELECTOR, "[src='/plugins/payment/cod/logo.jpg']"
# # 确认支付
# pay_confirm_payment = By.CSS_SELECTOR, ".button-confirm-payment"
# # 获取支付结果
# pay_payment_result = By.CSS_SELECTOR, ".erhuh>h3"