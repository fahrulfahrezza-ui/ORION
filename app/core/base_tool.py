from abc import ABC, abstractmethod


class BaseTool(ABC):

    @abstractmethod
    def execute(self, intent: str, data: dict):
        """
        Menjalankan intent pada tool.
        """
        pass