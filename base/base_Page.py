import time
from time import sleep
import page
from selenium.webdriver.support.wait import WebDriverWait
from base.get_logger import GetLogger

#获取log日志器
log = GetLogger().get_logger()

class Base:
    def __init__(self,driver):
        log.info("[base]:正在获取初始化driver对象:{}".format(driver))
        self.driver = driver

    # 查找元素方法 封装
    def base_find(self,loc,timeout=30,poll=0.5):
        log.info("[base]:正在定位：{}元素，默认定位超时时间为：{}".format(loc,timeout))
        # 使用显式等待 查找元素
        return WebDriverWait(self.driver,
                             timeout=timeout,
                             poll_frequency=poll).until(lambda x: x.find_element(*loc))

    # 点击元素方法 封装
    def base_click(self,loc):
        log.info("[base]:正在对：{}元素执行点击事件".format(loc))
        self.base_find(loc).click()

    def base_clear(self,loc):
        log.info("[base]:正在获取：{}元素".format(loc))
        # 获取元素
        el = self.base_find(loc)
        log.info("[base]:正在对：{}元素执行清空操作".format(loc))
        # 输入前 清空
        el.clear()

    # 输入元素方法 封装
    def base_input(self,loc,value):
        log.info("[base]:正在获取：{}元素".format(loc))
        # 获取元素
        el = self.base_find(loc)
        log.info("[base]:正在对：{}元素执行清空操作".format(loc))
        # 输入前 清空
        el.clear()
        log.info("[base]:正在给{}元素输入内容".format(loc,value))
        # 输入
        el.send_keys(value)

    # 获取文本信息方法 封装
    def base_get_text(self,loc):
        log.info("[base]:正在获取{}元素文本值".format(loc))
        return self.base_find(loc).text

    # 截图方法 封装
    def base_get_img(self):
        log.info("[base]:断言出错，调用截图")
        self.driver.get_screenshot_as_file("../image/{}.png".format(time.strftime("%Y_%m_%d %H_%M_%S")))

    # 判断元素是否存在方法 封装
    def base_element_is_exist(self,loc):
        try:
            self.base_find(loc,timeout=2)
            log.info("[base]:{}元素查找成功，存在页面".format(loc))
            return True # 代表元素存在
        except:
            log.info("[base]：{}元素查找失败，不存在当前页面".format(loc))
            return False

    # 回到首页(购物车、下订单、支付)都需要用到此方法
    def base_index(self):
        # 暂停2秒
        sleep(2)
        log.info("[base]：正在打开首页")
        self.driver.get(page.URL)

    # 切到frame表单方法 以元素属性切换
    def base_switch_frame(self,element):
        log.info("[base]:正在切换到frame表单")
        self.driver.switch_to.frame(element)

    # 回到默认目录方法
    def base_default_content(self):
        log.info("[base]:正在返回默认目录")
        self.driver.switch_to.default_content()

    # 切换窗口方法
    def base_switch_to_window(self,title):
        log.info("正在执行切换title值为：{}窗口".format(title))
        self.base_switch_to_window(self.base_get_title_handle(title))

    # 获取指定title页面的handle方法
    def base_get_title_handle(self,title):
        # 获取当前页面所有的handles
        handles = self.driver.window_handles
        # 遍历handles
        for handle in handles:
            log.info("正在遍历handles：{}-->{}".format(handle,handles))
            # 切换handle
            self.driver.switch_to.window(handle)
            log.info("切换：{}窗口".format(handle))
            # 获取当前页面title 并判断 是否等于 指定参数title
            log.info("条件成立！返回当前handle{}".format(handle))
            if self.driver.title == title:
                # 返回 handle
                return handle
