from dataclasses import dataclass, field

@dataclass
class ChallengeFile:
    name: str
    url: str

@dataclass
class Challenge:
    id: int
    name: str
    category: str
    description: str
    value: int
    solves: int
    difficulty: str | None = None
    connection_info: str | None = None
    files: list[ChallengeFile] = field(default_factory=list)
    raw: dict = field(default_factory=dict)