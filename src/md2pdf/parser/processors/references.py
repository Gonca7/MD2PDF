import re
from md2pdf.utils import slugify
from md2pdf.parser.ast import *

def extract_text(nodes) -> str:
    """Extract plain text from inline AST nodes."""
    result = []

    for node in nodes:
        if isinstance(node, (Text, InlineCode)):
            result.append(node.content)

        elif isinstance(node, Image):
            result.append(node.alt)

        elif isinstance(node, (
            Emphasis,
            Strong,
            Strikethrough,
            Link,
        )):
            result.append(extract_text(node.children))

    return "".join(result)


def assign_heading_ids(document: Document) -> None:
    """Assign unique IDs to every heading in the document."""

    used_ids = set()

    def process_blocks(blocks):
        for node in blocks:
            if isinstance(node, Heading):
                base = slugify(extract_text(node.children)) or "section"
                identifier = base
                counter = 1

                while identifier in used_ids:
                    identifier = f"{base}-{counter}"
                    counter += 1

                used_ids.add(identifier)
                node.id = identifier

            elif isinstance(node, BlockQuote):
                process_blocks(node.children)

            elif isinstance(node, ListBlock):
                for item in node.items:
                    process_blocks(item.children)

    process_blocks(document.children)