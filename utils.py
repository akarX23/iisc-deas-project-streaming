import logging
from enum import Enum
from pyspark.sql.functions import udf
from pyspark.sql.types import StringType
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

nltk.download('punkt_tab')
nltk.download('stopwords')

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(filename='app.log', mode="w"),
        logging.StreamHandler()
    ],
)

logger = logging.getLogger()

logging.getLogger('py4j.clientserver').setLevel(logging.ERROR)

class KafkaTopics(Enum):
    SCRAPED_DATA = "scraped-data"
    PROCESSED_DATA = "processed-data"
    LABELLED_DATA = "labelled-data"

eng_stopwords = list(set(stopwords.words('english')))

@udf(returnType=StringType())
def remove_stopwords(text: str, stopwords: list[str]) -> str:
    if text is None:
        return ""
    words = word_tokenize(text)
    words = [word for word in words if word not in stopwords]
    return " ".join(words)