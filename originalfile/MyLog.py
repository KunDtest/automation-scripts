import logging
import os
import time
class MyLog():
    def __init__(self,logger=None):
        """
        指定保存日志的文件路径，日志级别，以及调用文件
        将日志存入到指定的文件中
        """
        # cur_path变量获得当前文件的绝对路径。
        cur_path = os.path.dirname(os.path.realpath(__file__))

        # log_path变量使用os.path.join()函数将文件夹名Logs与上层文件夹路径拼接而成，如果该路径不存在，则使用os.mkdir()函数创建一个新的文件夹。
        log_path = os.path.join(os.path.dirname(cur_path),f'Logs')
        if not os.path.exists(log_path):
            os.mkdir(log_path)

        # now_date变量获得当前日期，格式为YYYY-MM-DD。phone_log_path变量使用os.path.join()函数将文件夹名与当前日期拼接而成，如果该路径不存在，则使用os.mkdir()函数创建一个新的文件夹。
        now_date = time.strftime('%Y-%m-%d',time.localtime(time.time()))
        phone_log_path = os.path.join(os.path.dirname(cur_path),f'Logs\\{now_date}')
        if not os.path.exists(phone_log_path):
            os.mkdir(phone_log_path)
        # 创建一个名为logger的日志记录器，并将日志界别设置为INFO.
        self.logger = logging.getLogger(logger)
        self.logger.setLevel(logging.INFO)

        # 创建一个文件处理器（FileHandler）,用于将日志写入到文件中。new_time变量获得当前时间，格式为YYYYMMDD-HHMMSS。log_name变量使用os.path.join()函数将日志文件的完整路径与文件名拼接而成。文件处理器的日志级别被设置为INFO。
        now_time = time.strftime('%Y%m%d-%H%M%S',time.localtime(time.time()))
        log_name = os.path.join(phone_log_path,f'{now_time}.log')
        fh = logging.FileHandler(log_name,encoding="utf-8")
        fh.setLevel(logging.INFO)
        # 创建一个流处理器（StreamHandler)，用于将日志输出到控制台。流处理器的日志级别被设置为INFO。
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)

        # 定义了日志处理器的输出格式，该格式包括时间、日志级别、文件名、行号和具体日志消息等。
        formatter = logging.Formatter('%(asctime)s - %(levelname)s %(filename)s [line:%(lineno)d]： %(message)s')
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)
        # 将文件处理器和流处理器添加到日志记录器中
        self.logger.addHandler(fh)
        self.logger.addHandler(ch)

    def getLog(self):
        return self.logger


