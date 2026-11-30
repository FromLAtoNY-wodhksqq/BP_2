# 11주차 실습: Python Singleton 패턴

여러 변수가 하나의 인스턴스를 공유하는지 객체 동일성 비교와 카운터 변경으로 확인합니다.

## 언어 및 실행 환경

- 선택 언어: Python
- 실행 확인 버전: Python 3.14.3
- 별도의 외부 패키지 설치 없이 실행할 수 있습니다.
- 과제 기준인 단일 프로세스·단일 스레드 환경에서 실행합니다.

## 파일 구성

- main.py: Singleton 클래스와 동일 인스턴스 및 상태 공유 확인 코드
- README.md: 실행 방법, 실행 결과, 구현 설명

## 실행 방법

터미널에서 저장소를 내려받고 해당 폴더로 이동한 뒤 실행합니다.

```bash
git clone https://github.com/FromLAtoNY-wodhksqq/BP_2.git
cd BP_2
python3 --version
python3 main.py
```

Windows에서 python3 명령을 사용할 수 없다면 Python 3이 설치된 환경에서 py -3 main.py로 실행합니다.

## 실행 결과

Python 3.14.3에서 python3 main.py를 실행한 실제 결과입니다.

```text
같은 인스턴스인가요? True
변경 전 second.counter: 0
first로 증가시킨 후 second.counter: 1
```

first is second는 두 변수의 값이 같은지가 아니라 같은 객체를 가리키는지를 확인합니다.
또한 first.increment()를 호출한 뒤 second.counter가 1로 출력되는 것을 확인했습니다.

## 구현 설명

인스턴스는 Singleton 클래스의 \_instance 변수에 저장해 뒀습니다. Singleton()을 처음 호출하면 \_\_new\_\_에서 객체를 새로 만들고 카운터를 0으로 초기화합니다. 그다음부터는 저장해 둔 객체를 그대로 반환하기 때문에, Singleton()을 또 호출해도 인스턴스가 새로 생기지 않습니다.

실제로 first is second를 출력해 보면 True가 나와서, 두 변수가 같은 객체를 가리키고 있는 걸 확인할 수 있습니다. 또 first로 카운터를 증가시킨 뒤 second로 읽어도 1이 나옵니다. 결국 변수 이름만 두 개이고, 인스턴스 하나와 그 상태를 같이 쓰는 구조입니다.
