from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

# 1. 브라우저 띄우기 세팅
chrome_options = Options()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)

# 2. KCC 포탈 열기
driver.get("https://partnerhub.kccworld.co.kr/new/purOrder/purOrderList")

# 3. 인간과 컴퓨터의 협업 구간 (여기서 대기!)
input("로그인하고 납품등록 화면까지 들어간 뒤, 이 까만 터미널 창을 클릭하고 [엔터]를 치세요...")

print("엔터 확인 완료! 이제부터 자동 입력을 시작합니다.")
# --- 나중에 여기에 클릭 & 데이터 입력 코드가 들어갑니다 ---