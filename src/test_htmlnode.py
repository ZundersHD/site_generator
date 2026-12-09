import unittest
from htmlnode import HTMLNode


class TestTextNode(unittest.TestCase):
    def test_empty(self):
        node = HTMLNode()
        self.assertEqual(node.tag, None)
        self.assertEqual(node.value, None)
        self.assertEqual(node.children, None)
        self.assertEqual(node.props, None)
    
    def test_tohtml(self):
        node = HTMLNode("<p>", "Some Text!", [HTMLNode()], {"href": "https://www.google.com", "target": "_blank",})
        with self.assertRaises(NotImplementedError):
            node.to_html()
    
    def test_propstohtml(self):
        node = HTMLNode("<p>", "Some Text!", [HTMLNode()], {"href": "https://www.google.com", "target": "_blank",})
        props = node.props_to_html()
        self.assertEqual(props, " href=\"https://www.google.com\" target=\"_blank\"")

if __name__ == "__main__":
    unittest.main()