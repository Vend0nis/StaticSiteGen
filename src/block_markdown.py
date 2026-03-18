import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOUTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(md_block: str) -> BlockType:

    #    if re.search(r"^[#]{1,6} ", md_block):
    #        return BlockType.HEADING
    #
    temp = md_block.split("\n")
    if md_block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if md_block.startswith("```\n") and md_block.endswith("```"):
        return BlockType.CODE

    #   is_heading = False
    #   heading_level = 1
    is_code = False
    is_ul = False
    is_ol = False
    ol_digit = 1
    # heading_line = temp[0][:7]
    # for chr in heading_line:
    #     if chr == "#" and heading_level <= 6:
    #         is_heading = True
    #         if temp[0][heading_level] == " ":
    #             break
    #     else:
    #         is_heading = False
    #     heading_level += 1
    # if is_heading:
    #     return BlockType.HEADING
    for line in temp:
        is_code = line[0] == ">"
        is_ul = line[0] == "-" and line[1] == " "
        is_ol = line[0].isdigit() and ol_digit == line[0] and line[1] == "."
        ol_digit += 1
    if is_code:
        return BlockType.QUOUTE
    if is_ul:
        return BlockType.UNORDERED_LIST
    if is_ol:
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH


def markdown_to_blocks(markdown: str) -> list[str]:
    split_blocks = markdown.split("\n\n")
    filtered_blocks = []
    for block in split_blocks:
        if block == "":
            continue
        filtered_blocks.append(block.strip())
    return filtered_blocks
