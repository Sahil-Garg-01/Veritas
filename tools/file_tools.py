from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


class FileReadInput(BaseModel):
    file_path: str = Field(default="news.txt", description="Path to file to read")


class FileReadTool(BaseTool):
    name: str = "Read File"
    description: str = "Reads the content of news.txt file"
    args_schema: Type[BaseModel] = FileReadInput

    def _run(self, file_path: str = "news.txt") -> str:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            return f"Error: File {file_path} not found"
        except Exception as e:
            return f"Error reading file: {str(e)}"


file_reader_tool = FileReadTool()
