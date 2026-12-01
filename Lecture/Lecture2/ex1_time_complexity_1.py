# N개의 데이터의 합을 계산하는 프로그램 예제
import time

start_time = time.time() # 측정 시작

###

array = [3, 5, 1, 2, 4] # 5개의 데이터 (N = 5)
# 리스트 객체
summary = 0 # 합계를 저장할 변수

for x in array:
    summary += x

# 결과를 출력
print(summary)

###

end_time = time.time() # 측정 종료
print("time :", end_time - start_time) # 수행 시간 출력

# 수행 시간은 데이터 개수 N에 비례할 것임을 에측할 수 있음
# 시간 복잡도 : O(N)