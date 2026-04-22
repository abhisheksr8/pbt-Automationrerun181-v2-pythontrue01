from pyspark.sql import *
from pyspark.sql.functions import *
from pyspark.sql.types import *
from automationrerun181pbtno_v2pythontrue01.config.ConfigStore import *
from automationrerun181pbtno_v2pythontrue01.functions import *
from prophecy.utils import *
from automationrerun181pbtno_v2pythontrue01.graph import *

def pipeline(spark: SparkSession) -> None:
    df_s3_source_dataset = s3_source_dataset(spark)
    create_customer_lookup(spark, df_s3_source_dataset)
    df_execute_sql_query = execute_sql_query(spark, df_s3_source_dataset)
    df_customer_info_reformat = customer_info_reformat(spark, df_s3_source_dataset)
    df_pass_through_with_log = pass_through_with_log(spark, df_customer_info_reformat)

def main():
    spark = SparkSession.builder\
                .enableHiveSupport()\
                .appName("Automationrerun181PBT_v2_pythontrue01")\
                .getOrCreate()
    Utils.initializeFromArgs(spark, parse_args())
    spark.conf.set("prophecy.metadata.pipeline.uri", "pipelines/Automationrerun181PBTNo_v2-pythontrue01")
    spark.conf.set("spark.default.parallelism", "4")
    spark.conf.set("spark.sql.legacy.allowUntypedScalaUDF", "true")
    registerUDFs(spark)
    
    MetricsCollector.instrument(
        spark = spark,
        pipelineId = "pipelines/Automationrerun181PBTNo_v2-pythontrue01",
        config = Config
    )(
        pipeline
    )

if __name__ == "__main__":
    main()
