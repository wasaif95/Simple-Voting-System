votes = {
    "Ali":0,
    "sara":0,
    "Ahmed":0
}

while True:

    print("\nCandidates")

    for Candidate in votes:
        print(Candidate)

    vote = input("\nVote (or type done)")

    if vote.lower() == "done":
        break

    if vote in votes:
        votes[vote] += 1
        print("Vote recorded.")
    else:
        print("Candidate not found.")

print("\nResults")

for Candidate, count in votes.items():
    print(Candidate,":",count)
    

