from base.base_Page import *
from base.get_logger import *

# 获取log日志器
log = GetLogger().get_logger()

class PageContacts(Base):
    def __init__(self,driver):
        super().__init__(driver)

    # 点击Contacts模块
    def page_click_contacts(self):
        log.info("[page_home]:执行{}元素点击操作".format(page.contacts))
        self.base_click(page.contacts)


    # 点击New Contact按钮
    def page_click_contacts_new_contact(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_new_contact))
        self.base_click(page.contacts_new_contact)

    # 输入Contact Name值
    def page_input_contacts_create_name(self,create_name):
        log.info("[page_contacts]:对{}元素 输入联系人姓名{}操作".format(page.contacts_create_name, create_name))
        self.base_input(page.contacts_create_name, create_name)

    # 输入Contact Email值
    def page_input_contacts_create_email(self,create_email):
        log.info("[page_contacts]:对{}元素 输入联系人邮箱{}操作".format(page.contacts_create_email, create_email))
        self.base_input(page.contacts_create_email, create_email)

    # 输入Contact Number值
    def page_input_contacts_create_number(self,create_number):
        log.info("[page_contacts]:对{}元素 输入联系人号码{}操作".format(page.contacts_create_number, create_number))
        self.base_input(page.contacts_create_number, create_number)

    # 输入Contact Address值
    def page_input_contacts_create_address(self,create_address):
        log.info("[page_contacts]:对{}元素 输入联系人地址{}操作".format(page.contacts_create_address, create_address))
        self.base_input(page.contacts_create_address, create_address)

    # 输入Contact Notes值
    def page_input_contacts_create_notes(self,create_notes):
        log.info("[page_contacts]:对{}元素 输入联系人备注{}操作".format(page.contacts_create_notes, create_notes))
        self.base_input(page.contacts_create_notes, create_notes)

    # 点击Submit按钮
    def page_click_contacts_submit(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_submit))
        self.base_click(page.contacts_submit)
    # 点击Cancel按钮
    def page_click_contacts_cancel(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_cancel))
        self.base_click(page.contacts_cancel)

    # 点击关闭（X）按钮
    def page_click_contacts_close(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_close))
        self.base_click(page.contacts_close)

    # 点击编辑图标按钮
    def page_click_contacts_edit(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_edit))
        self.base_click(page.contacts_edit)

    # 点击删除图标按钮
    def page_click_contacts_delete(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_delete))
        self.base_click(page.contacts_delete)

    # 点击删除页面弹框Cancel按钮
    def page_click_contacts_delete_ok(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_delete_ok))
        self.base_click(page.contacts_delete_ok)

    # 点击删除页面弹框OK按钮

    # 点击All标签
    def page_click_contacts_all_label(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_all_label))
        self.base_click(page.contacts_all_label)

    # 点击Pending Verification标签
    def page_click_contacts_pending_label(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_pending_label))
        self.base_click(page.contacts_pending_label)

    # 点击Verification Fail标签
    def page_click_contacts_fail_label(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_fail_label))
        self.base_click(page.contacts_fail_label)

    # 点击Verified标签
    def page_click_contacts_verified_label(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_verified_label))
        self.base_click(page.contacts_verified_label)

    # 点击Suspended标签
    def page_click_contacts_suspended_label(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_suspended_label))
        self.base_click(page.contacts_suspended_label)

    # 输入搜索值
    def page_input_contacts_search_value(self,search_value):
        log.info("[page_contacts]:对{}元素 输入搜索值{}操作".format(page.contacts_search_value, search_value))
        self.base_input(page.contacts_search_value, search_value)

    # 点击搜索按钮
    def page_click_contacts_search(self):
        log.info("[page_contacts]:正在执行{}元素点击操作".format(page.contacts_search))
        self.base_click(page.contacts_search)

    # 组合业务方法 新增客户直接调用
    def page_contacts_create_contact(self,create_name,create_email,create_number,create_address,create_notes):
        log.info("[page_contacts]:正在执行新增客户操作，姓名：{}，邮箱：{}，手机号码：{}，地址：{}，备注：{}".format(create_name,create_email,create_number,create_address,create_notes))
        self.page_click_contacts_new_contact()
        self.page_input_contacts_create_name(create_name)
        self.page_input_contacts_create_email(create_email)
        self.page_input_contacts_create_number(create_number)
        self.page_input_contacts_create_address(create_address)
        self.page_input_contacts_create_notes(create_notes)
        sleep(1)
        self.page_click_contacts_submit()
        sleep(5)

    def page_contacts_edit_contact_all(self,create_name,create_number,create_address,create_notes):
        log.info("[page_contacts]:正在执行新增客户操作，姓名：{}，手机号码：{}，地址：{}，备注：{}".format(create_name,create_number,create_address,create_notes))
        self.page_click_contacts_edit()
        self.page_input_contacts_create_name(create_name)
        self.page_input_contacts_create_number(create_number)
        self.page_input_contacts_create_address(create_address)
        self.page_input_contacts_create_notes(create_notes)
        sleep(1)
        self.page_click_contacts_submit()
        sleep(5)







