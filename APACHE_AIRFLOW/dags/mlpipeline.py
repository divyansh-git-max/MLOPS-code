from airflow import DAG
from airflow.operators.python import PythonOperator

from datetime import datetime

### Tasks


def preprocess_data():
    print("Task-1: Preprocess Data")

def train_model():
    print("Task-2: Training Model........")

def evaluate_model():
    print("Task-3: Evaluate Models....")




# Define the DaG

with DAG(
    'ml_pipeline',
    start_date=datetime(2025,1,1),
    schedule='@weekly'
) as dag:
    
    ##define the task
    preprocess=PythonOperator(task_id="preprocess_task",python_callable=preprocess_data)
    train=PythonOperator(task_id="train_task",python_callable=train_model)
    evaluate=PythonOperator(task_id="evaluate_task",python_callable=evaluate_model)


    # set the dependencies

    preprocess >> train >> evaluate

