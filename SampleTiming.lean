-- Fixed inputs from sample.json. Server decode time is in microseconds.
-- Check the displayed seconds and llama.cpp decoding rate after the first token.
theorem tunedRate : ((348 - 1) * 100000000 + 23344928 / 2) / 23344928 = (1486 : Nat) := by decide
theorem tunedTime : (23344928 + 5000) / 10000 = (2334 : Nat) := by decide
theorem tunedCounts : 35 + 348 = (383 : Nat) := by decide
#print axioms tunedRate
#print axioms tunedTime
#print axioms tunedCounts
theorem baseRate : ((339 - 1) * 100000000 + 24994394 / 2) / 24994394 = (1352 : Nat) := by decide
theorem baseTime : (24994394 + 5000) / 10000 = (2499 : Nat) := by decide
theorem baseCounts : 35 + 339 = (374 : Nat) := by decide
#print axioms baseRate
#print axioms baseTime
#print axioms baseCounts
