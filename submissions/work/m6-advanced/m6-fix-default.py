from dataclasses import dataclass, field


@dataclass
class Cart:
    owner: str = ""
    items: list = field(default_factory=list)


c1 = Cart()
c1.items.append("pen")

c2 = Cart()

print(c1.items)  # ['pen']
print(c2.items)  # []
