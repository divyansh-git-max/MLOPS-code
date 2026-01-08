from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime 

## Task List
def start_number(**context):
    context['ti'].xcom_push(key='current_val',value=10)

def addition(**context):
    current_val = context['ti'].xcom_pull(key='current_val',task_ids='start_task')
    new_val=current_val+5
    context['ti'].xcom_push(key='current_val',value=new_val)
    print(f"addition task")

def multiplication(**context):
    current_val=context['ti'].xcom_pull(key='current_val',task_ids='add_task')
    new_val=current_val*2
    context['ti'].xcom_push(key='current_val',value=new_val)
    print(f"multiplication task")

def subtraction(**context):
    current_val=context['ti'].xcom_pull(key='current_val',task_ids='multiplication_task')
    new_val=current_val-2
    context['ti'].xcom_push(key='current_val',value=new_val)
    print(f"substraction task")

def square_number(**context):
    current_val=context['ti'].xcom_pull(key='current_val',task_ids='subtract_task')
    new_val=current_val**2
    context['ti'].xcom_push(key='current_val',value=new_val)
    print(f"squaring_the_number")

with DAG(
    dag_id='maths_sequence_dag',
    start_date=datetime(2025,1,1),
    schedule='@once'
) as dag:
    #Defining the task, task context, functionality
    start_task=PythonOperator(task_id='start_task',python_callable=start_number)
    add_task=PythonOperator(task_id='add_task',python_callable=addition)
    multiplication_task=PythonOperator(task_id='multiplication_task',python_callable=multiplication)
    subtract_task=PythonOperator(task_id='subtract_task',python_callable=subtraction)
    square_number_task=PythonOperator(task_id='square_number_task',python_callable=square_number)

    # set the dependencies
    start_task >> add_task >> multiplication_task >> subtract_task >> square_number_task