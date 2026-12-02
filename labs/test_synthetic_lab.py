"""New AI-assisted offline synthetic regression example; not recovered research evidence."""
import html
import unittest


def render_text(value):
    if not isinstance(value, str):
        raise TypeError("text required")
    return html.escape(value, quote=True)

class Tests(unittest.TestCase):
    def test_markup_is_text(self):
        self.assertEqual(render_text("<b>demo</b>"), "&lt;b&gt;demo&lt;/b&gt;")
    def test_ampersand(self):
        self.assertEqual(render_text("a&b"), "a&amp;b")
    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            render_text(None)

if __name__ == "__main__":
    unittest.main()
