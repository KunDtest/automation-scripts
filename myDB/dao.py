class DBHelper:
    def __init__(self,conn):
        self.conn = conn

    def query(self,sql):
        """
        查询数据
        :param sql: sql语句
        :return: 查询出信息
        """
        cursor = self.conn.cursor()
        cursor.execute(sql)
        result = cursor.fetchall()
        cursor.close()
        return result

    def insert(self,sql):
        """
        插入数据
        :param sql: 插入数据sql
        :return:
        """
        cursor = self.conn.cursor()
        cursor.execute(sql)
        self.conn.commit()
        cursor.close()

    def update(self,sql):
        """
        修改数据
        :param sql: 修改数据sql
        :return:
        """
        cursor = self.conn.cursor()
        cursor.execute(sql)
        self.conn.commit()
        cursor.close()

    def delete(self,sql):
        """
        删除数据
        :param sql: 删除数据sql
        :return:
        """
        cursor = self.conn.cursor()
        cursor.execute(sql)
        self.conn.commit()
        cursor.close()