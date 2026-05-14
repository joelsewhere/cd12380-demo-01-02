from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator


def task_1_function():

    print("Hello World!")

def task_2_function():

    print("Hola Mundo!")

dag = DAG(dag_id="hello_world")

task_1_operator = PythonOperator(
    dag=dag,
    task_id="task_1",
    python_callable=task_1_function
    )

task_2_operator = PythonOperator(
    dag=dag,
    task_id="task_2",
    python_callable=task_2_function
    )

task_1_operator >> task_2_operator