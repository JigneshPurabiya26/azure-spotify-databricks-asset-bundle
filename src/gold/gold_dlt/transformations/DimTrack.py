import dlt


@dlt.table
def dimTrack_stg():
    df = spark.readStream.table('spot_catalog.silver.dimTrack')
    return df


dlt.create_streaming_table(
    name = 'dimTrack'
)

dlt.create_auto_cdc_flow (

    target = 'dimTrack',
    source = 'dimTrack_stg',
    keys = ['track_id'],
    sequence_by= 'updated_at',
    stored_as_scd_type= 2,
    track_history_except_column_list=None,
    name=None,
    once=False

)