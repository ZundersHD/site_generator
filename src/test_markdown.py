import unittest
from markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_delimiter_middle(self):
        node = TextNode("Random TextType", TextType.CODE)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(new_nodes, [node])

        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        result_nodes = [TextNode("This is text with a ", TextType.TEXT), TextNode("code block", TextType.CODE), TextNode(" word", TextType.TEXT),]
        self.assertEqual(new_nodes, result_nodes)

        node = TextNode("This is text with a **bold** word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        result_nodes = [TextNode("This is text with a ", TextType.TEXT), TextNode("bold", TextType.BOLD), TextNode(" word", TextType.TEXT),]
        self.assertEqual(new_nodes, result_nodes)
    
    def test_delimiter_border(self):
        node = TextNode("Random TextType", TextType.CODE)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(new_nodes, [node])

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
        result_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" word", TextType.TEXT),
            ]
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

    def test_split_images(self):
        node = TextNode("Text not to be interacted with: [link](https://www.boot.dev)", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual(new_nodes, [node])

        node = TextNode("Random TextType", TextType.CODE)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(new_nodes, [node])

        node = TextNode("![image](https://i.imgur.com/zjjcJKZ.png)", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        result_nodes =  [TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),]
        self.assertListEqual(new_nodes, result_nodes)

        node = TextNode("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        result_nodes =  [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            TextNode(" and another ", TextType.TEXT),
            TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ]
        self.assertListEqual(new_nodes, result_nodes)

        node = TextNode("This is text with not an [image](https://i.imgur.com/zjjcJKZ.png) and the same as ![image](https://i.imgur.com/zjjcJKZ.png)", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        result_nodes =  [
            TextNode("This is text with not an [image](https://i.imgur.com/zjjcJKZ.png) and the same as ", TextType.TEXT),
            TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ]
        self.assertListEqual(new_nodes, result_nodes)

    def test_split_links(self):
        node = TextNode("Text not to be interacted with: ![image](https://i.imgur.com/zjjcJKZ.png)", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(new_nodes, [node])

        node = TextNode("Random TextType", TextType.CODE)
        new_nodes = split_nodes_link([node])
        self.assertListEqual(new_nodes, [node])

        node = TextNode("[link](https://www.boot.dev)", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        result_nodes =  [TextNode("link", TextType.LINK, "https://www.boot.dev"),]
        self.assertListEqual(new_nodes, result_nodes)

        node = TextNode("This is text with an [link](https://www.boot.dev) and another [second link](https://www.youtube.com/@bootdotdev)", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        result_nodes =  [
            TextNode("This is text with an ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://www.boot.dev"),
            TextNode(" and another ", TextType.TEXT),
            TextNode("second link", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
            ]
        self.assertListEqual(new_nodes, result_nodes)

        node = TextNode("This is text with not an ![link](https://www.boot.dev) and the same as [link](https://www.boot.dev)", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        result_nodes =  [
            TextNode("This is text with not an ![link](https://www.boot.dev) and the same as ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://www.boot.dev"),
            ]
        self.assertListEqual(new_nodes, result_nodes)

    def test_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        new_nodes = text_to_textnodes(text)
        result_nodes = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
            ]
        self.assertEqual(new_nodes, result_nodes)

        text = ""
        new_nodes = text_to_textnodes(text)
        result_nodes = []
        self.assertEqual(new_nodes, result_nodes)
