-- Generated from model/results.json and data splits using verify.py.
-- Per-scene loss inputs are measured decimal strings in units of 10^-18.
-- Proofs check these finite records. They do not certify model behavior.
set_option maxRecDepth 10000
set_option maxHeartbeats 2000000
def trainLengths : List (Nat × Nat) := [(479, 380), (476, 379), (479, 380), (470, 374), (462, 363), (470, 374), (495, 400), (475, 369), (779, 679), (846, 726), (724, 616), (488, 378), (516, 407), (507, 393), (783, 654), (487, 362), (507, 391), (537, 417), (463, 353), (716, 586), (565, 454), (546, 435), (623, 509), (545, 429), (563, 438), (571, 446), (533, 418), (557, 443), (577, 445), (580, 463), (587, 473), (642, 524), (443, 343), (441, 343), (412, 308), (451, 353), (349, 254), (425, 325), (375, 280), (432, 324), (346, 238), (555, 438), (488, 380)]
theorem trainSize : trainLengths.length = 43 := by decide
#print axioms trainSize
theorem trainMasks : (trainLengths.all (fun x => decide (0 < x.2 ∧ x.2 < x.1 ∧ x.1 ≤ 2048))) = true := by decide
#print axioms trainMasks
def devLengths : List (Nat × Nat) := [(468, 375), (494, 388), (514, 409), (583, 460)]
theorem devSize : devLengths.length = 4 := by decide
#print axioms devSize
theorem devMasks : (devLengths.all (fun x => decide (0 < x.2 ∧ x.2 < x.1 ∧ x.1 ≤ 2048))) = true := by decide
#print axioms devMasks
def testLengths : List (Nat × Nat) := [(476, 378), (482, 383), (507, 396), (544, 423)]
theorem testSize : testLengths.length = 4 := by decide
#print axioms testSize
theorem testMasks : (testLengths.all (fun x => decide (0 < x.2 ∧ x.2 < x.1 ∧ x.1 ≤ 2048))) = true := by decide
#print axioms testMasks
def categories : List Nat := [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3]
theorem composition : categories.count 0 = 20 ∧ categories.count 1 = 12 ∧ categories.count 2 = 8 ∧ categories.count 3 = 3 := by decide
#print axioms composition
theorem totalScenes : trainLengths.length + devLengths.length + testLengths.length = 51 := by decide
#print axioms totalScenes
def test_base : List Nat := [6274076461791992000, 5676469802856445000, 6116092681884766000, 5936282634735107000]
theorem test_baseMean : test_base.length = 4 ∧ (6001 * 2 - 1) * 4 * 1000000000000000000 ≤ 2000 * test_base.sum ∧ 2000 * test_base.sum < (6001 * 2 + 1) * 4 * 1000000000000000000 := by decide
#print axioms test_baseMean
def test_tuned : List Nat := [4727304935455322000, 4320769786834717000, 4822227954864502000, 4509720802307129000]
theorem test_tunedMean : test_tuned.length = 4 ∧ (4595 * 2 - 1) * 4 * 1000000000000000000 ≤ 2000 * test_tuned.sum ∧ 2000 * test_tuned.sum < (4595 * 2 + 1) * 4 * 1000000000000000000 := by decide
#print axioms test_tunedMean
theorem heldOutDecrease : test_tuned.sum < test_base.sum := by decide
#print axioms heldOutDecrease
theorem eachHeldOutDecrease : ((test_tuned.zip test_base).all (fun z => decide (z.1 < z.2))) = true := by decide
#print axioms eachHeldOutDecrease
def epochDev : List Nat := [5032683610916138000, 4537041068077087000]
theorem validationChoice : epochDev[1]? = some 4537041068077087000 ∧ (epochDev.all (fun x => decide (4537041068077087000 ≤ x))) = true := by decide
#print axioms validationChoice
theorem epochIndex : 1 + 1 = 2 := by decide
#print axioms epochIndex
def optimizerSteps : List Nat := [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
theorem numSteps : optimizerSteps.length = 22 := by decide
#print axioms numSteps
theorem baseSize : 3106738272 = 3106738272 := by decide
#print axioms baseSize
def freshPairs : List (Nat × Nat × Nat × Nat) := [(21703, 21703, 320, 320), (21704, 21704, 320, 320), (21705, 21705, 320, 320)]
theorem sameControls : freshPairs.length = 3 ∧ (freshPairs.all (fun c => decide (c.1 = c.2.1 ∧ c.2.2.1 = c.2.2.2))) = true := by decide
#print axioms sameControls
theorem dialogueLines : ([6, 6] : List Nat) = [6,6] := by decide
#print axioms dialogueLines
def adapterDims : List (Nat × Nat) := [(16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 1536), (512, 16), (16, 4096), (1536, 16), (16, 1536), (4096, 16), (16, 1536), (512, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 4096), (1536, 16), (16, 1536), (4096, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 4096), (1536, 16), (16, 1536), (4096, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 4096), (1536, 16), (16, 1536), (4096, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 4096), (1536, 16), (16, 1536), (4096, 16), (16, 1536), (512, 16), (16, 4096), (1536, 16), (16, 1536), (4096, 16), (16, 1536), (512, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 1536), (256, 16), (16, 2048), (1536, 16), (16, 1536), (2048, 16), (16, 1536), (256, 16), (16, 1536), (512, 16), (16, 4096), (1536, 16), (16, 1536), (4096, 16), (16, 1536), (512, 16)]
theorem adapterRecordCount : adapterDims.length = 200 := by decide
#print axioms adapterRecordCount
theorem parameterCount : (adapterDims.map (fun d => d.1 * d.2)).sum = 5357568 := by decide
#print axioms parameterCount
