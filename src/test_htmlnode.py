import unittest

from htmlnode import HTMLNode


class TestTextNode(unittest.TestCase):
    def test_props_to_html1(self):
        node = HTMLNode(props = {
                            "href": "https://www.google.com",
                            "target": "_blank",
                        })
        
        result = ' href="https://www.google.com" target="_blank"'
        self.assertEqual(node.props_to_html(), result)

    def test_props_to_html2(self):
        node = HTMLNode(props = {})
        result = ''
        self.assertEqual(node.props_to_html(), result)

    def test_props_to_html3(self):
        node = HTMLNode()
        result = ''
        self.assertEqual(node.props_to_html(), result)


if __name__ == "__main__":
    unittest.main()