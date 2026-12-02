from dataclasses import dataclass
from datetime import timedelta

@dataclass
class Tratta:
    id: int
    id_stazione1: int
    id_stazione2: int
    distanza: float
    tipo: str
    durata: timedelta
    anno: int

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other):
        if isinstance(other, Tratta):
            return self.id == other.id
        return False