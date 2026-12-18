

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks_raw = markdown.split("\n\n")
    blocks_strip = [s.strip() for s in blocks_raw]
    return list(filter(None, blocks_strip))

