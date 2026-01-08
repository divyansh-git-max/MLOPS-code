from airflow import DAG
from airflow.providers.http.operators.http import SimpleHttpOperator
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.decorators import task
import pendulum


with DAG(
    dag_id='etlpipeline',
    start_date=pendulum.now().subtract(days=1),
    catchup=False,
    schedule='@daily'
) as dag:
    # create an etlpipeline [creating the table if it doesn't exist]
    @task
    def create_table():
        postgres_hook=PostgresHook(postgres_conn_id="my_postgres_connection")
        create_table_query="""
            CREATE TABLE IF NOT EXISTS apod_data (
                id SERIAL PRIMARY KEY,
                title VARCHAR(255),
                explanation TEXT,
                url TEXT,
                date DATE,
                media_type VARCHAR(50)
            );"""
        postgres_hook.run(create_table_query)

    # extract the data from the Nasa Api

    extract_apod=SimpleHttpOperator(
        task_id='extract_apod',
        http_conn_id='nasa_api', ## connection id defined in airflow in nasa api
        endpoint='planetary/apod', ## nasa api endpoint for APOD
        method='GET',
        data={"api_key":"{{ conn.nasa_api.extra_dejson.api_key }}"}, ## using the api key from the connection
        response_filter=lambda response:response.json()
    )
    # transform the data
    @task
    def transform_apod_data(response):
        apod_data={
            'title': response.get('title',''),
            'explanation': response.get('explanation',''),
            'url': response.get('url',''),
            'date': response.get('date',''),
            'media_type': response.get('media_type','')
        }
        return apod_data
    
    # load the data into pgsql
    @task
    def load_to_postgres(apod_data):
        postgres_hook=PostgresHook(postgres_conn_id="my_postgres_connection")
        insert_query="""
            INSERT INTO apod_data (title,explanation,url,date,media_type)
            VALUES (%s,%s,%s,%s,%s);"""
        postgres_hook.run(insert_query,parameters = (
            apod_data['title'],
            apod_data['explanation'],
            apod_data['url'],
            apod_data['date'],
            apod_data['media_type']
        ))

    # verify it in dbviewer

    # define the task dependencies
    create_table() >> extract_apod
    api_response=extract_apod.output  ## extract
    transformed_data=transform_apod_data(api_response)## transform
    load_to_postgres(transformed_data) #Load


    