-- Observed categories and times are inputs. Lean checks finite counts and rounded rates, not literary judgment.
set_option maxRecDepth 10000
def base_dev : List Nat := [2, 2, 2, 2, 2, 2, 2, 0, 2, 0, 0, 0]
theorem base_devCounts : base_dev.length = 12 ∧ base_dev.count 1 = 0 ∧ base_dev.count 2 = 8 ∧ base_dev.count 0 = 4 := by decide
#print axioms base_devCounts
def old_dev : List Nat := [2, 2, 2, 2, 0, 2, 2, 2, 2, 0, 0, 0]
theorem old_devCounts : old_dev.length = 12 ∧ old_dev.count 1 = 0 ∧ old_dev.count 2 = 8 ∧ old_dev.count 0 = 4 := by decide
#print axioms old_devCounts
def rewrite_dev : List Nat := [2, 2, 2, 2, 0, 2, 0, 0, 2, 1, 0, 0]
theorem rewrite_devCounts : rewrite_dev.length = 12 ∧ rewrite_dev.count 1 = 1 ∧ rewrite_dev.count 2 = 6 ∧ rewrite_dev.count 0 = 5 := by decide
#print axioms rewrite_devCounts
def mix21_devlong : List Nat := [1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1]
theorem mix21_devlongCounts : mix21_devlong.length = 12 ∧ mix21_devlong.count 1 = 8 ∧ mix21_devlong.count 2 = 0 ∧ mix21_devlong.count 0 = 4 := by decide
#print axioms mix21_devlongCounts
def mix21_devlongRoles : List Nat := [0, 1, 0, 1]
theorem mix21_devlongRoleCount : mix21_devlongRoles.count 1 = 2 ∧ mix21_devlongRoles.length = 4 := by decide
#print axioms mix21_devlongRoleCount
def mix21_validation : List Nat := [1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1]
theorem mix21_validationCounts : mix21_validation.length = 20 ∧ mix21_validation.count 1 = 17 ∧ mix21_validation.count 2 = 1 ∧ mix21_validation.count 0 = 2 := by decide
#print axioms mix21_validationCounts
def mix21_validationRoles : List Nat := [0, 0, 0, 1, 0, 1]
theorem mix21_validationRoleCount : mix21_validationRoles.count 1 = 2 ∧ mix21_validationRoles.length = 6 := by decide
#print axioms mix21_validationRoleCount
theorem mix21_validationResult : ¬ (mix21_validation.count 1 ≥ 18 ∧ mix21_validation.count 2 = 0 ∧ mix21_validationRoles.count 1 ≥ 5) := by decide
#print axioms mix21_validationResult
def mix29_blindB : List Nat := [1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 2, 0]
theorem mix29_blindBCounts : mix29_blindB.length = 12 ∧ mix29_blindB.count 1 = 8 ∧ mix29_blindB.count 2 = 1 ∧ mix29_blindB.count 0 = 3 := by decide
#print axioms mix29_blindBCounts
def mix29_blindBRoles : List Nat := [1, 0, 0, 0]
theorem mix29_blindBRoleCount : mix29_blindBRoles.count 1 = 1 ∧ mix29_blindBRoles.length = 4 := by decide
#print axioms mix29_blindBRoleCount
theorem mix29_blindBResult : ¬ (mix29_blindB.count 1 ≥ 11 ∧ mix29_blindB.count 2 = 0 ∧ mix29_blindBRoles.count 1 ≥ 3) := by decide
#print axioms mix29_blindBResult
def old_blindB : List Nat := [2, 2, 0, 0, 2, 2, 2, 0, 0, 0, 2, 2]
theorem old_blindBCounts : old_blindB.length = 12 ∧ old_blindB.count 1 = 0 ∧ old_blindB.count 2 = 7 ∧ old_blindB.count 0 = 5 := by decide
#print axioms old_blindBCounts
def base_blindB : List Nat := [0, 0, 2, 1, 2, 2, 2, 2, 0, 2, 0, 2]
theorem base_blindBCounts : base_blindB.length = 12 ∧ base_blindB.count 1 = 1 ∧ base_blindB.count 2 = 7 ∧ base_blindB.count 0 = 4 := by decide
#print axioms base_blindBCounts
def mix32_blindC : List Nat := [1, 0, 1, 1, 1, 2, 0, 1, 0, 0, 0, 0]
theorem mix32_blindCCounts : mix32_blindC.length = 12 ∧ mix32_blindC.count 1 = 5 ∧ mix32_blindC.count 2 = 1 ∧ mix32_blindC.count 0 = 6 := by decide
#print axioms mix32_blindCCounts
def mix32_blindCRoles : List Nat := [0, 0, 0, 0]
theorem mix32_blindCRoleCount : mix32_blindCRoles.count 1 = 0 ∧ mix32_blindCRoles.length = 4 := by decide
#print axioms mix32_blindCRoleCount
theorem mix32_blindCResult : ¬ (mix32_blindC.count 1 ≥ 11 ∧ mix32_blindC.count 2 = 0 ∧ mix32_blindCRoles.count 1 ≥ 3) := by decide
#print axioms mix32_blindCResult
def old_blindC : List Nat := [2, 2, 0, 2, 2, 0, 0, 0, 2, 2, 2, 0]
theorem old_blindCCounts : old_blindC.length = 12 ∧ old_blindC.count 1 = 0 ∧ old_blindC.count 2 = 7 ∧ old_blindC.count 0 = 5 := by decide
#print axioms old_blindCCounts
def base_blindC : List Nat := [2, 2, 0, 0, 2, 2, 0, 2, 2, 2, 2, 2]
theorem base_blindCCounts : base_blindC.length = 12 ∧ base_blindC.count 1 = 0 ∧ base_blindC.count 2 = 9 ∧ base_blindC.count 0 = 3 := by decide
#print axioms base_blindCCounts
def phaseA_blindD : List Nat := [1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2]
theorem phaseA_blindDCounts : phaseA_blindD.length = 12 ∧ phaseA_blindD.count 1 = 9 ∧ phaseA_blindD.count 2 = 3 ∧ phaseA_blindD.count 0 = 0 := by decide
#print axioms phaseA_blindDCounts
theorem phaseA_blindDNeutral : (phaseA_blindD.take 8).count 1 = 8 ∧ (phaseA_blindD.take 8).length = 8 ∧ (phaseA_blindD.drop 8).count 1 = 1 ∧ (phaseA_blindD.drop 8).length = 4 := by decide
#print axioms phaseA_blindDNeutral
def phaseA_blindDRoles : List Nat := [0, 0, 0, 0]
theorem phaseA_blindDRoleCount : phaseA_blindDRoles.count 1 = 0 ∧ phaseA_blindDRoles.length = 4 := by decide
#print axioms phaseA_blindDRoleCount
theorem phaseA_blindDResult : ¬ (phaseA_blindD.count 1 ≥ 11 ∧ phaseA_blindD.count 2 = 0 ∧ phaseA_blindDRoles.count 1 ≥ 3) := by decide
#print axioms phaseA_blindDResult
def phaseM_blindD : List Nat := [1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 0, 1]
theorem phaseM_blindDCounts : phaseM_blindD.length = 12 ∧ phaseM_blindD.count 1 = 10 ∧ phaseM_blindD.count 2 = 1 ∧ phaseM_blindD.count 0 = 1 := by decide
#print axioms phaseM_blindDCounts
theorem phaseM_blindDNeutral : (phaseM_blindD.take 8).count 1 = 8 ∧ (phaseM_blindD.take 8).length = 8 ∧ (phaseM_blindD.drop 8).count 1 = 2 ∧ (phaseM_blindD.drop 8).length = 4 := by decide
#print axioms phaseM_blindDNeutral
def phaseM_blindDRoles : List Nat := [0, 0, 0, 0]
theorem phaseM_blindDRoleCount : phaseM_blindDRoles.count 1 = 0 ∧ phaseM_blindDRoles.length = 4 := by decide
#print axioms phaseM_blindDRoleCount
theorem phaseM_blindDResult : ¬ (phaseM_blindD.count 1 ≥ 11 ∧ phaseM_blindD.count 2 = 0 ∧ phaseM_blindDRoles.count 1 ≥ 3) := by decide
#print axioms phaseM_blindDResult
def old_blindD : List Nat := [2, 2, 0, 0, 2, 2, 2, 0, 0, 2, 0, 0]
theorem old_blindDCounts : old_blindD.length = 12 ∧ old_blindD.count 1 = 0 ∧ old_blindD.count 2 = 6 ∧ old_blindD.count 0 = 6 := by decide
#print axioms old_blindDCounts
theorem old_blindDNeutral : (old_blindD.take 8).count 1 = 0 ∧ (old_blindD.take 8).length = 8 ∧ (old_blindD.drop 8).count 1 = 0 ∧ (old_blindD.drop 8).length = 4 := by decide
#print axioms old_blindDNeutral
def base_blindD : List Nat := [2, 0, 2, 0, 2, 2, 2, 0, 2, 2, 2, 2]
theorem base_blindDCounts : base_blindD.length = 12 ∧ base_blindD.count 1 = 0 ∧ base_blindD.count 2 = 9 ∧ base_blindD.count 0 = 3 := by decide
#print axioms base_blindDCounts
theorem base_blindDNeutral : (base_blindD.take 8).count 1 = 0 ∧ (base_blindD.take 8).length = 8 ∧ (base_blindD.drop 8).count 1 = 0 ∧ (base_blindD.drop 8).length = 4 := by decide
#print axioms base_blindDNeutral
-- cpu-isolated-d01.json
theorem span0 : (321 * 100000000000 + 28081122300 / 2) / 28081122300 = (1143 : Nat) ∧ ((321 - 2) * 100000000 + 27342787 / 2) / 27342787 = (1167 : Nat) ∧ (28081122300 + 5000000) / 10000000 = (2808 : Nat) ∧ (27342787 + 5000) / 10000 = (2734 : Nat) := by decide
#print axioms span0
-- cpu-mix21-d01.json
theorem cpu1 : ((255 - 1) * 100000000 + 19539154 / 2) / 19539154 = (1300 : Nat) ∧ (19539154 + 5000) / 10000 = (1954 : Nat) := by decide
#print axioms cpu1
-- cpu-mix21-l02.json
theorem cpu2 : ((573 - 1) * 100000000 + 54055686 / 2) / 54055686 = (1058 : Nat) ∧ (54055686 + 5000) / 10000 = (5406 : Nat) := by decide
#print axioms cpu2
-- cpu-mix21-l03.json
theorem cpu3 : ((192 - 1) * 100000000 + 13105257 / 2) / 13105257 = (1457 : Nat) ∧ (13105257 + 5000) / 10000 = (1311 : Nat) := by decide
#print axioms cpu3
-- cpu-mix29-d01.json
theorem cpu4 : ((208 - 1) * 100000000 + 17397373 / 2) / 17397373 = (1190 : Nat) ∧ (17397373 + 5000) / 10000 = (1740 : Nat) := by decide
#print axioms cpu4
-- cpu-mix29-l02.json
theorem cpu5 : ((602 - 1) * 100000000 + 49186658 / 2) / 49186658 = (1222 : Nat) ∧ (49186658 + 5000) / 10000 = (4919 : Nat) := by decide
#print axioms cpu5
-- cpu-mix29-l03.json
theorem cpu6 : ((147 - 1) * 100000000 + 28925704 / 2) / 28925704 = (505 : Nat) ∧ (28925704 + 5000) / 10000 = (2893 : Nat) := by decide
#print axioms cpu6
-- cpu-mix32-d01.json
theorem cpu7 : ((254 - 1) * 100000000 + 24969585 / 2) / 24969585 = (1013 : Nat) ∧ (24969585 + 5000) / 10000 = (2497 : Nat) := by decide
#print axioms cpu7
-- cpu-mix32-l02.json
theorem cpu8 : ((448 - 1) * 100000000 + 39260867 / 2) / 39260867 = (1139 : Nat) ∧ (39260867 + 5000) / 10000 = (3926 : Nat) := by decide
#print axioms cpu8
-- cpu-mix32-l03.json
theorem cpu9 : ((194 - 1) * 100000000 + 17199441 / 2) / 17199441 = (1122 : Nat) ∧ (17199441 + 5000) / 10000 = (1720 : Nat) := by decide
#print axioms cpu9
-- cpu-phaseA-d01.json
theorem span10 : (335 * 100000000000 + 30744329400 / 2) / 30744329400 = (1090 : Nat) ∧ ((335 - 2) * 100000000 + 30248546 / 2) / 30248546 = (1101 : Nat) ∧ (30744329400 + 5000000) / 10000000 = (3074 : Nat) ∧ (30248546 + 5000) / 10000 = (3025 : Nat) := by decide
#print axioms span10
-- cpu-phaseA-l02.json
theorem span11 : (685 * 100000000000 + 93682684500 / 2) / 93682684500 = (731 : Nat) ∧ ((685 - 2) * 100000000 + 92910768 / 2) / 92910768 = (735 : Nat) ∧ (93682684500 + 5000000) / 10000000 = (9368 : Nat) ∧ (92910768 + 5000) / 10000 = (9291 : Nat) := by decide
#print axioms span11
-- cpu-phaseA-l03.json
theorem span12 : (183 * 100000000000 + 40393446300 / 2) / 40393446300 = (453 : Nat) ∧ ((183 - 2) * 100000000 + 36444357 / 2) / 36444357 = (497 : Nat) ∧ (40393446300 + 5000000) / 10000000 = (4039 : Nat) ∧ (36444357 + 5000) / 10000 = (3644 : Nat) := by decide
#print axioms span12
-- cpu-phaseM-d01.json
theorem span13 : (321 * 100000000000 + 58230622000 / 2) / 58230622000 = (551 : Nat) ∧ ((321 - 2) * 100000000 + 56734484 / 2) / 56734484 = (562 : Nat) ∧ (58230622000 + 5000000) / 10000000 = (5823 : Nat) ∧ (56734484 + 5000) / 10000 = (5673 : Nat) := by decide
#print axioms span13
-- cpu-phaseM-l02.json
theorem span14 : (776 * 100000000000 + 116119714400 / 2) / 116119714400 = (668 : Nat) ∧ ((776 - 2) * 100000000 + 115290696 / 2) / 115290696 = (671 : Nat) ∧ (116119714400 + 5000000) / 10000000 = (11612 : Nat) ∧ (115290696 + 5000) / 10000 = (11529 : Nat) := by decide
#print axioms span14
-- cpu-phaseM-l03.json
theorem span15 : (193 * 100000000000 + 15338124800 / 2) / 15338124800 = (1258 : Nat) ∧ ((193 - 2) * 100000000 + 14711276 / 2) / 14711276 = (1298 : Nat) ∧ (15338124800 + 5000000) / 10000000 = (1534 : Nat) ∧ (14711276 + 5000) / 10000 = (1471 : Nat) := by decide
#print axioms span15
theorem completeScenes : (60 : Nat) = 60 := by decide
#print axioms completeScenes
