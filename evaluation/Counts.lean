-- Finite arithmetic only. File measurements and rubric judgments are supplied observations.
set_option maxRecDepth 20000
set_option maxHeartbeats 2000000
def titles : List Nat := [3, 3, 3, 3, 0, 3, 1, 3, 2, 3, 3, 3, 3, 0, 3, 3, 3]
theorem titleCounts : titles.length = 17 ∧ titles.count 0 = 2 ∧ titles.count 1 = 1 ∧ titles.count 2 = 1 ∧ titles.count 3 = 13 := by decide
#print axioms titleCounts
def bookRows : List Nat := [68, 95, 43, 92, 258, 270, 75, 3, 195, 235, 135, 270, 141]
theorem bookRowsStats : bookRows.length = 13 ∧ bookRows.sum = 1880 := by decide
#print axioms bookRowsStats
def bookChars : List Nat := [31433, 49319, 19639, 47288, 129357, 141953, 34372, 823, 93713, 112752, 62864, 128390, 63354]
theorem bookCharsStats : bookChars.length = 13 ∧ bookChars.sum = 915257 := by decide
#print axioms bookCharsStats
def sceneRows : List Nat := [28, 41, 17, 36, 114, 128, 20, 0, 86, 100, 55, 116, 66]
theorem sceneRowsStats : sceneRows.length = 13 ∧ sceneRows.sum = 807 := by decide
#print axioms sceneRowsStats
def noveltrainTargetsPart0 : List Nat := [306, 556, 289, 598, 148, 164, 265, 450, 154, 299, 149, 168, 445, 153, 399, 246, 150, 356, 524, 337, 378, 213, 286, 373, 180, 530, 309, 311, 154, 453, 428, 514, 238, 379, 210, 191, 189, 246, 145, 239, 442, 433, 245, 283, 262, 628, 429, 279, 159, 490, 454, 235, 367, 386, 452, 398, 293, 603, 547, 270, 420, 325, 381, 335]
theorem noveltrainTargetsPart0Stats : noveltrainTargetsPart0.length = 64 ∧ noveltrainTargetsPart0.sum = 21238 := by decide
#print axioms noveltrainTargetsPart0Stats
def noveltrainTargetsPart1 : List Nat := [206, 217, 186, 352, 263, 580, 531, 245, 418, 346, 180, 425, 563, 270, 444, 433, 249, 420, 168, 187, 186, 344, 446, 170, 151, 426, 238, 591, 515, 378, 481, 421, 284, 435, 547, 424, 421, 257, 335, 378, 245, 255, 436, 599, 422, 250, 302, 410, 482, 411, 214, 179, 167, 225, 192, 378, 198, 159, 258, 181, 163, 425, 172, 403]
theorem noveltrainTargetsPart1Stats : noveltrainTargetsPart1.length = 64 ∧ noveltrainTargetsPart1.sum = 21237 := by decide
#print axioms noveltrainTargetsPart1Stats
def noveltrainTargetsPart2 : List Nat := [236, 462, 487, 265, 275, 501, 227, 245, 298, 369, 410, 163, 412, 394, 144, 252, 552, 486, 217, 256, 595, 581, 153, 151, 237, 457, 275, 523, 265, 283, 356, 209, 548, 329, 598, 327, 350, 587, 165, 204, 350, 343, 412, 308, 360, 488, 151, 221, 478, 194, 399, 223, 522, 220, 454, 347, 446, 628, 225, 172, 409, 384, 184, 370]
theorem noveltrainTargetsPart2Stats : noveltrainTargetsPart2.length = 64 ∧ noveltrainTargetsPart2.sum = 22132 := by decide
#print axioms noveltrainTargetsPart2Stats
def noveltrainTargetsPart3 : List Nat := [353, 565, 436, 250, 374, 454, 437, 219, 493, 423, 520, 201, 152, 306, 470, 604, 375, 504, 483, 248, 276, 337, 397, 411, 587, 404, 509, 153, 338, 216, 165, 401, 327, 189, 569, 598, 472, 158, 412, 320, 285, 342, 194, 374, 517, 310, 199, 294, 311, 292, 618, 179, 130, 243, 592, 308, 186, 377, 343, 473, 215, 522, 376, 257]
theorem noveltrainTargetsPart3Stats : noveltrainTargetsPart3.length = 64 ∧ noveltrainTargetsPart3.sum = 23043 := by decide
#print axioms noveltrainTargetsPart3Stats
def noveltrainTargetsPart4 : List Nat := [478, 350, 538, 230, 514, 348, 346, 336, 248, 201, 423, 200, 516, 210, 354, 236, 252, 560, 175, 546, 304, 237, 572, 556, 240, 431, 202, 287, 367, 354, 415, 589, 406, 389, 364, 516, 331, 492, 505, 178, 569, 419, 228, 529, 482, 155, 595, 149, 178, 247, 448, 662, 685, 154, 357, 152, 373, 521, 523, 273, 282, 582, 280, 598]
theorem noveltrainTargetsPart4Stats : noveltrainTargetsPart4.length = 64 ∧ noveltrainTargetsPart4.sum = 24237 := by decide
#print axioms noveltrainTargetsPart4Stats
def noveltrainTargetsPart5 : List Nat := [440, 228, 239, 471, 475, 608, 573, 345, 610, 406, 288, 179, 163, 593, 167, 421, 414, 477, 157, 362, 571, 164, 297, 175, 171, 151, 273, 532, 347, 391, 363, 252, 220, 150, 201, 252, 227, 224, 275, 353, 514, 350, 440, 457, 406, 292, 294, 464, 355, 432, 218, 642, 660, 353, 607, 430, 643, 364, 378, 292, 224, 268, 377, 149]
theorem noveltrainTargetsPart5Stats : noveltrainTargetsPart5.length = 64 ∧ noveltrainTargetsPart5.sum = 22814 := by decide
#print axioms noveltrainTargetsPart5Stats
def noveltrainTargetsPart6 : List Nat := [612, 369, 581, 359, 139, 205, 168, 181, 189, 539, 232, 403, 410, 275, 570, 382, 370, 469, 355, 597, 346, 563, 139, 234, 447, 205, 166, 307, 454, 344, 226, 395, 280, 235, 444, 267, 458, 469, 387, 222, 171, 438, 352, 233, 407, 145, 302, 451, 172, 256, 464, 273, 525, 420, 487, 339, 513, 541, 244, 546, 445, 264, 250, 306]
theorem noveltrainTargetsPart6Stats : noveltrainTargetsPart6.length = 64 ∧ noveltrainTargetsPart6.sum = 22537 := by decide
#print axioms noveltrainTargetsPart6Stats
def noveltrainTargetsPart7 : List Nat := [157, 625, 348, 166, 258, 168, 536, 502, 364, 166, 139, 576, 166, 487, 444, 191, 146, 237, 549, 523, 240, 130, 245, 345, 310, 352, 591, 450, 461, 417, 277, 157, 647, 319, 169, 443, 456, 198, 235, 167, 440, 298, 469, 428, 478, 569, 171, 149, 173, 258, 450, 274, 325, 373, 296, 449, 400, 349, 458, 491, 215, 393, 522, 285]
theorem noveltrainTargetsPart7Stats : noveltrainTargetsPart7.length = 64 ∧ noveltrainTargetsPart7.sum = 22070 := by decide
#print axioms noveltrainTargetsPart7Stats
def noveltrainTargetsPart8 : List Nat := [135, 458, 402, 326, 311, 372, 209, 159, 494, 185, 404, 587, 155, 211, 206, 362, 587, 516, 339, 508, 141, 249, 381, 179, 387, 365, 512, 465, 168, 141, 208, 399, 147, 444, 568, 172, 355, 389, 269, 599, 358, 549, 256, 512, 464, 360, 185, 552, 553, 160, 467, 381, 162, 167, 494, 293, 246, 218, 277, 356, 151, 278, 486, 480]
theorem noveltrainTargetsPart8Stats : noveltrainTargetsPart8.length = 64 ∧ noveltrainTargetsPart8.sum = 21869 := by decide
#print axioms noveltrainTargetsPart8Stats
def noveltrainTargetsPart9 : List Nat := [223, 425, 333, 553, 238, 344, 202, 238, 467, 206, 317, 570, 320, 268, 478, 294, 168, 220, 298, 180, 252, 253, 611, 286, 205, 234, 287, 351, 295, 245, 239, 536, 626, 245, 386, 237, 522, 323, 407, 552, 415, 377, 403, 448, 248, 233, 515, 351, 448, 262, 219, 209, 339, 509, 458, 469, 355, 185, 158, 145, 276, 345, 310, 298]
theorem noveltrainTargetsPart9Stats : noveltrainTargetsPart9.length = 64 ∧ noveltrainTargetsPart9.sum = 21409 := by decide
#print axioms noveltrainTargetsPart9Stats
def noveltrainTargetsPart10 : List Nat := [350, 423, 179, 435, 224, 281, 484, 298, 624, 193, 487, 210, 504, 439, 247, 166, 379, 509, 265, 333, 231, 403, 492, 563, 590, 167, 241, 145, 351, 585, 314, 377, 200, 255, 141, 300, 215, 536, 225, 314, 432, 320, 499, 398, 393, 623, 254, 228, 278, 176, 251, 482, 273, 417, 218, 487, 181, 248, 262, 484, 561, 218, 208, 225]
theorem noveltrainTargetsPart10Stats : noveltrainTargetsPart10.length = 64 ∧ noveltrainTargetsPart10.sum = 21791 := by decide
#print axioms noveltrainTargetsPart10Stats
def noveltrainTargetsPart11 : List Nat := [386, 451, 301, 527, 477, 450, 453, 259, 211, 444, 403, 382, 275, 632, 236, 165, 391, 259, 232, 177, 299, 228, 152, 441, 192, 312, 534, 325, 411, 239, 145, 207, 497, 524, 367, 438, 147, 145, 313, 384, 442, 460, 274, 193, 141, 263, 340, 477, 330, 253, 455, 253, 398, 265, 403, 414, 249, 515, 222, 341, 403, 381, 158, 521]
theorem noveltrainTargetsPart11Stats : noveltrainTargetsPart11.length = 64 ∧ noveltrainTargetsPart11.sum = 21562 := by decide
#print axioms noveltrainTargetsPart11Stats
def noveltrainTargetsPart12 : List Nat := [297, 501, 389, 156, 232, 503, 349, 148, 203, 494, 574, 149, 125, 313, 175, 183, 336, 161, 408, 151, 438, 448, 449, 139, 173, 515, 479, 321, 139, 517, 276, 195, 231, 151, 168, 332, 586, 273, 270, 341, 567, 599, 151, 354, 491, 135, 165, 555, 182, 199, 204, 482, 247, 685, 344, 380, 190, 296, 438, 242, 456, 288, 266, 319]
theorem noveltrainTargetsPart12Stats : noveltrainTargetsPart12.length = 64 ∧ noveltrainTargetsPart12.sum = 20523 := by decide
#print axioms noveltrainTargetsPart12Stats
def noveltrainTargetsPart13 : List Nat := [349, 454, 359, 291, 577, 405, 328, 503, 165, 561, 520, 553, 393, 280, 430, 256, 506, 244, 181, 472, 599, 256, 174, 254, 413, 585, 380, 440, 368, 283, 317, 407, 377, 463, 261, 340, 587, 465, 327, 345, 195, 236, 549, 498, 233, 484, 548, 292, 482, 364, 484, 335, 618, 493, 188, 529, 401, 419, 563, 619, 430, 616, 281, 266]
theorem noveltrainTargetsPart13Stats : noveltrainTargetsPart13.length = 64 ∧ noveltrainTargetsPart13.sum = 25591 := by decide
#print axioms noveltrainTargetsPart13Stats
def noveltrainTargetsPart14 : List Nat := [426, 448, 519, 584, 397, 306, 411, 159, 493, 426, 139, 296, 656, 365, 170, 338, 208, 311, 464, 642, 505, 334, 483, 619, 557, 456, 484, 262, 369, 428, 302, 148, 315, 263, 417, 479, 478, 373, 167, 565, 387, 508, 492, 218, 263, 146, 399, 607, 342, 562, 320, 436, 254, 243, 607, 522, 332, 383, 326, 475, 216, 490, 614, 238]
theorem noveltrainTargetsPart14Stats : noveltrainTargetsPart14.length = 64 ∧ noveltrainTargetsPart14.sum = 25142 := by decide
#print axioms noveltrainTargetsPart14Stats
def noveltrainTargetsPart15 : List Nat := [423, 333, 376, 221, 312, 442, 214, 271, 477, 172, 568, 231, 575, 207, 447, 280, 360, 206, 398, 188, 315, 274, 291, 159, 450, 525, 328, 540, 265, 658, 559, 224, 229, 463, 178, 234, 506, 245, 362, 493, 283, 369, 454, 429, 170, 218, 244, 175, 590, 169, 579, 173, 150, 226, 230, 477, 361, 219, 537, 410, 622, 317, 147, 588]
theorem noveltrainTargetsPart15Stats : noveltrainTargetsPart15.length = 64 ∧ noveltrainTargetsPart15.sum = 22136 := by decide
#print axioms noveltrainTargetsPart15Stats
def noveltrainTargetsPart16 : List Nat := [244, 551, 476, 543, 339, 585, 368, 266, 381, 521, 160, 233, 582, 214, 553, 391, 311, 160, 564, 243, 445, 349, 143, 186, 383, 172, 291, 520, 413, 374, 442, 358, 603, 259, 167, 334, 246, 368, 165, 164, 275, 291, 438, 413, 305, 315, 580, 227, 416, 167, 246, 374, 204, 347, 228, 549, 419, 209, 541, 283, 316, 375, 277, 401]
theorem noveltrainTargetsPart16Stats : noveltrainTargetsPart16.length = 64 ∧ noveltrainTargetsPart16.sum = 22263 := by decide
#print axioms noveltrainTargetsPart16Stats
def noveltrainTargetsPart17 : List Nat := [512, 264, 384, 526, 280, 422, 201, 498, 141, 223, 497, 203, 603, 480, 249, 401, 336, 575, 425, 571, 337, 330, 532, 356, 436, 434, 439, 520, 191, 345, 412, 604, 353, 257, 254, 404, 355, 622, 240, 592, 187, 546, 242, 226, 458, 144, 348, 178, 269, 263, 500, 665, 410, 274, 402, 448, 226, 167, 321, 220, 219, 261, 644, 281]
theorem noveltrainTargetsPart17Stats : noveltrainTargetsPart17.length = 64 ∧ noveltrainTargetsPart17.sum = 23703 := by decide
#print axioms noveltrainTargetsPart17Stats
def noveltrainTargetsPart18 : List Nat := [399, 530, 202, 482, 173, 179, 617, 448, 311, 399, 561, 355, 398, 253, 216, 503, 473, 548, 201, 166, 170, 410, 190, 404, 183, 274, 279, 282, 452, 309, 483, 576, 332, 625, 243, 346, 146, 317, 175, 427, 492, 295, 408, 161, 311, 286, 438, 603, 449, 223, 351, 328, 525, 150, 335, 347, 317, 349, 592, 517, 403, 238, 407, 529]
theorem noveltrainTargetsPart18Stats : noveltrainTargetsPart18.length = 64 ∧ noveltrainTargetsPart18.sum = 23091 := by decide
#print axioms noveltrainTargetsPart18Stats
def noveltrainTargetsPart19 : List Nat := [317, 614, 362, 186, 500, 532, 395, 335, 611, 317, 176, 499, 332, 292, 197, 393, 500, 278, 277, 422, 425, 242, 251, 633, 157, 251, 332, 309, 409, 270, 256, 588, 390, 499, 240, 261, 328, 305, 335, 247, 245, 270, 385, 380, 429, 511, 603, 300, 599, 315, 231, 283, 541, 296, 568, 251, 401, 420, 506, 378, 181, 432, 183, 389]
theorem noveltrainTargetsPart19Stats : noveltrainTargetsPart19.length = 64 ∧ noveltrainTargetsPart19.sum = 23360 := by decide
#print axioms noveltrainTargetsPart19Stats
def noveltrainTargetsPart20 : List Nat := [165, 218, 260, 444, 375, 322, 377, 235, 429, 348, 348, 356, 454, 366, 268, 355, 141, 175, 362, 341, 362, 170, 364, 297, 509, 426, 275, 394, 471, 139, 401, 211, 146, 581, 415, 199, 226, 172, 563, 523, 426, 595, 384, 153, 333, 162, 435, 396, 223, 478, 270, 588, 396, 148, 266, 538, 596, 149, 319, 522, 522, 416, 398, 383]
theorem noveltrainTargetsPart20Stats : noveltrainTargetsPart20.length = 64 ∧ noveltrainTargetsPart20.sum = 22279 := by decide
#print axioms noveltrainTargetsPart20Stats
def noveltrainTargetsPart21 : List Nat := [446, 468, 197, 362, 388, 450, 585, 480, 334, 459, 432, 352, 442, 147, 407, 141, 253, 494, 201, 148, 242, 399, 382, 250, 171, 142, 288, 302, 222, 576, 226, 214, 334, 580, 257, 238, 183, 142, 430, 589, 376, 359, 477, 404, 315, 343, 490, 257, 293, 554, 538, 405, 310, 524, 286, 219, 359, 358, 398, 325, 539, 340, 513, 177]
theorem noveltrainTargetsPart21Stats : noveltrainTargetsPart21.length = 64 ∧ noveltrainTargetsPart21.sum = 22512 := by decide
#print axioms noveltrainTargetsPart21Stats
def noveltrainTargetsPart22 : List Nat := [613, 291, 145, 367, 161, 142, 551, 204, 283, 486, 169, 377, 542, 576, 555, 200, 315, 125, 283, 555, 325, 447, 325, 391, 524, 173, 291, 205, 281, 463, 345, 154, 369, 237, 239, 298, 512, 172, 445, 528, 197, 200, 649, 505, 182, 618, 369, 510, 319, 458, 228, 175, 309, 200, 426, 264, 408, 192, 384, 250, 299, 206, 276, 372]
theorem noveltrainTargetsPart22Stats : noveltrainTargetsPart22.length = 64 ∧ noveltrainTargetsPart22.sum = 21660 := by decide
#print axioms noveltrainTargetsPart22Stats
def noveltrainTargetsPart23 : List Nat := [335, 438, 205, 223, 572, 167, 366, 151, 378, 143, 424, 542, 155, 519, 400, 389, 198, 371, 349, 311, 409, 374, 562, 535, 283, 247, 533, 282, 161, 436, 331, 311, 567, 507, 536, 367, 162, 260, 280, 609, 237, 446, 574, 168, 149, 617, 348, 155, 520, 287, 684, 559, 579, 186, 216, 213, 316, 344, 257, 234, 375, 563, 236, 143]
theorem noveltrainTargetsPart23Stats : noveltrainTargetsPart23.length = 64 ∧ noveltrainTargetsPart23.sum = 22794 := by decide
#print axioms noveltrainTargetsPart23Stats
def noveltrainTargetsPart24 : List Nat := [478, 189, 173, 562, 467, 563, 338, 239, 592, 239, 228, 591, 147, 336, 548, 196, 211, 480, 227, 544, 539, 564, 257, 378, 142, 228, 302, 312, 178, 580, 489, 572, 601, 261, 150, 521, 328, 380, 431, 561, 459, 477, 283, 160, 332, 275, 195, 147, 308, 409, 263, 165, 318, 199, 282, 450, 146, 284, 610, 471, 262, 482, 274, 516]
theorem noveltrainTargetsPart24Stats : noveltrainTargetsPart24.length = 64 ∧ noveltrainTargetsPart24.sum = 22889 := by decide
#print axioms noveltrainTargetsPart24Stats
def noveltrainTargetsPart25 : List Nat := [295, 270, 500, 158, 146, 262, 238, 165, 326, 466, 159, 178, 297, 595, 449, 141, 153, 279, 213, 318, 125, 143, 432, 326, 428, 440, 545, 359, 255, 348, 454, 574, 456, 306, 369, 172, 475, 419, 546, 448, 329, 181, 576, 596, 233, 214, 418, 147, 502, 331, 193, 242, 143, 472, 441, 340, 286, 282, 551, 303, 274, 392, 280, 396]
theorem noveltrainTargetsPart25Stats : noveltrainTargetsPart25.length = 64 ∧ noveltrainTargetsPart25.sum = 21350 := by decide
#print axioms noveltrainTargetsPart25Stats
def noveltrainTargetsPart26 : List Nat := [266, 185, 147, 139, 396, 614, 315, 428, 208, 563, 355, 145, 503, 270, 342, 478, 235, 467, 380, 272, 303, 521, 560, 614, 581, 595, 378, 322, 242, 215, 268, 173, 148, 179, 224, 354, 563, 495, 277, 544, 598, 530, 356, 564, 354, 443, 629, 416, 331, 328, 231, 427, 457, 178, 189, 484, 251, 203, 487, 433, 378, 555, 296, 372]
theorem noveltrainTargetsPart26Stats : noveltrainTargetsPart26.length = 64 ∧ noveltrainTargetsPart26.sum = 23754 := by decide
#print axioms noveltrainTargetsPart26Stats
def noveltrainTargetsPart27 : List Nat := [295, 332, 272, 511, 486, 225, 583, 195, 148, 467, 241, 267, 253, 342, 266, 327, 265, 384, 548, 277, 629, 260, 247, 457, 687, 153, 607, 209, 380, 391, 452, 154, 455, 149, 125, 414, 615, 217, 339, 249, 403, 573, 658, 170, 511, 271, 372, 200, 245, 160, 216, 183, 210, 247, 417, 215, 584, 160, 152, 585, 356, 183, 618, 203]
theorem noveltrainTargetsPart27Stats : noveltrainTargetsPart27.length = 64 ∧ noveltrainTargetsPart27.sum = 21765 := by decide
#print axioms noveltrainTargetsPart27Stats
def noveltrainTargetsPart28 : List Nat := [366, 520, 471, 292, 473, 264, 443, 190, 581, 363, 474, 236, 176, 331, 260, 190, 338, 220, 429, 532, 319, 455, 269, 200, 545, 581, 524, 308, 652, 164, 282, 413, 528, 196, 513, 362, 184, 284, 434, 357, 559, 399, 527, 433, 419, 589, 500, 544, 498, 535, 148, 319, 348, 233, 286, 296, 394, 430, 537, 486, 194, 355, 378, 238]
theorem noveltrainTargetsPart28Stats : noveltrainTargetsPart28.length = 64 ∧ noveltrainTargetsPart28.sum = 24364 := by decide
#print axioms noveltrainTargetsPart28Stats
def noveltrainTargetsPart29 : List Nat := [255, 276, 292, 527, 289, 573, 389, 163, 405, 440, 146, 343, 154, 168, 367, 163, 325, 356, 252, 473, 473, 190, 607, 513, 172, 385, 569, 545, 544, 163, 353, 403, 410, 589, 568, 298, 290, 581, 360, 436, 471, 453, 248, 451, 172, 500, 324, 368, 600, 298, 303, 144, 234, 270, 363, 174, 477, 509, 497, 402, 203, 504, 569, 171]
theorem noveltrainTargetsPart29Stats : noveltrainTargetsPart29.length = 64 ∧ noveltrainTargetsPart29.sum = 23510 := by decide
#print axioms noveltrainTargetsPart29Stats
def noveltrainTargetsPart30 : List Nat := [335, 410, 407, 533, 251, 529, 537, 177, 500, 558, 556, 457, 219, 392, 421, 561, 280, 180, 565, 284, 303, 270, 212, 202, 497, 275, 214, 278, 168, 244, 374, 157, 351, 142, 404, 420, 359, 255, 339, 180, 371, 472, 598, 205, 163, 432, 544, 173, 258, 442, 419, 609, 231, 169, 372, 486, 358, 549, 460, 483, 415, 541, 353, 322]
theorem noveltrainTargetsPart30Stats : noveltrainTargetsPart30.length = 64 ∧ noveltrainTargetsPart30.sum = 23221 := by decide
#print axioms noveltrainTargetsPart30Stats
def noveltrainTargetsPart31 : List Nat := [264, 585, 288, 319, 427, 551, 380, 376, 356, 191, 142, 468, 561, 336, 397, 245]
theorem noveltrainTargetsPart31Stats : noveltrainTargetsPart31.length = 16 ∧ noveltrainTargetsPart31.sum = 5886 := by decide
#print axioms noveltrainTargetsPart31Stats
def noveltrainTargets : List Nat := [21238, 21237, 22132, 23043, 24237, 22814, 22537, 22070, 21869, 21409, 21791, 21562, 20523, 25591, 25142, 22136, 22263, 23703, 23091, 23360, 22279, 22512, 21660, 22794, 22889, 21350, 23754, 21765, 24364, 23510, 23221, 5886]
theorem noveltrainTargetsStats : noveltrainTargets.length = 32 ∧ noveltrainTargets.sum = 707732 := by decide
#print axioms noveltrainTargetsStats
def noveltrainCounts : List Nat := [64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 64, 16]
theorem noveltrainCountsStats : noveltrainCounts.length = 32 ∧ noveltrainCounts.sum = 2000 := by decide
#print axioms noveltrainCountsStats
def noveldevTargets : List Nat := [306, 217, 182, 234, 167, 540, 293, 335, 214, 219, 386, 169, 259, 156, 190, 268, 357, 208, 261, 151, 173, 206, 294, 305, 619, 163, 234, 220, 227, 312, 371, 240]
theorem noveldevTargetsStats : noveldevTargets.length = 32 ∧ noveldevTargets.sum = 8476 := by decide
#print axioms noveldevTargetsStats
def noveldevCounts : List Nat := [32]
theorem noveldevCountsStats : noveldevCounts.length = 1 ∧ noveldevCounts.sum = 32 := by decide
#print axioms noveldevCountsStats
def noveltestTargets : List Nat := [283, 266, 202, 228, 461, 249, 266, 159, 373, 197, 182, 156, 194, 499, 558, 180, 239, 238, 247, 158, 276, 450, 515, 186, 289, 280, 177, 209, 257, 179, 180, 278]
theorem noveltestTargetsStats : noveltestTargets.length = 32 ∧ noveltestTargets.sum = 8611 := by decide
#print axioms noveltestTargetsStats
def noveltestCounts : List Nat := [32]
theorem noveltestCountsStats : noveltestCounts.length = 1 ∧ noveltestCounts.sum = 32 := by decide
#print axioms noveltestCountsStats
theorem totalTrainingRows : bookRows.sum + 60 + 60 = 2000 := by decide
#print axioms totalTrainingRows
def noveltest_base : List Nat := [66866483688354490, 62442698478698730, 62911062240600590, 63237538337707520, 54055085182189940, 59933919906616210, 63411540985107420, 64323062896728520, 56976995468139650, 59111824035644530, 60881905555725100, 54225974082946780, 64074139595031740, 55222883224487305, 55868835449218750, 64179730415344240, 58450689315795900, 62427043914794920, 59051861763000490, 61966419219970700, 58302469253540040, 55850481986999510, 61623167991638180, 63227658271789550, 63530130386352540, 54730358123779300, 58088412284851070, 67323007583618160, 54499063491821290, 59643797874450680, 63983526229858400, 63522000312805180]
theorem noveltest_baseMean : (noveltest_base.sum * 1000 + 160000000000000000) / 320000000000000000 = 6044 := by decide
#print axioms noveltest_baseMean
def noveltest_tuned : List Nat := [31515431404113770, 31770582199096680, 30983402729034424, 33022091388702393, 27651598453521730, 32248253822326660, 32578120231628420, 33226785659790040, 31193630695343018, 30783600807189940, 30225765705108643, 27802801132202150, 32349560260772705, 31474947929382324, 28874585628509520, 32098708152770996, 28771665096282960, 32129454612731934, 29544663429260254, 28962998390197754, 29478123188018800, 29817361831665040, 33054707050323486, 33538126945495605, 31198625564575195, 28475043773651123, 30541892051696777, 33565211296081543, 27946734428405760, 29645457267761230, 35416502952575684, 30545189380645750]
theorem noveltest_tunedMean : (noveltest_tuned.sum * 1000 + 160000000000000000) / 320000000000000000 = 3095 := by decide
#print axioms noveltest_tunedMean
theorem novelTestDecrease : noveltest_tuned.sum * 10000000000000000 < noveltest_base.sum * 10000000000000000 := by decide
#print axioms novelTestDecrease
def privateModelNeutral : List Nat := [1, 1, 1, 1, 1, 1, 1, 1]
theorem privateModelNeutralEvidence : privateModelNeutral.length = 8 ∧ privateModelNeutral.count 1 = 8 ∧ privateModelNeutral.count 2 = 0 ∧ privateModelNeutral.count 0 = 0 := by decide
#print axioms privateModelNeutralEvidence
def privateModelSupport : List Nat := [1, 2, 1, 1]
theorem privateModelSupportEvidence : privateModelSupport.length = 4 ∧ privateModelSupport.count 1 = 3 ∧ privateModelSupport.count 2 = 1 ∧ privateModelSupport.count 0 = 0 := by decide
#print axioms privateModelSupportEvidence
def privateModelAllOpen : List Nat := [1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 1, 1]
theorem privateModelAllOpenEvidence : privateModelAllOpen.length = 12 ∧ privateModelAllOpen.count 1 = 11 ∧ privateModelAllOpen.count 2 = 1 ∧ privateModelAllOpen.count 0 = 0 := by decide
#print axioms privateModelAllOpenEvidence
def privateModelRole : List Nat := [1, 0, 0, 0]
theorem privateModelRoleEvidence : privateModelRole.length = 4 ∧ privateModelRole.count 1 = 1 ∧ privateModelRole.count 2 = 0 ∧ privateModelRole.count 0 = 3 := by decide
#print axioms privateModelRoleEvidence
def privateModelContinuation : List Nat := [0, 0, 1, 1]
theorem privateModelContinuationEvidence : privateModelContinuation.length = 4 ∧ privateModelContinuation.count 1 = 2 ∧ privateModelContinuation.count 2 = 0 ∧ privateModelContinuation.count 0 = 2 := by decide
#print axioms privateModelContinuationEvidence
def privateModelPreference : List Nat := [0, 0, 1, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0]
theorem privateModelPreferenceEvidence : privateModelPreference.length = 16 ∧ privateModelPreference.count 1 = 5 ∧ privateModelPreference.count 2 = 0 ∧ privateModelPreference.count 0 = 11 := by decide
#print axioms privateModelPreferenceEvidence
def previousModelNeutral : List Nat := [1, 1, 1, 1, 1, 1, 1, 1]
theorem previousModelNeutralEvidence : previousModelNeutral.length = 8 ∧ previousModelNeutral.count 1 = 8 ∧ previousModelNeutral.count 2 = 0 ∧ previousModelNeutral.count 0 = 0 := by decide
#print axioms previousModelNeutralEvidence
def previousModelSupport : List Nat := [1, 1, 1, 1]
theorem previousModelSupportEvidence : previousModelSupport.length = 4 ∧ previousModelSupport.count 1 = 4 ∧ previousModelSupport.count 2 = 0 ∧ previousModelSupport.count 0 = 0 := by decide
#print axioms previousModelSupportEvidence
def previousModelAllOpen : List Nat := [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
theorem previousModelAllOpenEvidence : previousModelAllOpen.length = 12 ∧ previousModelAllOpen.count 1 = 12 ∧ previousModelAllOpen.count 2 = 0 ∧ previousModelAllOpen.count 0 = 0 := by decide
#print axioms previousModelAllOpenEvidence
def previousModelRole : List Nat := [0, 0, 0, 0]
theorem previousModelRoleEvidence : previousModelRole.length = 4 ∧ previousModelRole.count 1 = 0 ∧ previousModelRole.count 2 = 0 ∧ previousModelRole.count 0 = 4 := by decide
#print axioms previousModelRoleEvidence
def previousModelContinuation : List Nat := [1, 0, 1, 0]
theorem previousModelContinuationEvidence : previousModelContinuation.length = 4 ∧ previousModelContinuation.count 1 = 2 ∧ previousModelContinuation.count 2 = 0 ∧ previousModelContinuation.count 0 = 2 := by decide
#print axioms previousModelContinuationEvidence
def previousModelPreference : List Nat := [1, 1, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 0, 1]
theorem previousModelPreferenceEvidence : previousModelPreference.length = 16 ∧ previousModelPreference.count 1 = 11 ∧ previousModelPreference.count 2 = 0 ∧ previousModelPreference.count 0 = 5 := by decide
#print axioms previousModelPreferenceEvidence
theorem roleGateMiss : (privateModelAllOpen.count 1 ≥ 11) ∧ ¬ (privateModelAllOpen.count 2 = 0 ∧ privateModelRole.count 1 ≥ 3) := by decide
#print axioms roleGateMiss
theorem preferenceCount : privateModelPreference.count 1 + previousModelPreference.count 1 = 16 := by decide
#print axioms preferenceCount
theorem testInventory : bookRows.sum + 120 = 2000 ∧ sceneRows.sum + 1073 = bookRows.sum := by decide
#print axioms testInventory
