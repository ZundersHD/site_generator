import unittest
from markdown import split_nodes_delimiter
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_delimiter_middle(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        result_nodes = [TextNode("This is text with a ", TextType.TEXT), TextNode("code block", TextType.CODE), TextNode(" word", TextType.TEXT),]
        self.assertEqual(new_nodes, result_nodes)

        node = TextNode("This is text with a **bold** word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        result_nodes = [TextNode("This is text with a ", TextType.TEXT), TextNode("bold", TextType.BOLD), TextNode(" word", TextType.TEXT),]
        self.assertEqual(new_nodes, result_nodes)
    
    def test_delimiter_border(self):
        node = TextNode("This is text with a `code block`", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        result_nodes = [TextNode("This is text with a ", TextType.TEXT), TextNode("code block", TextType.CODE),]
        self.assertEqual(new_nodes, result_nodes)

        node = TextNode("`Code block` with a word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        result_nodes = [TextNode("Code block", TextType.CODE), TextNode(" with a word", TextType.TEXT),]
        self.assertEqual(new_nodes, result_nodes)

        node = TextNode("`Code block`", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        result_nodes = [TextNode("Code block", TextType.CODE),]
        self.assertEqual(new_nodes, result_nodes)
    
    def test_delimiter_multipass(self):
        node = TextNode("This is text with a `code block` word and a **bold** word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        end_nodes = split_nodes_delimiter(new_nodes, "**", TextType.BOLD)
        result_nodes = [TextNode("This is text with a ", TextType.TEXT), TextNode("code block", TextType.CODE), TextNode(" word and a ", TextType.TEXT), TextNode("bold", TextType.BOLD), TextNode(" word", TextType.TEXT),]
        self.assertEqual(end_nodes, result_nodes)
