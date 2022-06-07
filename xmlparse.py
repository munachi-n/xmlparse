import xml.etree.ElementTree as ET


class XMLParser:
    def __init__(self, file_path):
        self.file_path = file_path
        self.tree = ET.parse(file_path)
        self.root = self.tree.getroot()

    def find(self, tag):
        return self.root.find(tag)

    def find_all(self, tag):
        return self.root.findall(tag)

    def to_dict(self):
        return self._element_to_dict(self.root)

    @staticmethod
    def _element_to_dict(element):
        result = {}
        if element.attrib:
            result["@attributes"] = element.attrib
        if element.text and element.text.strip():
            if len(element) == 0:
                return element.text
            result["#text"] = element.text
        for child in element:
            child_data = XMLParser._element_to_dict(child)
            if child.tag in result:
                if not isinstance(result[child.tag], list):
                    result[child.tag] = [result[child.tag]]
                result[child.tag].append(child_data)
            else:
                result[child.tag] = child_data
        return result
