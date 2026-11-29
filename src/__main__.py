import sys
from cli import Cli, Bad_argument, check_argument_validity
from cli import PATH, WRONG_PATH 
from llm_sdk import Small_LLM_Model
from torch import Tensor
import json

PROMPT_TEST = "{\n\t\"prompt\": \"Reverse the string 'hello'\",\n\t\"name\": \"fn_reverse_string\",\n\t\"parameters\": {\n\t\t\"s\": \"hello\"\n\t}\n}"

class Model(Small_LLM_Model):
    tokens_to_id: dict[str, int]
    id_to_token: dict[int , str]
    paths: PATH
    def __init__(self, flags: Cli):
        super().__init__()
        self.paths: PATH = PATH(flags)
        self.paths.token_path = self.get_path_to_tokenizer_file()
        self.paths.vocab_path = self.get_path_to_vocab_file()
        with open(self.paths.token_path) as f:
            self.tokens_to_id: dict[str, int] = json.load(f)['model']['vocab']
        self.id_to_token: dict[int, str] = dict(map(reversed, self.tokens_to_id.items()))
       
    def get_token_by_id(self, id: int) -> str:
        return self.id_to_token.get(id)

    def get_id_by_token(self, token: str) -> int:
        return (self.tokens_to_id.get(token))


if __name__ == "__main__":
    argv: list[str] = sys.argv
    try:
        flags: Cli = check_argument_validity(argv[1:])
        model = Model(flags)
        promt = model.encode(PROMPT_TEST).tolist()[0]
        for x in promt:
            print(model.get_token_by_id(x), end="")
        print()
    except (Bad_argument, WRONG_PATH) as e:
        print(e)

