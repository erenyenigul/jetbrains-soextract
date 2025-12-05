import logging

logger = logging.getLogger("soextract")

ch = logging.StreamHandler()

formatter = logging.Formatter('%(name)s | %(levelname)s | %(message)s')
ch.setFormatter(formatter)
logger.addHandler(ch)