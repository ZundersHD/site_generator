import unittest
from blocks import markdown_to_blocks, BlockType, block_to_block_type


class TestTextNode(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

        md = """
	






        

Excessive Newlines, a Tab and Spaces
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks, ["Excessive Newlines, a Tab and Spaces"])

    def test_block_to_blocktype(self):
        tests = [
            ("# Heading", BlockType.HEADING),
            ("### Heading", BlockType.HEADING),
            ("#### Heading", BlockType.PARAGRAPH),
            ("```Codeblock```", BlockType.CODE),
            ("```Codeblock", BlockType.PARAGRAPH),
            ("``Codeblock``", BlockType.PARAGRAPH),
            ("`Codeblock`", BlockType.PARAGRAPH),
            ("```Codeblock````", BlockType.PARAGRAPH),
            (""">Quote 1
>Quote 2
> Quote 3""", BlockType.QUOTE),
            (""">>Quote 1
Quote 2""", BlockType.PARAGRAPH),
            (""">Quote 1
Quote 2""", BlockType.PARAGRAPH),
            ("""- Entry A
- Entry B""", BlockType.UNORDERED_LIST),
            ("""-- Entry A
Entry B""", BlockType.PARAGRAPH),
            ("""- Entry A
Entry B""", BlockType.PARAGRAPH),
            ("""1. Entry A
2. Entry B
3. Entry C""", BlockType.ORDERED_LIST),
            ("""1. Entry A
3. Entry B""", BlockType.PARAGRAPH),
            ("""2. Entry A
3. Entry B""", BlockType.PARAGRAPH),
            ("""1.. Entry A
Entry B""", BlockType.PARAGRAPH),
            ("""1. Entry A
Entry B""", BlockType.PARAGRAPH),
        ]
        for markdown, result in tests:
            new_type = block_to_block_type(markdown)
            self.assertEqual(new_type, result)
