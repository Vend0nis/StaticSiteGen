import unittest

from block_markdown import BlockType, block_to_block_type, markdown_to_blocks


class TestInlineMarkdown(unittest.TestCase):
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

    def test_markdown_to_blocks_newlines(self):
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

    def test_block_to_block_type_heading(self):
        md = """
### This is a Heading
"""
        blocks = markdown_to_blocks(md)
        btypes = []
        for block in blocks:
            btypes.append(block_to_block_type(block))
        self.assertListEqual(btypes, [BlockType.HEADING])

    def test_block_to_block_type_code(self):
        md = """
```
This is code
```
"""
        blocks = markdown_to_blocks(md)
        btypes = []
        for block in blocks:
            btypes.append(block_to_block_type(block))
        self.assertListEqual(btypes, [BlockType.CODE])

    def test_block_to_block_type_quote(self):
        md = """
>This is a Quote
"""
        blocks = markdown_to_blocks(md)
        btypes = []
        for block in blocks:
            btypes.append(block_to_block_type(block))
        self.assertListEqual(btypes, [BlockType.QUOTE])

    def test_block_to_block_type_multiline_quote(self):
        md = """
>This is a Quote
>over multiple
>lines
"""
        blocks = markdown_to_blocks(md)
        btypes = []
        for block in blocks:
            btypes.append(block_to_block_type(block))
        self.assertListEqual(btypes, [BlockType.QUOTE])

    def test_block_to_block_types(self):
        block = "# heading"
        self.assertEqual(block_to_block_type(block), BlockType.HEADING)
        block = "```\ncode\n```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)
        block = "> quote\n> more quote"
        self.assertEqual(block_to_block_type(block), BlockType.QUOTE)
        block = "- list\n- items"
        self.assertEqual(block_to_block_type(block), BlockType.ULIST)
        block = "1. list\n2. items"
        self.assertEqual(block_to_block_type(block), BlockType.OLIST)
        block = "paragraph"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
