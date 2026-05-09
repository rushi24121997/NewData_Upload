import pandas as pd
from utility import logger as log

logger = log.LogApp(__file__)

csvFile = 'NewsTitles.csv'
def ConvertIntoCSV(titles):
    try:
        df = pd.DataFrame(titles,columns=['Title'])
        logger.info("creating dataframe using Pandas")
        df = df.drop_duplicates(subset='Title')
        df.to_csv(csvFile, index=False)
        logger.info("dataframe saved into csv file")
        return csvFile
    except Exception as e:
        logger.error(e)



