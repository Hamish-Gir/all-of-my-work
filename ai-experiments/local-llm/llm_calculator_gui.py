from llama_cpp import Llama
import tkinter as tk

model_path = "/Users/hgirowetz2029/.lmstudio/models/lmstudio-community/SmolLM2-360M-Instruct-GGUF/SmolLM2-360M-Instruct-Q8_0.gguf"

llm = Llama(
    model_path=model_path,
    n_gpu_layers=-1,
    n_ctx=8192,
    verbose=True
)

def answer():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        oper = entry3.get()
    except ValueError:
        result_var.set("Result: Please enter valid numbers!")
        return

    user_input = f"what is the answer to {num1} {oper} {num2}"
    prompt = f"<|im_start|>user\n{user_input}<|im_end|>\n<|im_start|>assistant\n"

    response = llm(
        prompt,
        max_tokens=8192,
        stop=[]
    )

    result_text = response["choices"][0]["text"].strip()
    result_var.set(f"Result: {result_text}")

root = tk.Tk()
root.title("ai calculator")
root.geometry("400x600")
root.config(padx=20, pady=20)

label1 = tk.Label(root, text="First Number:", font=("Arial", 10))
label1.pack(anchor="w", pady=(5, 2))
entry1 = tk.Entry(root, font=("Arial", 12))
entry1.pack(fill="x", pady=(0, 10))

label2 = tk.Label(root, text="Second Number:", font=("Arial", 10))
label2.pack(anchor="w", pady=(5, 2))
entry2 = tk.Entry(root, font=("Arial", 12))
entry2.pack(fill="x", pady=(0, 20))

label3 = tk.Label(root, text="operand:", font=("Arial", 10))
label3.pack(anchor="w", pady=(5, 2))
entry3 = tk.Entry(root, font=("Arial", 12))
entry3.pack(fill="x", pady=(0, 20))

button = tk.Button(root, text="answer.", font=("Arial", 11, "bold"), command=answer, bg="#EE00FF", fg="black")
button.pack(fill="x", pady=10)

separator = tk.Frame(root, height=2, bd=1, relief="sunken")
separator.pack(fill="x", pady=10)

result_var = tk.StringVar()
result_var.set("Result: Waiting for input...")
result_label = tk.Message(root, textvariable=result_var, font=("Arial", 14, "bold"), fg="green")
result_label.pack(pady=10)

root.mainloop()