from enum import Enum
import re


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks_raw = markdown.split("\n\n")
    blocks_strip = [s.strip() for s in blocks_raw]
    return list(filter(None, blocks_strip))

def block_to_block_type(markdown_block: str) -> BlockType:
    if re.fullmatch(r"^#{1,3} {1}([^#\n]+)$", markdown_block, 2):
        return BlockType.HEADING
    elif re.fullmatch(r"^`{3}([^`]+)`{3}$", markdown_block):
        return BlockType.CODE
    elif all(re.fullmatch(r"^>{1} {0}([^\n]+)$", line) for line in markdown_block.splitlines()):
        return BlockType.QUOTE
    elif all(re.fullmatch(r"^-{1} {1}([^\n]+)$", line) for line in markdown_block.splitlines()):
        return BlockType.UNORDERED_LIST
    elif all(
        re.fullmatch(rf"^{number}\. ([^\n]+)$", line)
        for number, line in enumerate(markdown_block.splitlines(), 1)
    ):
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH
