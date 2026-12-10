

class State:

    state : int
    candidat: dict[int, str]
    def __init__(self, fcts: list[str], vocab: dict[str, int]):
        self.candidat = {}
        self.state = 0
        neg = -1
        for fct in fcts:
            for i in range(1,len(fct) + 1):
                if fct[:i] not in self.candidat:
                    id : int = vocab.get(fct[:i])
                    if id is None:
                        id = neg
                        neg -= 1
                    self.candidat.update({id: fct[:i]})
        
    def __str__(self):
        data = {x: self.candidat.get(x) for x in self.candidat if x > 0}
        return f"State: {self.state}\n{data}"