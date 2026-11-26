memory = [1, "+", 2, "-", 4, "*", 7]

PC = 0
MAR = 0
MDR = None
CIR = None
ACC = 0

current_thing = None

while PC < len(memory):
    MAR = PC
    MDR = memory[MAR]
    CIR = MDR

    if type(CIR) == int:
        if current_thing == "+":
            ACC = ACC + CIR
        elif current_thing == "-":
            ACC = ACC - CIR
        elif current_thing == "*":
            ACC = ACC * CIR
        else:
            ACC = CIR
    elif type(CIR) == str:
        current_thing = CIR

    PC = PC + 1

print("Final result:", ACC)