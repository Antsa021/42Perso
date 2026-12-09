from abc import ABC, abstractmethod
from typing import Any
from typing import Protocol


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


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class DataStream:
    def __init__(self) -> None:
        self.processor: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processor.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element021 in stream:
            for processeur in self.processor:
                if processeur.validate(element021):
                    processeur.ingest(element021)
                    break
            else:
                print("DataStream error - Can’t process element in stream: "
                      f"{element021}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        for processeur2 in self.processor:
            nom = processeur2.__class__.__name__
            total = processeur2.total_reçu
            restant = total - processeur2.total_extrait
            print(f"{nom}: total {total} items processed, "
                  f"remaining {restant} on processor")
        if not self.processor:
            print("No processor found, no data")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for processeur3 in self.processor:
            data_export: list[tuple[int, str]] = []
            for data in range(nb):
                if not processeur3.stockage:
                    break
                data_sortie = processeur3.output()
                data_export.append(data_sortie)
            plugin.process_output(data_export)


class CSVPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV output :")
        export_final: list[str] = []
        for element115 in data:
            data_forme_final = element115[1]
            if ("," in data_forme_final or '"' in data_forme_final
                    or "\n" in data_forme_final or "\r" in data_forme_final):
                data_forme_final = data_forme_final.replace('"', '""')
                data_forme_final = '"' + data_forme_final + '"'
            export_final.append(data_forme_final)
        resultat = ",".join(export_final)
        print(resultat)


class JSONPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON output :")
        export_final: list[str] = []
        for element115 in data:
            valeur = element115[1]
            valeur = valeur.replace("\\", "\\\\")
            valeur = valeur.replace('"', '\\"')
            valeur = valeur.replace("\n", "\\n")
            valeur = valeur.replace("\r", "\\r")
            valeur = valeur.replace("\t", "\\t")
            valeur = valeur.replace("\b", "\\b")
            valeur = valeur.replace("\f", "\\f")
            data_forme_final = f'"item_{element115[0]}": "{valeur}"'
            export_final.append(data_forme_final)
        resultat = "{" + ", ".join(export_final) + "}"
        print(resultat)


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===")

    print("\nInitialize Data Stream...")
    ds = DataStream()
    ds.print_processors_stats()

    print("\nRegistering Processors")
    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    ds.register_processor(numeric)
    ds.register_processor(text)
    ds.register_processor(log)

    stream = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead"
            },
            {
                "log_level": "INFO",
                "log_message": "User wil is connected"
            }
        ],
        42,
        ["Hi", "five"]
    ]

    print(f"\nSend first batch of data on stream: {stream}")
    ds.process_stream(stream)
    ds.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    csv_plugin = CSVPlugin()
    ds.output_pipeline(3, csv_plugin)
    ds.print_processors_stats()

    stream2 = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {
                "log_level": "ERROR",
                "log_message": "500 server crash"
            },
            {
                "log_level": "NOTICE",
                "log_message": "Certificate expires in 10 days"
            }
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello"
    ]

    print(f"\nSend another batch of data: {stream2}")
    ds.process_stream(stream2)
    ds.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    json_plugin = JSONPlugin()
    ds.output_pipeline(5, json_plugin)
    ds.print_processors_stats()
