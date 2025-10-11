# def read_txt(filename):
#     filepath = "../testData/" + filename
#     with open(filepath, "r", encoding="utf-8") as f:
#         return f.readlines()
#
#
# """
#     问题：读出来的不是预期需要的格式
# """
#
# if __name__ == '__main__':
#     print(read_txt("merchant_data.txt"))
#     print("--" * 60)
#     arrs1 = []
#     for data in read_txt("merchant_data.txt"):
#         arrs1.append(tuple(data.strip().split(",")))
#     print("arrs1为：", arrs1)  # [(), ()]
#     #
#     # arrs2 = []
    # for data in read_txt("calc.txt"):
    #     arrs2.append(data.strip().split(","))
    # print("arrs2为：", arrs2[1::])  # [[], []]

class CaseTxt(object):
    def __init__(self):
        pass
    def read_txt(self,filename):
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
if __name__ == '__main__':
    print(CaseTxt().read_txt("merchant_data.txt"))


