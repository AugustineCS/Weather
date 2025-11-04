Weather/fetch.py  ---                                                                       
Send api request and fetch data, the fetched data is stored in postgress tabel


Weather/transformation.py ---                                                                           
data is took from postgress tabel, some transformations is perfomed and pushed to another tabel

dags/weather_dag.py  ---                                                                        
The entire process is scheduled hourly by airflow
