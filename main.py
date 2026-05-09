from APIHandling import ApiOperations as apiOp
from jsonHandling import ConverIntoJson as jsonOp
from ConfigData import config as cfg
from csvHandling import csvOperations as csvOp
from DataBaseHandling import dataBaseOperatoins as dbOp
from utility import logger as log
import schedule
import time
from datetime import datetime, timedelta

logger = log.LogApp(__file__)
def main():
    try:
        today = datetime.now()
        print(today)
        yesterday = today - timedelta(days=1)
        url = f"https://newsapi.org/v2/everything?q=tesla&from={yesterday.strftime('%Y-%m-%d')}&sortBy=publishedAt&apiKey={cfg.APIKey}"
        print(url)
        logger.info("Get API URL")
        strData = apiOp.FechAPIData(url)
        logger.info("Get string data from API URL")
        jsData = jsonOp.convertStringToJson(strData)
        logger.info("Convert string data to Json format")
        titles =[jsData["title"] for jsData in jsData["articles"]]
        csvFile =  csvOp.ConvertIntoCSV(titles)
        logger.info("convert Json data into csv format")
        cur , conn = dbOp.DatabaseConnection()
        logger.info("Database Connection Created Successfully")
        dbOp.InsertIntoMysqlDatabase(cur, conn, csvFile)
        logger.info("Insert News Title Data into MySQL Database Successfully")
        logger.info("EXECUTION OF CODE COMPLETED")
        print("EXECUTION OF CODE COMPLETED")

    except Exception as e:
        logger.error(e)

if __name__ == '__main__':
    schedule.every(2).minutes.do(main)
    print("Scheduler started...")
    while True:
        schedule.run_pending()
        time.sleep(1)

