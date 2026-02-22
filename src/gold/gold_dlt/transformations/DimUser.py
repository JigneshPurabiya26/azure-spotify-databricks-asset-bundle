import dlt

expectations = {
    "rule_1":"user_id IS NOT NULL"
}

@dlt.table
@dlt.expect_all_or_drop(expectations)
def dimUser_stg():
    df = spark.readStream.table('spot_catalog.silver.dimuser')
    return df


dlt.create_streaming_table(
    name = 'dimUser',
    expect_all_or_drop=expectations
)

dlt.create_auto_cdc_flow (

    target = 'dimUser',
    source = 'dimUser_stg',
    keys = ['user_id'],
    sequence_by= 'updated_at',
    stored_as_scd_type= 2,
    track_history_except_column_list=None,
    name=None,
    once=False

)