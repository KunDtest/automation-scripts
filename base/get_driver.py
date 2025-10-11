from selenium import webdriver
import page
class GetDriver:
    driver = None

    # 获取 driver
    # @classmethod
    def get_driver(self):
        if self.driver is None:
            self.driver = webdriver.Chrome()
            # 最大化浏览器
            self.driver.maximize_window()
            self.driver.implicitly_wait(3)
            # 打开 url
            self.driver.get(page.URL)
        # 返回 driver
        return self.driver

    # 关闭 driver
    # @classmethod
    def quit_driver(self):
        if self.driver:
            self.driver.quit()
            # 必须置空操作
            self.driver = None


if __name__ == '__main__':
    GetDriver().get_driver()