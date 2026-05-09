import logging as log

def LogApp(fileName):
    log.basicConfig(level=10,filename='log.txt',filemode='w',
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    datefmt="%d-%b-%y %H:%M:%S %p")
    logger = log.getLogger(str(fileName).split('\\')[-1])
    return logger