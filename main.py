class Singleton:
    # 생성한 인스턴스를 클래스 변수에 보관합니다.
    _instance = None

    def __new__(cls):
        # 첫 요청일 때만 새 객체를 만들고 상태를 초기화합니다.
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.counter = 0
        return cls._instance

    def increment(self):
        self.counter += 1


def main():
    first = Singleton()
    second = Singleton()

    # 값 비교가 아닌, 객체 자체의 동일성을 비교합니다.
    print("같은 인스턴스인가요?", first is second)
    print("변경 전 second.counter:", second.counter)

    first.increment()

    print("first로 증가시킨 후 second.counter:", second.counter)


if __name__ == "__main__":
    main()
