from datetime import datetime
from airflow import DAG
from airflow.decorators import task

with DAG(
    dag_id='math_sequence_with_task_flow_api',
    start_date=datetime(2025,1,1),
    schedule='@once',
    catchup=False

) as dag:
    
    @task
    def start_number():
        initial_val=10
        print(f"starting value {initial_val}")
        return initial_val
    
    @task
    def add_five(number):
        new_val=number+5
        print(f"value is {new_val}")
        return new_val
    
    @task
    def multiply_two(number):
        new_val=number*2
        print(f"value is {new_val}")
        return new_val
    
    @task
    def subtract_two(number):
        new_val=number-2
        print(f"value is {new_val}")
        return new_val
    
    @task
    def squaring_two(number):
        new_val=number**2
        print(f"value is {new_val}")
        return new_val
    
    # set the dependencies

    start_val=start_number()
    added_val=add_five(start_val)
    multiplied_val=multiply_two(added_val)
    subtracted_val=subtract_two(multiplied_val)
    squared_val=squaring_two(subtracted_val)


