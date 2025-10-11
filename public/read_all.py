from originalfile.read_json import read_json

class Case(object):
    def __init__(self):
        pass
    def get_data_login(self,key):
        data = read_json("login.json")
        # print(data)
        """
        期望数据格式：[(1234, 1234, 2468), (1, 2, 3), (123445, 223265, 32626)]
        """
        list = []
        for n in data.values():
            # list.append((n["email"], n["pwd"], n["expectRes"]))
            list.append((n.get("email"),
                         n.get("pwd"),
                         n.get("expectRes")))
        return list
# case_login = Case().get_data_login()
# print(case_login)
