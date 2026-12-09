from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        self.stockage: list[str] = []
        self.total_reçu: int = 0
        self.total_extrait: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self.stockage:
            raise IndexError("Stockage vide")
        fifo = self.stockage.pop(0)
        rang_num = self.total_extrait
        self.total_extrait += 1
        return (rang_num, fifo)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return (True)
        elif isinstance(data, list):
            for element in data:
                if (not isinstance(element, (int, float))
                        or isinstance(element, bool)):
                    return (False)
            return (True)
        else:
            return (False)

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        elif isinstance(data, list):
            for element2 in data:
                nb_converti_str = str(element2)
                self.stockage.append(nb_converti_str)
                self.total_reçu += 1
        else:
            nb_converti_str = str(data)
            self.stockage.append(nb_converti_str)
            self.total_reçu += 1


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return (True)
        elif isinstance(data, list):
            for element3 in data:
                if not isinstance(element3, str):
                    return (False)
            return (True)
        else:
            return (False)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        elif isinstance(data, list):
            for element4 in data:
                self.stockage.append(element4)
                self.total_reçu += 1
        else:
            self.stockage.append(data)
            self.total_reçu += 1


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            for cle, element5 in data.items():
                if not isinstance(cle, str) or not isinstance(element5, str):
                    return (False)
            return (True)
        elif isinstance(data, list):
            for element6 in data:
                if not isinstance(element6, dict):
                    return (False)
                for cle, element7 in element6.items():
                    if (not isinstance(cle, str)
                            or not isinstance(element7, str)):
                        return (False)
            return (True)
        else:
            return (False)

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        elif isinstance(data, list):
            for element8 in data:
                if "log_level" in element8 and "log_message" in element8:
                    dic_converti_str = (f"{element8['log_level']}: "
                                        f"{element8['log_message']}")
                    self.stockage.append(dic_converti_str)
                    self.total_reçu += 1
                else:
                    dic_converti_str = str(element8)
                    self.stockage.append(dic_converti_str)
                    self.total_reçu += 1
        else:
            if "log_level" in data and "log_message" in data:
                dic_converti_str = (f"{data['log_level']}: "
                                    f"{data['log_message']}")
                self.stockage.append(dic_converti_str)
                self.total_reçu += 1
            else:
                dic_converti_str = str(data)
                self.stockage.append(dic_converti_str)
                self.total_reçu += 1


def main() -> None:
    print("=== Code Nexus - Data Processor ===")

    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    # NUMERIC PROCESSOR

    print("\nTesting Numeric Processor...")

    print(f"Trying to validate input '42': {numeric.validate(42)}")
    print(f"Trying to validate input 'Hello': {numeric.validate('Hello')}")

    print("Test invalid ingestion of string 'foo' without prior validation:")

    try:
        numeric.ingest("foo")
    except ValueError as error:
        print(f"Got exception: {error}")

    numbers: list[int | float] = [1, 2, 3, 4, 5]

    print(f"Processing data: {numbers}")
    numeric.ingest(numbers)

    print("Extracting 3 values...")

    for _ in range(3):
        rang, valeur = numeric.output()
        print(f"Numeric value {rang}: {valeur}")

    # TEXT PROCESSOR

    print("\nTesting Text Processor...")

    print(f"Trying to validate input 'Hello': {text.validate('Hello')}")
    print(f"Trying to validate input '42': {text.validate(42)}")

    messages = ["Hello", "Nexus", "World"]

    print(f"Processing data: {messages}")
    text.ingest(messages)

    print("Extracting 1 value...")

    rang, valeur = text.output()
    print(f"Text value {rang}: {valeur}")

    # LOG PROCESSOR

    print("\nTesting Log Processor...")

    logs = [
        {
            "log_level": "NOTICE",
            "log_message": "Connection to server"
        },
        {
            "log_level": "ERROR",
            "log_message": "Unauthorized access!!"
        }
    ]

    print(f"Trying to validate logs: {log.validate(logs)}")
    print(f"Trying to validate input 'Hello': {log.validate('Hello')}")

    print(f"Processing data: {logs}")
    log.ingest(logs)

    print("Extracting 2 values...")

    for _ in range(2):
        rang, valeur = log.output()
        print(f"Log entry {rang}: {valeur}")


if __name__ == "__main__":
    main()
