# 导包
import json

import yaml
from openpyxl import load_workbook
import os


class Case(object):
    def __init__(self):
        pass

    def read_get_excel(self,filename,excel_path=None,sheet_name=None):
        """获取Excel工作表"""
        if excel_path == None:
            current_path = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
            self.excel_path = current_path + '/testData/case_data.xlsx'
        else:
            self.excel_path = excel_path

        if sheet_name == None:
            self.sheet_name = "Sheet1"
        else:
            self.sheet_name = sheet_name

        # 打开工作表
        self.data = load_workbook(self.excel_path)
        self.sheet = self.data[self.sheet_name]
        """
        获取文件数据
        每一行数据一个list,所有的数据一个大list
        """
        rows = self.sheet.rows
        row_num = self.sheet.max_row
        col_num = self.sheet.max_column

        if row_num <= 1:
            print("总行数小于1，没有数据")
        else:
            case_all = []
            for row in rows:
                case = []
                for i in range(2,col_num):
                    case.append(row[i].value)
                case_all.append(case)
            return case_all[1:]
            # return case_all
    def read_get_json(self,filename, key):
        filepath = "../testData/" + filename
        # 新建空列表
        list = []
        # 获取文件流 并调用load
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        for data in json.loads(content).get(key):
            list.append(tuple(data.values())[1:])
        return list

    def read_get_txt(self,filename):
        file_path = "../testData/" + filename
        # 新建空列表
        list = []
        # 获取文件流 并调用load
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.readlines()
        for data in content:
            # list.append(tuple(data.strip().split(",")))
            list.append((data.strip().split(",")))
        return list

    def read_get_yaml(self,yamlName):
        projectPath = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        print(projectPath)
        yamlFile = os.path.join(projectPath,"testData",yamlName)
        with open(yamlFile,'r',encoding= 'utf-8') as f:
            res = f.read()
            return yaml.load(res,Loader=yaml.FullLoader)


if __name__ == '__main__':
    # print(Case().read_get_excel("case_data.xlsx",sheet_name="Login"))
    # print("--" * 60)

    # print(Case().read_get_json("merchant_data.json",'Login'))
    # print("--" * 60)
    # print(Case().read_get_json("merchant_data.json","Invoice"))
    # print("--" * 60)

    # print(Case().read_get_txt("merchant_data.txt"))
    # print("--" * 60)

    print(Case().read_get_yaml("login.yaml"))

