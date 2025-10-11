from time import sleep
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
options = webdriver.ChromeOptions()
options.add_experimental_option('detach', True)

options=webdriver.ChromeOptions()
options.add_experimental_option('detach',True)


driver = webdriver.Chrome(options=options)
# 登录模块
url = "https://w3p-web.vercel.app/account/login"
driver.get(url)
driver.implicitly_wait(5)
driver.maximize_window()

# 输入邮箱地址
driver.find_element(By.ID, "email").send_keys("706952306@qq.com")


# 输入邮箱密码
driver.find_element(By.ID, "password").send_keys("DK3492947989dk#")

# 点击Sign In按钮
driver.find_element(By.CSS_SELECTOR,
                         "#__next > div > div > main > div > div > div > form > div:nth-child(4) > div > div > div > div > button").click()

# 输入2FA验证码
driver.find_element(By.CSS_SELECTOR,
                         "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(1)").send_keys("1")
driver.find_element(By.CSS_SELECTOR,
                         "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(2)").send_keys("2")
driver.find_element(By.CSS_SELECTOR,
                         "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(3)").send_keys("3")
driver.find_element(By.CSS_SELECTOR,
                         "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(4)").send_keys("4")
driver.find_element(By.CSS_SELECTOR,
                         "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(5)").send_keys("5")
driver.find_element(By.CSS_SELECTOR,
                         "#__next > div > div > main > div > div > div > div.flex.gap-3 > input:nth-child(6)").send_keys("6")
# Home模块
# 鼠标悬停
ActionChains(driver).move_to_element(
    driver.find_element(By.XPATH, "/html/body/div/div/div/header/ul/li[2]")).perform()

# 点击Invoice模块
driver.find_element(By.XPATH, "/html/body/div/div/div/header/ul/li[2]/span").click()

# Invoice模块
# 点击Now Invoice按钮
driver.find_element(By.CSS_SELECTOR,
                         "#__next > div > div > main > div > div.flex.items-center.gap-4.mb-6 > button > span").click()

# 点击选择联系人输入框
driver.find_element(By.XPATH,
                         '//*[@id="__next"]/div/div/main/div/div[2]/div/form/div[1]/div[1]/div/div[2]/div/div/div/input').click()

# 点击所选联系人
driver.find_element(By.CSS_SELECTOR,
                         "body > div:nth-child(25) > div > div.ant-modal-wrap > div > div.ant-modal-content > div > div.ant-table-wrapper.css-ggvuii > div > div > div > div > div > table > tbody > tr:nth-child(11) > td:nth-child(3)").click()


# 输入Reference值
driver.find_element(By.XPATH,
                     "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[1]/div[3]/div/div[2]/div/div/input").send_keys(123456)
sleep(1)

# 输入第一条Item值
# 输入描述
driver.find_element(By.XPATH,
         "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[2]/div/div/div/div/div/div/div/div/div/div/div[2]/table/tbody/tr[2]/td[2]/div/div/div/span/div/div/span/input").send_keys("test KYT1")

# 清空数量输入框
driver.find_element(By.XPATH,
        "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[2]/div/div/div/div/div/div/div/div/div/div/div[2]/table/tbody/tr[2]/td[3]/div/div/div/span/div/div/div/div[2]/input").send_keys(Keys.BACK_SPACE)
# 输入数量
driver.find_element(By.XPATH,
         "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[2]/div/div/div/div/div/div/div/div/div/div/div[2]/table/tbody/tr[2]/td[3]/div/div/div/span/div/div/div/div[2]/input").send_keys(10)

# 输入单价
driver.find_element(By.XPATH,
         "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[2]/div/div/div/div/div/div/div/div/div/div/div[2]/table/tbody/tr[2]/td[4]/div/div/div/span/div/div/div/div/div[2]/input").send_keys(50)

# 选择GST
driver.find_element(By.XPATH,
         '//*[@id="items"]/div/div[2]/table/tbody/tr[2]/td[5]/div/div/div/div/div/div/div/span[2]').click()
sleep(0.5)
driver.find_element(By.XPATH, '/html/body/div[3]/div/div/div[2]/div/div/div/div[3]/div').click()

# 点击添加New Item
driver.find_element(By.XPATH,
                         "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[2]/div/div/div/div/div/button").click()

# 输入第二条Item值
# 输入描述
driver.find_element(By.XPATH,
         "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[2]/div/div/div/div/div/div/div/div/div/div/div[2]/table/tbody/tr[3]/td[2]/div/div/div/span/div/div/span/input").send_keys("test KYT2")

# 清空数量输入框
driver.find_element(By.XPATH,
                         "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[2]/div/div/div/div/div/div/div/div/div/div/div[2]/table/tbody/tr[3]/td[3]/div/div/div/span/div/div/div/div[2]/input").send_keys(Keys.BACK_SPACE)

# 输入数量
driver.find_element(By.XPATH,
                         "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[2]/div/div/div/div/div/div/div/div/div/div/div[2]/table/tbody/tr[3]/td[3]/div/div/div/span/div/div/div/div[2]/input").send_keys(20)

# 输入单价
driver.find_element(By.XPATH,
                         "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[2]/div/div/div/div/div/div/div/div/div/div/div[2]/table/tbody/tr[3]/td[4]/div/div/div/span/div/div/div/div/div[2]/input").send_keys(25)

# 输入Notes信息
driver.find_element(By.XPATH,
                         "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[3]/div[1]/div[1]/div/div[2]/div/div/span/textarea").send_keys("This is testing！")

# 选择支付方式
# 1、选择FIAT方式（默认）

# # 选择Currency-USDC
# driver.find_element(By.XPATH,
#          "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[3]/div[1]/div[2]/div[2]/div/div[last()]/div/div/div/div/span[1]/input").click()
# sleep(0.5)
# driver.find_element(By.XPATH, '/html/body/div[4]/div/div/div[2]/div/div/div/div[1]/div').click()

# 选择Currency-USDT
driver.find_element(By.XPATH,
                         "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[3]/div[1]/div[2]/div[2]/div/div[last()]/div/div/div/div/span[1]/input").click()
sleep(0.5)
driver.find_element(By.XPATH, '/html/body/div[4]/div/div/div[2]/div/div/div/div[2]/div').click()

# 选择Bank Account
driver.find_element(By.XPATH,
                         "/html/body/div[1]/div/div/main/div/div[2]/div/form/div[3]/div[1]/div[2]/div[3]/div/div/div/div/div/div/div[2]/div/div/div/div/span[1]/input").click()
sleep(0.5)
driver.find_element(By.XPATH, '/html/body/div[5]/div/div/div[2]/div/div/div/div[3]/div').click()

# 点击Save&Close按钮
driver.find_element(By.XPATH, '//*[@id="__next"]/div/div/main/div/div[1]/button[1]/span').click()


if __name__ == '__main__':
    pytest.main()










