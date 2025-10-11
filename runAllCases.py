
import os,shutil
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.header import Header
import smtplib
import pytest


#定义发送邮件
def send_mail(reportName_path,fileName):
    #发件人
    sender = '706952306@qq.com'
    #收件人
    rec_lst = ";".join(['3812481836@qq.com'])

    f = open(reportName_path, 'rb').read()
    att = MIMEText(f, 'base64', 'utf-8')
    att["Content-Type"] = 'application/octet-stream'
    #附件名称
    att["Content-Disposition"] = 'attachment;filename='+fileName
    msgRoot = MIMEMultipart("related")
    #邮件标题
    msgRoot['Subject'] = Header('brtc-api自动化测试报告', 'utf-8')
    msgRoot['from'] = sender
    msgRoot['to'] = rec_lst
    #msgRoot['from'] = '发送邮件的邮箱用户名'
    #msgRoot['to'] = '接收邮件的邮箱用户名'
    msgRoot.attach(att)

    #使用QQ邮箱进行邮件发送
    try:
        smtp = smtplib.SMTP()
        smtp.connect('smtp.qq.com')
        smtp.login(sender, 'ctuqsndvacbvbfdb')
        smtp.sendmail(sender, rec_lst, msgRoot.as_string())
        #smtp.login('发送邮件的邮箱用户名', '邮箱的登录授权码')
        #smtp.sendmail('发送邮件的邮箱用户名', '接收邮件的邮箱用户名', msgRoot.as_string())
        smtp.quit()
        print("邮件发送成功！")
    except Exception as e:
        print("邮件发送失败！报错信息为：{}".format(e))

if __name__ == "__main__":
    # 构造项目完整路径
    projectPath = os.path.dirname(os.path.abspath(__file__))
    # print(projectPath)

    # 测试用例所在路径
    casedir = os.path.join(projectPath,"testCase")
    # print(casedir)
    # 切换到测试用例所在的路径
    os.chdir(casedir)

    # 刪除temp文件夹
    tempdir = os.path.join(projectPath,"temp")
    if os.path.isdir(tempdir):
        shutil.rmtree(tempdir)

    # 执行pytest单元测试，生成 Allure 报告需要的数据，并存放在 /temp 目录
    pytest.main(['-s', 'test_03_home.py','--alluredir','../temp/'])    # 执行测试用例中特定的测试文件

    # os.system("pytest --alluredir=../temp/")   执行测试用例夹中所有的测试文件

    # 生成测试报告
    os.system("allure generate ../temp -o ../reports --clean")

    # 获取测试报告的完整地址
    reportName_path = os.path.join(projectPath,"reports","index.html")
    # #定义测试报告的名字
    print(reportName_path)

    #发送邮件
    # send_mail(reportName_path,"index.html")










