# python 설치
# install python3.12

# 소스 파일 설치하기
# tar -xvf dksoft.tar

# 가상환경 만들기
mkdir venv
cd venv
python -m venv dksoft
dksoft\Scripts\activate
cd ..\dksoft
pip install -r requirements.txt

# 가상환경 패키지 보관하기
# pip freeze > requirements.txt

# 실행하기
start.bat

# Postman 설치
# Import postman\"DAG API.postman_collection.json"


