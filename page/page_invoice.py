from base.base_Page import *
from base.get_logger import *

# # 获取log日志器
log = GetLogger().get_logger()

class PageInvoice(Base):
    def __init__(self,driver):
        super().__init__(driver)

    # 点击Invoice模块
    def page_click_invoice(self):
        log.info("[page_invoice]:执行{}元素点击操作".format(page.invoice))
        self.base_click(page.invoice)

    # 输入search值noto
    def page_input_invoice_noto(self, noto):
        log.info("[page_invoice]:对{}元素 输入reference{}操作".format(page.invoice_noto, noto))
        self.base_input(page.invoice_noto, noto)

    # 点击Invoice模块search按钮
    def page_click_invoice_search(self):
        log.info("[page_invoice]:执行{}元素点击操作".format(page.invoice_search))
        self.base_click(page.invoice_search)

    # 点击New Invoice按钮
    def page_click_invoice_new_invoice(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_new_invoice))
        self.base_click(page.invoice_new_invoice)

    # 选择联系人输入框
    def page_click_invoice_contcat_to(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_contact_to))
        self.base_click(page.invoice_contact_to)

    # 点击所选联系人
    def page_click_invoice_select_contact(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_select_contact))
        self.base_click(page.invoice_select_contact)

    # 输入Reference值
    def page_input_invoice_reference(self,reference):
        log.info("[page_invoice]:对{}元素 输入reference{}操作".format(page.invoice_reference, reference))
        self.base_input(page.invoice_reference, reference)

    # 输入Item值描述
    def page_input_invoice_item_description(self,description):
        log.info("[page_invoice]:对{}元素 输入商品描述{}操作".format(page.invoice_item_description, description))
        self.base_input(page.invoice_item_description, description)

    # # 输入商品数量
    # def page_clear_invoice_quantity(self):
    #     log.info("[page_invoice]:对{}元素进行清空操作".format(page.invoice_quantity))
    #     self.base_clear(page.invoice_quantity)

    # 输入商品数量
    def page_input_invoice_quantity(self,quantity):
        log.info("[page_invoice]:对{}元素 输入商品数量{}操作".format(page.invoice_quantity, quantity))
        self.base_input(page.invoice_quantity, quantity)

    # 输入商品单价
    def page_input_invoice_price(self, price):
        log.info("[page_invoice]:对{}元素 输入商品单价{}操作".format(page.invoice_price, price))
        self.base_input(page.invoice_price, price)

    # 点击GST_No_Tax
    def page_click_invoice_no_tax(self):
        log.info("[page_invoice]:执行{}元素点击操作".format(page.invoice_no_tax))
        self.base_click(page.invoice_no_tax)

    # 点击New Item按钮
    def page_click_invoice_new_item(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_new_item))
        self.base_click(page.invoice_new_item)

    # 输入Notes信息
    def page_input_invoice_notes(self,notes):
        log.info("[page_invoice]：对{}元素 输入备注{}操作".format(page.invoice_notes, notes))
        self.base_input(page.invoice_notes, notes)

    # 点击Settlement Method-Crypto
    def page_click_invoice_crypto(self):
        log.info("[page_invoice]；执行{}元素点击操作".format(page.invoice_crypto))
        self.base_click(page.invoice_crypto)

    # 点击Settlement Method-FIAT(默认方式)
    def page_click_invoice_fiat(self):
        log.info("[page_invoice]；执行{}元素点击操作".format(page.invoice_fiat))
        self.base_click(page.invoice_fiat)

    # 点击Currency选择框
    def page_click_invoice_currency(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_currency))
        self.base_click(page.invoice_currency)

    # 点击Currency-USDC
    def page_click_invoice_currency_usdc(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_currency_usdc))
        self.base_click(page.invoice_currency_usdc)

    # 点击Currency-USDT
    def page_click_invoice_currency_usdt(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_currency_usdt))
        self.base_click(page.invoice_currency_usdt)

    # 点击Bank Account选择框
    def page_click_invoice_bank_account(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_bank_account))
        self.base_click(page.invoice_bank_account)

    # 点击Bank Account ONE
    def page_click_invoice_bank_one(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_bank_one))
        self.base_click(page.invoice_bank_one)

    # 点击Bank Account TWO
    def page_click_invoice_bank_two(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_bank_two))
        self.base_click(page.invoice_bank_two)

    # 点击Bank Account THREE
    def page_click_invoice_bank_three(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_bank_three))
        self.base_click(page.invoice_bank_three)

    # 点击Payer of Transaction fee选择框
    def page_click_invoice_pay_fee(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_pay_fee))
        self.base_click(page.invoice_pay_fee)

    # 点击Payer of Transaction fee-Merchant
    def page_click_invoice_payer_merchant(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_payer_merchant))
        self.base_click(page.invoice_payer_merchant)

    # 点击Payer of Transaction fee-Contact
    def page_click_invoice_payer_contact(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_payer_contact))
        self.base_click(page.invoice_payer_contact)

    # 点击Save&Close按钮
    def page_click_invoice_save_close(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_save_close))
        self.base_click(page.invoice_save_close)


    # 点击Create&Email按钮
    def page_click_invoice_create_email(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_create_email))
        self.base_click(page.invoice_create_email)

    # 输入Title标签信息
    def page_input_invoice_title(self,title):
        log.info("[page_invoice]：对{}元素 输入备注{}操作".format(page.invoice_title, title))
        self.base_input(page.invoice_title, title)

    # 输入Body正文信息
    def page_input_invoice_body(self,body):
        log.info("[page_invoice]：对{}元素 输入备注{}操作".format(page.invoice_body, body))
        self.base_input(page.invoice_body, body)

    # 点击取消cancel按钮
    def page_click_invoice_cancel(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_cancel))
        self.base_click(page.invoice_cancel)

    # 点击发送send按钮
    def page_click_invoice_send(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_send))
        self.base_click(page.invoice_send)

    # 点击关闭X按钮
    def page_click_invoice_close_x(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_close_x))
        self.base_click(page.invoice_close_x)

    # 点击非完成类详情（Detail）按钮 (Unpaid/Paratially paid)
    def page_click_invoice_detail(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_detail))
        self.base_click(page.invoice_detail)

    # 点击撤销按钮
    def page_click_invoice_revoke(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_revoke))
        self.base_click(page.invoice_revoke)

    # 点击撤销-OK按钮
    def page_click_invoice_revoke_ok(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_revoke_ok))
        self.base_click(page.invoice_revoke_ok)

    # 点击撤销-Cancel按钮
    def page_click_invoice_revoke_cancel(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_revoke_cancel))
        self.base_click(page.invoice_revoke_cancel)

    # 点击Back按钮
    def page_click_invoice_back(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_back))
        self.base_click(page.invoice_back)

    # 点击Preview PDF按钮
    def page_click_invoice_preview_pdf(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_preview_pdf))
        self.base_click(page.invoice_preview_pdf)

    # 点击Resend Email按钮
    def page_click_invoice_resend_email(self):
        log.info("[page_invoice]：执行{}元素点击操作".format(page.invoice_resend_email))
        self.base_click(page.invoice_resend_email)

    # 获取联系人为空提示信息
    def page_get_to_empty_info_text(self):
        return self.base_get_text(page.invoice_to_empty_info)

    # 获取Issue Date错误提示信息
    def page_get_issue_date_error_info_text(self):
        return self.base_get_text(page.invoice_issue_date_error_info)

    # 获取Due Date错误提示信息
    def page_get_due_date_error_info_text(self):
        return self.base_get_text(page.invoice_due_date_error_info)

    # 获取Description为空提示信息
    def page_get_description_empty_info_text(self):
        return self.base_get_text(page.invoice_description_empty_info)

    # 获取Quantity为空提示信息
    def page_get_quantity_empty_info_text(self):
        return self.base_get_text(page.invoice_quantity_empty_info)

    # 获取Price为空提示信息
    def page_get_price_empty_info_text(self):
        return self.base_get_text(page.invoice_price_empty_info)

    # 获取Bank Account为空提示信息
    def page_get_bank_account_empty_info_text(self):
        return self.base_get_text(page.invoice_bank_account_empty_info)

    # 获取Currency为空提示信息
    def page_get_currency_empty_info_text(self):
        return self.base_get_text(page.invoice_currency_empty_info)

    # 获取Settlement Method文本信息
    def page_get_invoice_settlement_method_text(self):
        return self.base_get_text(page.invoice_settlement_method)

    # 获取Invoice_Status文本信息
    def page_get_invoice_status_text(self):
        return self.base_get_text(page.invoice_status)

    # 获取Invoice No断言字段文本信息
    def page_get_invoice_no_text(self):
        return self.base_get_text(page.invoice_no_info)

    # 获取Invoice No Date断言字段文本信息
    def page_get_invoice_nodata_text(self):
        return self.base_get_text(page.invoice_nodata_info)

    # 组合业务方法 创建crypto草稿账单直接调用
    def page_invoice_crypto_draft(self, reference, description, quantity, price, notes,expectRes):
        log.info("[page_invoice]:正在执行创建草稿账单操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{},预期结果：{}".format(reference, description, quantity, price, notes,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        sleep(1)
        self.page_click_invoice_contcat_to()
        sleep(1)
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        sleep(3)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_crypto()
        self.page_click_invoice_currency()
        self.page_click_invoice_currency_usdc()
        self.page_click_invoice_pay_fee()
        sleep(1)
        self.page_click_invoice_payer_contact()
        sleep(1)
        self.page_click_invoice_save_close()
        sleep(3)
        actualRes = self.page_get_invoice_status_text()
        assert expectRes in actualRes


    # 组合业务方法 创建invoice_crypto_usdc_merchant并发送成功直接调用
    def page_invoice_crypto_usdc_merchant_success(self,reference,description,quantity,price,notes,title,body,expectRes):
        log.info("[page_invoice]:正在执行创建账单并成功发送操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{}，标题：{}，正文：{}，预期结果：{}".format(reference,description,quantity,price,notes,title,body,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        self.page_click_invoice_contcat_to()
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_crypto()
        self.page_click_invoice_currency()
        sleep(1)
        self.page_click_invoice_currency_usdc()
        self.page_click_invoice_create_email()
        sleep(1)
        self.page_input_invoice_title(title)
        self.page_input_invoice_body(body)
        sleep(1)
        self.page_click_invoice_send()
        sleep(5)
        actualRes = self.page_get_invoice_settlement_method_text()
        assert expectRes in actualRes


    # 组合业务方法 创建invoice_crypto_usdc_contact并发送成功直接调用
    def page_invoice_crypto_usdc_contact_success(self,reference,description,quantity,price,notes,title,body,expectRes):
        log.info("[page_invoice]:正在执行创建账单并成功发送操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{}，标题：{}，正文：{}，预期结果：{}".format(reference,description,quantity,price,notes,title,body,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        self.page_click_invoice_contcat_to()
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_crypto()
        self.page_click_invoice_currency()
        sleep(1)
        self.page_click_invoice_currency_usdc()
        self.page_click_invoice_pay_fee()
        sleep(1)
        self.page_click_invoice_payer_contact()
        self.page_click_invoice_create_email()
        sleep(1)
        self.page_input_invoice_title(title)
        self.page_input_invoice_body(body)
        sleep(1)
        self.page_click_invoice_send()
        sleep(5)
        actualRes = self.page_get_invoice_settlement_method_text()
        assert expectRes in actualRes

    # 组合业务方法 创建invoice_crypto_usdt_merchant并发送成功直接调用
    def page_invoice_crypto_usdt_merchant_success(self,reference,description,quantity,price,notes,title,body,expectRes):
        log.info("[page_invoice]:正在执行创建账单并成功发送操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{}，标题：{}，正文：{}，预期结果：{}".format(reference,description,quantity,price,notes,title,body,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        self.page_click_invoice_contcat_to()
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_crypto()
        self.page_click_invoice_currency()
        sleep(1)
        self.page_click_invoice_currency_usdt()
        self.page_click_invoice_create_email()
        sleep(1)
        self.page_input_invoice_title(title)
        self.page_input_invoice_body(body)
        sleep(1)
        self.page_click_invoice_send()
        sleep(5)
        actualRes = self.page_get_invoice_settlement_method_text()
        assert expectRes in actualRes

    # 组合业务方法 创建invoice_crypto_usdt_contact并发送成功直接调用
    def page_invoice_crypto_usdt_contact_success(self,reference,description,quantity,price,notes,title,body,expectRes):
        log.info("[page_invoice]:正在执行创建账单并成功发送操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{}，标题：{}，正文：{}，预期结果：{}".format(reference,description,quantity,price,notes,title,body,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        self.page_click_invoice_contcat_to()
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_crypto()
        self.page_click_invoice_currency()
        sleep(1)
        self.page_click_invoice_currency_usdt()
        self.page_click_invoice_pay_fee()
        sleep(1)
        self.page_click_invoice_payer_contact()
        self.page_click_invoice_create_email()
        sleep(1)
        self.page_input_invoice_title(title)
        self.page_input_invoice_body(body)
        sleep(1)
        self.page_click_invoice_send()
        sleep(5)
        actualRes = self.page_get_invoice_settlement_method_text()
        assert expectRes in actualRes

    # 组合业务方法 创建fiat草稿账单直接调用
    def page_invoice_fiat_draft(self, reference, description, quantity, price, notes,expectRes):
        log.info("[page_invoice]:正在执行创建草稿账单操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{}，预期结果：{}".format(reference,
                                                                                                          description,
                                                                                                          quantity,
                                                                                                          price, notes,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        sleep(1)
        self.page_click_invoice_contcat_to()
        sleep(1)
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_fiat()
        self.page_click_invoice_bank_account()
        sleep(1)
        self.page_click_invoice_bank_one()
        self.page_click_invoice_pay_fee()
        sleep(1)
        self.page_click_invoice_payer_contact()
        sleep(1)
        self.page_click_invoice_save_close()
        sleep(3)
        actualRes = self.page_get_invoice_status_text()
        assert expectRes in actualRes


    # 组合业务方法 创建invoice_fiat_bankone_merchant并发送成功直接调用
    def page_invoice_fiat_bankone_merchant_success(self,reference,description,quantity,price,notes,title,body,expectRes):
        log.info("[page_invoice]:正在执行创建账单并成功发送操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{}，标题：{}，正文：{}，预期结果：{}".format(reference,description,quantity,price,notes,title,body,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        self.page_click_invoice_contcat_to()
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_fiat()
        self.page_click_invoice_bank_account()
        sleep(1)
        self.page_click_invoice_bank_one()
        sleep(1)
        self.page_click_invoice_create_email()
        self.page_input_invoice_title(title)
        self.page_input_invoice_body(body)
        self.page_click_invoice_send()
        sleep(3)
        actualRes = self.page_get_invoice_settlement_method_text()
        assert expectRes in actualRes

    # 组合业务方法 创建invoice_fiat_bankone_contact并发送成功直接调用
    def page_invoice_fiat_bankone_contact_success(self,reference,description,quantity,price,notes,title,body,expectRes):
        log.info("[page_invoice]:正在执行创建账单并成功发送操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{}，标题：{}，正文：{}，预期结果：{}".format(reference,description,quantity,price,notes,title,body,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        self.page_click_invoice_contcat_to()
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_fiat()
        self.page_click_invoice_bank_account()
        sleep(1)
        self.page_click_invoice_bank_one()
        self.page_click_invoice_pay_fee()
        sleep(1)
        self.page_click_invoice_payer_contact()
        sleep(1)
        self.page_click_invoice_create_email()
        self.page_input_invoice_title(title)
        self.page_input_invoice_body(body)
        sleep(3)
        self.page_click_invoice_send()
        actualRes = self.page_get_invoice_settlement_method_text()
        assert expectRes in actualRes

    # 组合业务方法 创建invoice_fiat_banktwo_merchant并发送成功直接调用
    def page_invoice_fiat_banktwo_merchant_success(self,reference,description,quantity,price,notes,title,body,expectRes):
        log.info("[page_invoice]:正在执行创建账单并成功发送操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{}，标题：{}，正文：{}，预期结果：{}".format(reference,description,quantity,price,notes,title,body,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        self.page_click_invoice_contcat_to()
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_fiat()
        self.page_click_invoice_bank_account()
        sleep(1)
        self.page_click_invoice_bank_two()
        sleep(1)
        self.page_click_invoice_create_email()
        self.page_input_invoice_title(title)
        self.page_input_invoice_body(body)
        self.page_click_invoice_send()
        sleep(3)
        actualRes = self.page_get_invoice_settlement_method_text()
        assert expectRes in actualRes

    # 组合业务方法 创建invoice_fiat_banktwo_contact并发送成功直接调用
    def page_invoice_fiat_banktwo_contact_success(self,reference,description,quantity,price,notes,title,body,expectRes):
        log.info("[page_invoice]:正在执行创建账单并成功发送操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{}，标题：{}，正文：{}，预期结果：{}".format(reference,description,quantity,price,notes,title,body,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        self.page_click_invoice_contcat_to()
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_fiat()
        self.page_click_invoice_bank_account()
        sleep(1)
        self.page_click_invoice_bank_two()
        self.page_click_invoice_pay_fee()
        sleep(1)
        self.page_click_invoice_payer_contact()
        sleep(1)
        self.page_click_invoice_create_email()
        self.page_input_invoice_title(title)
        self.page_input_invoice_body(body)
        self.page_click_invoice_send()
        sleep(3)
        actualRes = self.page_get_invoice_settlement_method_text()
        assert expectRes in actualRes

    # 组合业务方法 创建invoice_fiat_bankthree_merchant并发送成功直接调用
    def page_invoice_fiat_bankthree_merchant_success(self,reference,description,quantity,price,notes,title,body,expectRes):
        log.info("[page_invoice]:正在执行创建账单并成功发送操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{}，标题：{}，正文：{}，预期结果：{}".format(reference,description,quantity,price,notes,title,body,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        self.page_click_invoice_contcat_to()
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_fiat()
        self.page_click_invoice_bank_account()
        sleep(1)
        self.page_click_invoice_bank_three()
        sleep(1)
        self.page_click_invoice_create_email()
        self.page_input_invoice_title(title)
        self.page_input_invoice_body(body)
        self.page_click_invoice_send()
        sleep(3)
        actualRes = self.page_get_invoice_settlement_method_text()
        assert expectRes in actualRes

    # 组合业务方法 创建invoice_fiat_bankthree_contact并发送成功直接调用
    def page_invoice_fiat_bankthree_contact_success(self,reference,description,quantity,price,notes,title,body,expectRes):
        log.info("[page_invoice]:正在执行创建账单并成功发送操作，参考：{}，描述：{}，数量：{}，单价：{}，备注：{}，标题：{}，正文：{}，预期结果：{}".format(reference,description,quantity,price,notes,title,body,expectRes))
        self.page_click_invoice()
        self.page_click_invoice_new_invoice()
        self.page_click_invoice_contcat_to()
        self.page_click_invoice_select_contact()
        self.page_input_invoice_reference(reference)
        self.page_input_invoice_item_description(description)
        self.page_input_invoice_quantity(quantity)
        self.page_input_invoice_price(price)
        self.page_click_invoice_no_tax()
        self.page_input_invoice_notes(notes)
        self.page_click_invoice_fiat()
        self.page_click_invoice_bank_account()
        sleep(1)
        self.page_click_invoice_bank_three()
        self.page_click_invoice_pay_fee()
        sleep(1)
        self.page_click_invoice_payer_contact()
        sleep(1)
        self.page_click_invoice_create_email()
        self.page_input_invoice_title(title)
        self.page_input_invoice_body(body)
        self.page_click_invoice_send()
        sleep(3)
        actualRes = self.page_get_invoice_settlement_method_text()
        assert expectRes in actualRes


