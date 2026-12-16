import unittest
from markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links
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
    
    def test_image(self):
        matches = extract_markdown_images("This is text with an ![](https://i.imgur.com/zjjcJKZ.png)")
        self.assertListEqual([("", "https://i.imgur.com/zjjcJKZ.png")], matches)

        text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        new_links = extract_markdown_images(text)
        result_links = [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")]
        self.assertEqual(new_links, result_links)

    def test_link(self):
        matches = extract_markdown_links("This is text with an [](https://www.boot.dev)")
        self.assertListEqual([("", "https://www.boot.dev")], matches)

        text = "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        new_images = extract_markdown_links(text)
        result_images = [("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")]
        self.assertEqual(new_images, result_images)
