from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ULIST = "unordered_list"
    OLIST = "ordered_list"


def block_to_block_type(md_block: str) -> BlockType:

    lines = md_block.split("\n")
    if md_block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING

    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.CODE

    if md_block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE

    if md_block.startswith("-"):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.ULIST

    if md_block.startswith("1. "):
        ol_digit = 1
        for line in lines:
            if not line.startswith(f"{ol_digit}. "):
                return BlockType.PARAGRAPH
            ol_digit += 1
        return BlockType.OLIST

        return BlockType.QUOTE
    return BlockType.PARAGRAPH


def markdown_to_blocks(markdown: str) -> list[str]:
    split_blocks = markdown.split("\n\n")
    filtered_blocks = []
    for block in split_blocks:
        if block == "":
            continue
        filtered_blocks.append(block.strip())
    return filtered_blocks
