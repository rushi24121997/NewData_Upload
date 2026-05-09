import csv
import pymysql
from ConfigData import config as cfg
from utility import logger as log

logger = log.LogApp(__file__)


def DatabaseConnection():
    try:
        conn = pymysql.connect(host=cfg.dbConfig['host'],
                               user=cfg.dbConfig['user'],
                               password=cfg.dbConfig['password'],
                               port=cfg.dbConfig['port'],
                               database=cfg.dbConfig['database'])
        logger.info('Connected to database')
        cur = conn.cursor()
        logger.info('Connected to cursor')
        return cur, conn
    except Exception as e:
        logger.error(e)

def InsertIntoMysqlDatabase(cur,conn,csvFile):
    try:
        logger.info('Read data from csv file')
        with open(csvFile, 'r',encoding = 'UTF-8') as fp:
            reader = csv.DictReader(fp)
            for row in reader:
                query = """insert ignore into NewsData (Title) values (%s)"""
                values = (row["Title"],)
                cur.execute(query,values)
                conn.commit()
            logger.info('Inserted data into MySQL database')
    except Exception as e:
        logger.error("Duplicate skipped: ", e)




