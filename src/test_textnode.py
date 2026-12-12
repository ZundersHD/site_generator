import unittest
from textnode import TextNode, TextType, text_node_to_html_node


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        for type in TextType:
            url = "http://127.0.0.1:8888/test_picture"
            node = TextNode("This is a text node", type, url)
            node2 = TextNode("This is a text node", type, url)
            self.assertEqual(node, node2)
    
    def test_neq(self):
        type2 = None
        text = "This is a text node"
        text2 = "This was a text node"
        url = "http://127.0.0.1:8888/test_picture"
        url2 = "http://127.0.0.1:8888/test_picture2"
        for type in TextType:
            if type2 is None:
                type2 = type
                continue
            node = TextNode(text, type, url)
            node2 = TextNode(text, type2, url)
            self.assertNotEqual(node, node2)
        type = TextType.TEXT
        node = TextNode(text, type, url)
        node2 = TextNode(text2, type, url)
        self.assertNotEqual(node, node2)
        node = TextNode(text, type, url)
        node2 = TextNode(text, type, url2)
        self.assertNotEqual(node, node2)
    
    def test_url(self):
        node = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node.url, None)

        with self.assertRaises(Exception) as error:
            TextNode("This is a text node", TextType.LINK)
        self.assertEqual(str(error.exception), "TextType.LINK needs a URL defined")

        with self.assertRaises(Exception) as error:
            TextNode("This is a text node", TextType.IMAGE)
        self.assertEqual(str(error.exception), "TextType.IMAGE needs a URL defined")
    
    def test_htmltext(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

        node = TextNode("This is a text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is a text node")

        node = TextNode("This is a text node", TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, "This is a text node")

        node = TextNode("This is a text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is a text node")

        node = TextNode("This is a text node", TextType.LINK, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "This is a text node")
        self.assertEqual(html_node.props, {"href": "https://www.google.com",})

        node = TextNode("This is a text node", TextType.IMAGE, "https://www.google.com")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props, {"src": "https://www.google.com", "alt": "This is a text node",})

        with self.assertRaises(Exception) as error:
            node = TextNode("This is a text node", None) # pyright: ignore[reportArgumentType]
            html_node = text_node_to_html_node(node)
        self.assertEqual(str(error.exception), "Invalid TextType")

if __name__ == "__main__":
    unittest.main()