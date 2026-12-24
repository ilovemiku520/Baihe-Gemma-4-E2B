def predictions : List Nat := [8, 813]
theorem timing : predictions.sum = 821 ∧ 70084248200 > 0 ∧ (70084248200 + 5000000) / 10000000 = 7008 ∧ (predictions.sum * 100000000000 + 70084248200 / 2) / 70084248200 = 1171 := by decide
#print axioms timing
