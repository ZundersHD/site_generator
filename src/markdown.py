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

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list: list[TextNode] = []
    for old_node in old_nodes:
        if old_node.text_type is not TextType.TEXT:
            new_list.append(old_node)
            continue
        work_text = old_node.text
        work_list = extract_markdown_images(work_text)
        if len(work_list) == 0:
            new_list.append(old_node)
            continue
        for i in range(0, len(work_list)):
            image_alt = work_list[i][0]
            image_link = work_list[i][1]
            match = re.escape("![" + image_alt + "](" + image_link + ")")
            sections = re.split(match, work_text, maxsplit=1)
            if sections[0] != "":
                new_list.append(TextNode(sections[0], TextType.TEXT))
            new_list.append(TextNode(image_alt, TextType.IMAGE, image_link))
            work_text = sections[1]
        if work_text != "":
            new_list.append(TextNode(work_text, TextType.TEXT))
    return new_list

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list: list[TextNode] = []
    for old_node in old_nodes:
        if old_node.text_type is not TextType.TEXT:
            new_list.append(old_node)
            continue
        work_text = old_node.text
        work_list = extract_markdown_links(work_text)
        if len(work_list) == 0:
            new_list.append(old_node)
            continue
        for i in range(0, len(work_list)):
            link_alt = work_list[i][0]
            link_link = work_list[i][1]
            match = r"(?<!!)" + re.escape("[" + link_alt + "](" + link_link + ")")
            sections = re.split(match, work_text, maxsplit=1)
            if sections[0] != "":
                new_list.append(TextNode(sections[0], TextType.TEXT))
            new_list.append(TextNode(link_alt, TextType.LINK, link_link))
            work_text = sections[1]
        if work_text != "":
            new_list.append(TextNode(work_text, TextType.TEXT))
    return new_list

def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
