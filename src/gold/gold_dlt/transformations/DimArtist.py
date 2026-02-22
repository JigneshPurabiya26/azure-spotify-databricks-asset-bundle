import dlt


@dlt.table
def dimArtist_stg():
    df = spark.readStream.table('spot_catalog.silver.dimArtist')
    return df


dlt.create_streaming_table(
    name = 'dimArtist'
)

dlt.create_auto_cdc_flow (

    target = 'dimArtist',
    source = 'dimArtist_stg',
    keys = ['artist_id'],
    sequence_by= 'updated_at',
    stored_as_scd_type= 2,
    track_history_except_column_list=None,
    name=None,
    once=False

)