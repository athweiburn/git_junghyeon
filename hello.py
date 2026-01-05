# Git 연습용 예제 파일
# 작성자: athweiburn
# 날짜: 2026-01-05

def greet(name):
    """인사 메시지를 반환합니다."""
    return f"안녕하세요, {name}님! Git 형상관리를 시작합니다."

def add_numbers(a, b):
    """두 숫자를 더합니다."""
    return a + b

if __name__ == "__main__":
    # 인사 출력
    message = greet("정현")
    print(message)
    
    # 계산 결과 출력
    result = add_numbers(10, 20)
    print(f"10 + 20 = {result}")
