import time
import serial

print("Arduino 원본 데이터 수신 테스트")

arduino = serial.Serial(
    port="COM5",
    baudrate=9600,
    timeout=3
)

try:
    # Arduino 재시작 대기
    time.sleep(3)

    print("Arduino 연결 상태:", arduino.is_open)
    print("원본 데이터 수신 시작!\n")

    for i in range(10):
        raw = arduino.readline()
        print(f"{i + 1}번째: {repr(raw)}")

finally:
    arduino.close()
    print("\nArduino 연결 종료")