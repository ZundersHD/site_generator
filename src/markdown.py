import re
from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_list: list[TextNode] = []
    for old_node in old_nodes:
        if old_node.text_type is not TextType.TEXT: # ignore nested inline delimiters
            new_list.append(old_node)
            continue
        work_list: list[str] = old_node.text.split(delimiter)
        if len(work_list) % 2 == 0:
            raise Exception("Delimiters not balaced")
        for i in range(0, len(work_list)):
            if i % 2 != 0:
                new_list.append(TextNode(work_list[i], text_type))
                continue
            if work_list[i] == "":
                continue
            new_list.append(TextNode(work_list[i], TextType.TEXT))
    return new_list

def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
