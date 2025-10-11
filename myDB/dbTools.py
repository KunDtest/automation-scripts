import mysql.connector
#数据库的操作
mydb = mysql.connector.connect(
    host = "test-database.chcfic7bne1e.us-east-2.rds.amazonaws.com",
    port = 3306,
    user = "admin",
    password = "cvtest2022",
    database = "w3p_invoice"
)
#
cursor = mydb.cursor()

def sel_data(invoiceNo):
    #构造查询数据的SQL语句
    sel_sql = "SELECT * FROM t_invoice WHERE invoice_no = '%s';"%invoiceNo
    cursor.execute(sel_sql)
    # 查询一个结果
    print(cursor.fetchone())
    print(cursor.fetchall())

# def del_data(goodsName):
#     #构造删除数据的SQL语句
#     del_sql = "DELETE FROM ecs_goods_activity WHERE act_name = '%s';"%goodsName
#     # print(del_sql)
#     cursor.execute(del_sql)
#     mydb.commit()
#     # print("删除了 {} 条数据。".format(cursor.rowcount))
sel_data(577)