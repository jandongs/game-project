#013
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).parent / 'log.txt'  # game project 폴더의 log.txt

def log_record(i): #함수 만들고 로그로 찍혀서 파라미터 잡아둠
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f'{datetime.now()} : {i}\n')

def log_record_error(i):
    log_record(i)
        