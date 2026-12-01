from pymonad.reader import Compose
from pymonad.tools import curry


@curry(3)
def tag(tag: str, attr: dict, content: str) -> str:
    return f"<{tag}{''.join([f' {entry[0]}="{entry[1]}"' for entry in attr.items()])}>{content}</{tag}>"


bold = tag("b")
italic = tag("i")


assert tag("b", {}, "string") == "<b>string</b>"
assert bold({}, "string") == "<b>string</b>"
assert italic({}, "string") == "<i>string</i>"


assert (
    tag("li", {"class": "list-group"}, "item 23")
    == '<li class="list-group">item 23</li>'
)
assert (
    tag("li", {"class": "list-group", "aria-label": "idk"}, "item 23")
    == '<li class="list-group" aria-label="idk">item 23</li>'
)
assert tag("li", {}, "item 23") == "<li>item 23</li>"

assert (
    Compose(bold()({})).then(italic()({"data-class": "my"})).then(bold()({}))("content")
    == '<b><i data-class="my"><b>content</b></i></b>'
)

# можно что-то можно с атрибутами придумать, но то уже шиза
