

class State:

    state : int
    candidat: dict[int, str]
    tools: list[str]

    def __init__(self, fcts: list[str], vocab: dict[str, int]):
        self.tools = fcts
        self.candidats = {}
        self.state = 0
        neg = -1
        for fct in fcts:
            for i in range(1,len(fct) + 1):
                if fct[:i] not in self.candidats:
                    id : int = vocab.get(fct[:i])
                    if id is None:
                        id = neg
                        neg -= 1
                    self.candidats.update({id: fct[:i]})
        


    def consume(self, logit: str, vocab: dict[str, int]):
        self.state: int = len(logit)
        neg = -1
        new_candidats: dict[int, str] = {}
        for candidat in self.candidats:
            new_candidat = self.candidats.get(candidat)[self.state:]
            if new_candidat not in new_candidats and len(new_candidat) > 0:
                id: int = vocab.get(new_candidat)
                if id is None:
                    id = neg
                    neg -= 1
                new_candidats.update({id: new_candidat})
        self.candidats = new_candidats
        for x in self.candidats:
            print(self.candidats.get(x))

    def __str__(self):
        data = {x: self.candidats.get(x) for x in self.candidats if x > 0}
        return f"State: {self.state}\n{data}"