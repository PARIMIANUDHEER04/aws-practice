from pyflink.datastream import StreamExecutionEnvironment
from pyflink.table import EnvironmentSettings, TableEnvironment

def log_processing():
    env = StreamExecutionEnvironment.get_execution_environment()
    t_env = TableEnvironment.create(EnvironmentSettings.in_streaming_mode())

    t_env.execute_sql("""
        CREATE TABLE transactions (
            account_id STRING,
            amount INT,
            timestamp BIGINT
        ) WITH (
            'connector' = 'kinesis',
            'stream' = 'transactions-stream',
            'aws.region' = 'ap-south-1',
            'scan.stream.startup.mode' = 'LATEST',
            'format' = 'json'
        )
    """)

if __name__ == '__main__':
    log_processing()