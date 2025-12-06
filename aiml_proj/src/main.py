import os
import pickle

from load_rules import load_rules
from embed_rules import embed_rules
from retrieve import retrieve_similar_rules
from compliance import evaluate_compliance



RULE_PATH = "../data/rules.txt"
EMB_PATH = "../embeddings/rule_embeddings.pkl"



print(" Loading rules and embeddings...")


rules = load_rules(RULE_PATH)


if os.path.exists(EMB_PATH):
    try:
        with open(EMB_PATH, "rb") as f:
            data = pickle.load(f)
            embeddings = data["embeddings"]
            print("Loaded existing rule embeddings.")
    except Exception as e:
        print(" Embedding file corrupted. Regenerating...")
        embeddings = embed_rules(rules)
        with open(EMB_PATH, "wb") as f:
            pickle.dump({"embeddings": embeddings}, f)
else:
    print(" Embedding rules for the first time...")
    embeddings = embed_rules(rules)
    with open(EMB_PATH, "wb") as f:
        pickle.dump({"embeddings": embeddings}, f)
    print("Embeddings saved.")



print("\nEnter a contract clause to evaluate:")
user_clause = input("> ").strip()

if not user_clause:
    print(" Error: Clause cannot be empty.")
    exit()



print("\n Retrieving most relevant rule...")
top_rules = retrieve_similar_rules(user_clause, rules, embeddings, top_k=3)


print(" Evaluating compliance with Gemini model...")

result = evaluate_compliance(user_clause, top_rules)



print(" COMPLIANCE RESULT")


print(f"Status: {result.get('status')}")
print(f"Reason: {result.get('reason')}")
print(f"Suggested Clause: {result.get('suggested_clause')}")

print("\n Matched Rule")
matched = result.get("matched_rule")

if matched:
    print(f"Rule ID: {matched['rule']['id']}")
    print(f"Text: {matched['rule']['text']}")
    print(f"Similarity: {matched['similarity']:.3f}")
else:
    print("No rule matched.")


