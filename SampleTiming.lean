-- Measured inputs from Baihe single prompt.json. Units are microseconds for server timing and nanoseconds for client timing.
-- llama.cpp counts decoding steps after the first prompt-produced token.
theorem rateHundredths : ((405 - 1) * 100000000 + 47813151 / 2) / 47813151 = (845 : Nat) := by decide
theorem counts : 77 + 405 = (482 : Nat) := by decide
theorem timesHundredths :
  (47813151 + 5000) / 10000 = (4781 : Nat) ∧
  (546194 + 5000) / 10000 = (55 : Nat) ∧
  (3801910400 + 5000000) / 10000000 = (380 : Nat) ∧
  (48364888800 + 5000000) / 10000000 = (4836 : Nat) ∧
  (550294900 + 5000000) / 10000000 = (55 : Nat) := by decide
#print axioms rateHundredths
#print axioms counts
#print axioms timesHundredths
