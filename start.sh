#nohup uvicorn dk_dag:app --host 0.0.0.0 --port 8002 --reload --workers 4 >> log/dk_log.log &
nohup uvicorn dk_dag:app --host 0.0.0.0 --port 8002 >> log/dk_log.log &
#nohup uvicorn dk_dm:app --host 0.0.0.0 --port 8003 --reload --workers 4 >> log/dk_log.log &
nohup uvicorn dk_dm:app --host 0.0.0.0 --port 8003 >> log/dk_log.log &
