import sys
from llama_cpp import Llama
import time
import random
from pathlib import Path

delay = 0
context = 50

model_path = str(Path(__file__).resolve().parent / "SmolLM2-360M-Instruct-Q8_0.gguf")

CONTEXT_SIZE = context

llm = Llama(
    model_path=model_path,
    n_gpu_layers=-1,
    n_ctx=CONTEXT_SIZE,
    verbose=False
)

pmt = "Hello!"
prompt = pmt

print(prompt, end="", flush=True)

while True:
    prompt_tokens = llm.tokenize(prompt.encode('utf-8'))

    if len(prompt_tokens) >= (CONTEXT_SIZE):
        keep_tokens = int(CONTEXT_SIZE * 0.1)
        truncated_text = llm.detokenize(prompt_tokens[-keep_tokens:]).decode('utf-8', errors='ignore')
        prompt = pmt + truncated_text
        print(f'{'\033[31m'}{truncated_text}{'\033[0m'} \n')

    stream = llm(
        prompt=prompt,
        max_tokens=context,
        stop=[],
        stream=True,         
        repeat_penalty=2,
        temperature= 1,
        frequency_penalty= 2,
        presence_penalty = 2,
        top_k=2,
        seed=random.randint(0,1000000)
    )
    
    chunk_text = ""
    for output in stream:
        token_text = output["choices"][0]["text"]
        
        if token_text:
            sys.stdout.write(token_text)
            sys.stdout.flush()
            chunk_text += token_text
            time.sleep(delay)

    if len(chunk_text.strip()) == 0:
        fillers = [" "]
        import random
        forced_filler = random.choice(fillers)
        sys.stdout.write(forced_filler)
        sys.stdout.flush()
        chunk_text += forced_filler

    prompt += chunk_text