from pyspark.sql import SparkSession

class SparkHorrorPipeline:

    def __init__(self):
        self.spark = SparkSession.builder.appName("Horror").getOrCreate()

    def load(self, path):
        df = self.spark.read.csv(path, header=True)
        return df.filter(df.genre.contains("Horror"))