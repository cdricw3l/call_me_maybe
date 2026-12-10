import sys
from call_me.cli import Cli, Bad_argument, check_argument_validity, ValidationError
from call_me.cli import PATH, WRONG_PATH 
from .llm_sdk.llm_sdk import Small_LLM_Model
import json
from call_me.state_machine.state import State

def json_loader(path: str):
    try:
        with open(path, 'r') as f:
            data = json.load(f)
            return data
    except FileNotFoundError:
        print(f"Error: file not found: {path}")
        sys.exit(1)
    except json.JSONDecodeError:
        print(f"Error: invalid JSON in file: {path}")
        sys.exit(1)

    
class Decoder():
    model: Small_LLM_Model
    vocab_path: str
    tokenizer_path: str
    vocab: dict[str, int]
    reverse_vocab: dict[int, str]
    vocab_size: int
    path: PATH

    def __init__(self, paths: PATH, model: Small_LLM_Model):
        self.model = model
        self.path = paths
        self.vocab_path = self.model.get_path_to_vocab_file()
        self.tokenizer_path = self.model.get_path_to_tokenizer_file()
        self.vocab = json_loader(self.vocab_path)
        self.vocab_size = len(self.vocab) 
        self.reverse_vocab = {self.vocab.get(x):x for x in self.vocab}
        assert(len(self.vocab) == len(self.reverse_vocab))

    def get_token_by_id(self, id: int) -> str | None:
        return (self.reverse_vocab.get(id))
    
    def get_id_by_token(self, token: str) -> int | None:
        return (self.vocab.get(token))



def main():
    argv: list[str] = sys.argv
    try:
        flags: Cli = check_argument_validity(argv[1:])
        model: Small_LLM_Model = Small_LLM_Model()
        paths: PATH = PATH(flags, model)
        decoder : Decoder = Decoder(paths, model)
        state: State = State(["fn_greet", "fn_reverse_string", "fn_add_numbers"], decoder.vocab)
        print(state)
        state.consume("fn", decoder.vocab)
        print(state)
        state.consume("_add", decoder.vocab)
        print(state)
    except (Bad_argument, WRONG_PATH) as e:
        print(e)



    