import dlt




@dlt.table
def FactStream_stg():
    df = spark.readStream.table('spot_catalog.silver.FactStream')
    return df


dlt.create_streaming_table(
    name = 'FactStream'
)

dlt.create_auto_cdc_flow (

    target = 'FactStream',
    source = 'FactStream_stg',
    keys = ['stream_id'],
    sequence_by= 'stream_timestamp',
    stored_as_scd_type= 1,
    track_history_except_column_list=None,
    name=None,
    once=False

)