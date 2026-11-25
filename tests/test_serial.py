
import time

from serial_utils import connect_arduino, read_sensor_data

print("Arduino FSR 4개 통신 테스트")

arduino = connect_arduino("COM5")

if arduino is None:
    print("Arduino 연결 실패")

else:
    print("센서 데이터 수신 시작!")
    print("종료하려면 Ctrl + C를 누르세요.\n")

    try:
        while True:
            data = read_sensor_data(arduino)

            if data is not None:
                print(
                    f"FSR1={data['fsr1']} | "
                    f"FSR2={data['fsr2']} | "
                    f"FSR3={data['fsr3']} | "
                    f"FSR4={data['fsr4']} | "
                    f"TOTAL={data['total']}"
                )

            time.sleep(0.1)

    except KeyboardInterrupt:
        print("\n테스트 종료")

    finally:
        arduino.close()
        print("Arduino 연결 종료")
