from dataclasses import dataclass


@dataclass(order=True, frozen=True)
class Version:
    major: int
    minor: int
    patch: int

    @classmethod
    def parse(cls, text: str) -> "Version":
        parts = text.strip().split(".")
        if len(parts) != 3:
            raise ValueError(f"Invalid version string: {text!r}")
        return cls(int(parts[0]), int(parts[1]), int(parts[2]))

    def __str__(self) -> str:
        return f"{self.major}.{self.minor}.{self.patch}"


versions = [
    Version.parse("2.0.0"),
    Version.parse("1.9.10"),
    Version.parse("1.9.2"),
    Version.parse("1.10.0"),
]

print([str(v) for v in sorted(versions)])
print(max(versions))
print(Version.parse("1.10.0") > Version.parse("1.9.2"))
