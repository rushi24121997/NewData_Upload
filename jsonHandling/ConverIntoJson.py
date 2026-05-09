import json
from utility import logger as log

logger = log.LogApp(__file__)

def convertStringToJson(strData):
    try:
        jsData = json.loads(strData)
        logger.info("converted into json data")
        return jsData
    except Exception as e:
        logger.error(e)