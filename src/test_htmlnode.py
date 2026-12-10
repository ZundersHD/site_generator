import unittest
from htmlnode import HTMLNode, LeafNode


class TestTextNode(unittest.TestCase):
    def test_empty(self):
        node = HTMLNode()
        self.assertEqual(node.tag, None)
        self.assertEqual(node.value, None)
        self.assertEqual(node.children, None)
        self.assertEqual(node.props, None)
    
    def test_tohtml(self):
        node = HTMLNode("p", "Some Text!", [HTMLNode()], {"href": "https://www.google.com", "target": "_blank",})
        with self.assertRaises(NotImplementedError):
            node.to_html()
    
    def test_propstohtml(self):
        node = HTMLNode("p", "Some Text!", [HTMLNode()], {"href": "https://www.google.com", "target": "_blank",})
        props = node.props_to_html()
        self.assertEqual(props, " href=\"https://www.google.com\" target=\"_blank\"")
    
    def test_leaf_tohtml(self):
        node = LeafNode(None, "")
        self.assertEqual(node.props, None)
        with self.assertRaises(ValueError):
            node.to_html()
        node1 = LeafNode(None, "Some Text!")
        self.assertIs(node1.to_html(), "Some Text!")
        node2 = LeafNode("p", "Some Text!")
        self.assertEqual(node2.to_html(), "<p>Some Text!</p>")
    
    def test_leaf_propstohtml(self):
        node = LeafNode("p", "Some Text!", {"href": "https://www.google.com", "target": "_blank",})
        props = node.props_to_html()
        self.assertEqual(props, " href=\"https://www.google.com\" target=\"_blank\"")

if __name__ == "__main__":
    unittest.main()