from pymonad.tools import curry


@curry(2)
def tag(tag: str, content: str):
    return f"<{tag}>{content}</{tag}"


tag("b", "string")  # <b>string</b>


@curry(3)
def tag_3(tag: str, attr: dict, content: str) -> str:
    return f"<{tag}{''.join([f' {entry[0]}="{entry[1]}"' for entry in attr.items()])}>{content}</{tag}>"


tag_3("li", {"class": "list-group"}, "item 23")  # <li class="list-group">item 23</li>
tag_3(
    "li", {"class": "list-group", "aria-label": "idk"}, "item 23"
)  # <li class="list-group" aria-label="idk">item 23</li>
tag_3("li", {}, "item 23")  # <li>item 23</li>
