# Create an e-voting system. 3 Candidates (3 lists), display votes and percentages after all votes are in (99 to signal all votes cast)
# a) candidate_a_votes = []
import os
candidate_a_votes = [1, "Name", 0]
candidate_b_votes = [2, "Name1", 0]
candidate_c_votes = [3, "Name2", 0]
vote = ""
while vote != 99:
    vote = input("who are you voting for? A, B, or C? ")
    if vote == "a" or vote == "A":
        candidate_a_votes[2] = candidate_a_votes[2] + 1
        os.system('clear')
    elif vote == "b" or vote == "B":
        candidate_b_votes[2] = candidate_b_votes[2] + 1
        os.system('clear')
    elif vote == "c" or vote == "C":
        candidate_c_votes[2] = candidate_c_votes[2] + 1
        os.system('clear')
    elif vote == "99":
        os.system('clear')
        break

print("results are in!")
print(f"{candidate_a_votes[1]} got {candidate_a_votes[2]} votes!")
print(f"{candidate_b_votes[1]} got {candidate_b_votes[2]} votes!")
print(f"{candidate_c_votes[1]} got {candidate_c_votes[2]} votes!")