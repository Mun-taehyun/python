# requests
import requests as req
# POST GET PUT PATCH DELETE OPTIONS 제공

url = "http://api.aoikujira.com/time/get.php"         # 현재 시각 응답
resp = req.get(url)
text = resp.text                                      # 텍스트형식
print(text)                                           # 2025/12/03 12:49:02
bin = resp.content                                    # 바이너리 형식
print(bin)                                            # b'2025/12/03 12:49:02'

# 이미지 추출
# url = "https://img2.daumcdn.net/thumb/R658x0.q70/?fname=https://t1.daumcdn.net/news/202512/03/hankooki/20251203122916443ovzd.jpg"
# resp = req.get(url)                                   # 바이너리로 처리
# with open("src/crawling/child.jpg", "wb") as f:
#   f.write(resp.content)
# print("이미지 다운로드 끝")

# # Selenium                                임시 웹브라우저
# # 디자이너들이 디자인 확인용
# # 로그인처리 등의 JavaScript를 실행한 결과가 필요한 경우

# # 화면 캡처
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# import time
# options = webdriver.ChromeOptions()
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
# url = "https://www.naver.com"
# driver.set_window_size(1920, 1080)
# driver.get(url)
# time.sleep(3)
# driver.save_screenshot("src/crawling/naver.png")
# print("스크린샷 종료")

## 로그인 ##
# selenium 로그인 연습

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
from bs4 import BeautifulSoup as bs

options = webdriver.ChromeOptions()
options.add_argument("--window-size=1920,1080")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
wait = WebDriverWait(driver, 5)
url = "https://the-internet.herokuapp.com/login"

try:
  driver.get(url)
  # Element 명시적 대기
  wait.until(EC.presence_of_element_located((By.ID, "username")))
  wait.until(EC.presence_of_element_located((By.ID, "password")))
  wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button[type='submit']")))
  # 데이터 입력
  driver.find_element(By.ID, "username").send_keys("tomsmith")
  driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
  driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
  # 로그인 되면 뜨는 엘리멘트
  wait.until(EC.presence_of_element_located((By.ID, "flash")))
  time.sleep(0.2)

  #필요한 데이터 크롤링
  data = driver.page_source
  soup = bs(data, "html.parser")
  title = soup.select_one("div.example h2").get_text(strip=True)
  print("<<", title, ">>")
  content = soup.select_one("div.example h4.subheader").get_text(strip=True)
  print(content)
except Exception as e:
  print(e)
finally:
  driver.quit()

