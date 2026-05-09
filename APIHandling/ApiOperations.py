import requests as rq
from utility import logger as log

logger = log.LogApp(__file__)

def FechAPIData(apiURL):
    try:
        logger.info('Feching API data')
        request = rq.get(apiURL)
        logger.info('Get API data and return content in it')
        return request.content
    except Exception as e:
        logger.error(e)

