# 파이썬 3.11 버전을 베이스로 사용
FROM python:3.11.6

# 컨테이너 내부의 작업 디렉토리 설정
WORKDIR /usr/src/app

# 현재 폴더(myDjango)의 모든 파일을 컨테이너로 복사
COPY . .

# 파이썬 패키지 설치
RUN pip install --upgrade pip
RUN pip install -r requirements.txt
CMD ["gunicorn", "myproject.wsgi:application", "--bind", "0.0.0.0:8000"]
