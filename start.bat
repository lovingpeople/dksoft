start "DAG" cmd /k uvicorn dk_dag:app --host 0.0.0.0 --port 8002 --reload --workers 4
start "DM" cmd /k uvicorn dk_dm:app --host 0.0.0.0 --port 8003 --reload --workers 4

# start "ASR" cmd /k uvicorn demo_asr:app --host 0.0.0.0 --port 8004 --reload --workers 4
# start "Orchestrator" cmd /k uvicorn demo_orchestrator:app --host 0.0.0.0 --port 8005 --reload --workers 4
# start "TTS" cmd /k uvicorn demo_orchestrator:app --host 0.0.0.0 --port 8006 --reload --workers 4
