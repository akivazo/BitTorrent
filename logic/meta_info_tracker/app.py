from bencoding import bdecode
import json

class MetaInfoParsingException(Exception):
    def __init__(self, path, m):
        super().__init__(f"Error happend when parsing the metainfo file: {path}:\n{m}")

class MetaInfoTracker:

    def __init__(self):
        self.__metainfo_files_parsed_data = []

    def parse_metainfo_file(self, path: str):
        try:
            metainfo_file_parsed_data = self.__parse_metainfo_file(path=path)
        except Exception as e:
            raise MetaInfoParsingException(path=path, m=str(e))
        self.__metainfo_files_parsed_data.append(metainfo_file_parsed_data)
        return metainfo_file_parsed_data
        


    def __parse_metainfo_file(self, path:str) -> dict:
        with open(path, "rb") as f:
            binary_content = f.read()
            parsed_content = bdecode(binary_content)
            return parsed_content