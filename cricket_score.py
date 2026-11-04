import numpy as np
print("="*55)
print("INDIA vs AUSTRALIA - ODI SERIES ANALYSERS")
print("="*55)
india_score = np.array([287,312,198,345,267,389,223,278,334])
australia_score = np.array([265,334,201,298,367,245,278,301,312])
match_labels = [f"match{i}" for i in range(1,11)]
print("\n RAW SCORECARD")
print(f"{'MATCH':<10}{'INDIA':>8}{'AUSTRALIA':>12} {'winner':>10}")
print("-"*42)

for i in range(len(india_score)):
    winner = "INDIA" if india_score[i] > australia_score[i] else "AUSTRALIA"
    print(f"{match_labels[i]:<10}{india_score[i]:>8}{australia_score[i]:>12} {winner:>10}")
print("\n INDIA_PERFORMANCE")
print("-" * 35)
print(f"average SCORE: {np.mean(india_score):.1f}")
print(f"HIGHEST SCORE: {np.max(india_score)} (match{np.argmax(india_score)+1})")
print(f"LOWEST SCORE: {np.min(india_score)} (match{np.argmin(india_score)+1})")
print(f"std deviation: {np.std(india_score):.1f} (consistency measure)")
print(f"total runs:{np.sum(india_score)}")
india_top3_score = np.sort(india_score)[::-1][:3]
india_top3_idx = np.argsort(india_score)[::-1][:3]
print(f"top 3 scores: {india_top3_score}")
print(f"in matches: {[f'match {i+1}' for i in india_top3_idx]}")
print("\n AUSTRALIA - PERFORMANCE STATS")
print("-" * 40)
print(f"average SCORE: {np.mean(australia_score):.1f}")
print(f"HIGHEST SCORE: {np.max(australia_score)} (match{np.argmax(australia_score)+1})")
print(f"LOWEST SCORE: {np.min(australia_score)} (match{np.argmin(australia_score)+1})")
print(f"std deviation: {np.std(australia_score):.1f}")
print(f"total runs:{np.sum(australia_score)}")
australia_top3_score = np.sort(australia_score)[::-1][:3]
australia_top3_idx = np.argsort(australia_score)[::-1][:3]
print(f"top 3 scores: {australia_top3_score}")
print(f"in matches: {[f'match {i+1}' for i in australia_top3_idx]}")
print("\n HEAD_TO_HEAD STATSRESULT")
print("-" * 40)
diff = india_score - australia_score
india_wins = np.sum(diff > 0)
australia_wins = np.sum(diff < 0)
biggest_win = np.max(np.abs(diff))
biggest_match = np.argmax(np.abs(diff)) + 1
print(f"INDIA wins: {india_wins} matches")
print(f"AUSTRALIA wins: {australia_wins} matches")
