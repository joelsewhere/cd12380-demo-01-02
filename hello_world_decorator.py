from airflow.sdk import dag, task

@dag
def hello_world_decorator():

    @task
    def task_1():

        print("Hello World!")

    @task
    def task_2():

        print("Hola Mundo!")

    task_1() >> task_2()

hello_world_decorator()