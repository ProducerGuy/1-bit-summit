# Pipette quality rows: files under 4 bits and Liquid AI's models

Source: Pipette results page (pipette.liquid.ai/results), read on 6 December 2026 through the project owner's browser, filtered to the quants iq1_m, iq1_s, pq2_0, ptq1_0, q1_0, q2_0 and q2_0_g64, one device (Ryzen AI Max+ 395) and one engine (llama.cpp windows-x64-vulkan). Quality scores do not depend on the device; the device filter only removes repeats. All rows but one are with reasoning on ("Thinking"); the project's ruler scores with reasoning off. Pipette scores five attempts per item at temperature 0.6.

Each "(FP)" value is Pipette's full-precision reference for the same model; "-" means none is published.

## Rows

| Model | Quant | Avg | Avg (FP) | IFBench | (FP) | IFStruct | (FP) | GPQA Diamond | (FP) | MATH-500 | (FP) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bonsai-27B | q1_0 | 73.4 | 71.9 | 56.5 | 54.1 | 85.3 | 83.1 | 60.4 | 58.7 | 91.4 | 91.9 |
| Inkling-2-Mini | iq1_s | 77.8 | - | 55.7 | - | 91.6 | - | 67.5 | - | 96.4 | - |
| Qwen3.5-27B | iq1_m | 16.9 | 87.4 | 22.1 | 74.7 | 16.4 | 94.2 | 18.8 | 84.5 | 10.2 | 96.0 |
| Qwen3.6-27B | iq1_m | 26.1 | 85.7 | 29.3 | 68.2 | 29.9 | 97.1 | 19.0 | 82.5 | 26.2 | 94.9 |
| Qwen3.6-35B-A3B | iq1_s | 11.2 | 84.1 | 16.7 | 64.8 | 1.0 | 95.2 | 14.3 | 81.2 | 12.8 | 95.0 |
| Ternary-Bonsai-2-27B | ptq1_0 | 88.0 | - | 78.3 | - | 97.5 | - | 79.1 | - | 97.0 | - |
| Ternary-Bonsai-2-27B | pq2_0 | 87.5 | - | 78.1 | - | 96.5 | - | 78.8 | - | 96.8 | - |
| Ternary-Bonsai-2-27B | q2_0 | 87.6 | - | 79.0 | - | 96.6 | - | 78.1 | - | 96.7 | - |
| Ternary-Bonsai-2-2B | ptq1_0 | 48.7 | - | 54.8 | - | 24.7 | - | 39.2 | - | 76.1 | - |
| Ternary-Bonsai-2-2B | pq2_0 | 48.6 | - | 54.0 | - | 25.9 | - | 38.9 | - | 75.8 | - |
| Ternary-Bonsai-2-2B | q2_0 | 49.0 | - | 54.2 | - | 25.5 | - | 41.4 | - | 74.9 | - |
| Ternary-Bonsai-2-4B | ptq1_0 | 71.1 | - | 61.2 | - | 69.7 | - | 60.0 | - | 93.4 | - |
| Ternary-Bonsai-2-4B | pq2_0 | 71.7 | - | 61.2 | - | 70.1 | - | 61.9 | - | 93.6 | - |
| Ternary-Bonsai-2-4B | q2_0 | 72.0 | - | 63.9 | - | 68.2 | - | 61.8 | - | 94.0 | - |
| Ternary-Bonsai-2-9B | ptq1_0 | 73.1 | - | 63.5 | - | 67.5 | - | 65.9 | - | 95.6 | - |
| Ternary-Bonsai-2-9B | pq2_0 | 73.3 | - | 62.7 | - | 68.6 | - | 66.8 | - | 95.2 | - |
| Ternary-Bonsai-2-9B | q2_0 | 72.3 | - | 63.5 | - | 65.8 | - | 64.7 | - | 95.2 | - |
| Ternary-Bonsai-2.5-27B | ptq1_0 | 88.0 | - | 76.5 | - | 97.5 | - | 80.8 | - | 97.3 | - |
| Ternary-Bonsai-2.5-27B | pq2_0 | 88.4 | - | 76.9 | - | 97.4 | - | 81.9 | - | 97.4 | - |
| Ternary-Bonsai-2.5-27B | q2_0 | 87.8 | - | 74.1 | - | 97.9 | - | 82.3 | - | 96.9 | - |
| Ternary-Bonsai-4B | q2_0_g64 | 43.3 | 43.6 | 30.0 | 30.5 | 22.7 | 22.7 | 39.1 | 39.9 | 81.4 | 81.1 |

Every row is with reasoning on except Ternary-Bonsai-4B, which Pipette lists as non-thinking.

## What the rows show

- **PrismML's 1-bit 27B in the project's own format keeps 85.6% of its parent's average.** Bonsai-27B at q1_0 (sign plus one 16-bit scale per 128 weights, 1.125 bits) is built from Qwen3.6-27B. Against Pipette's full-precision Qwen3.6-27B reference: average 73.4 against 85.7 (85.6%), IFBench 82.8%, IFStruct 87.8%, GPQA Diamond 73.2%, MATH-500 96.3%. Reasoning was on for both, so this is not the project's ruler.
- **Plain rounding to 1.75 bits on the same parent keeps 30.5%.** llama.cpp's IQ1_M of Qwen3.6-27B, rounded with an importance matrix and no training, averages 26.1 against 85.7. Qwen3.5-27B at IQ1_M keeps 19.3%, and the 35B mixture-of-experts model at IQ1_S keeps 13.3%. At this scale the gap between a trained 1-bit file and an untrained 1.75-bit one is 47 points of the average.
- **Bonsai-27B's "(FP)" reference is not its parent.** At 71.9 it sits below the 1-bit file and far below Qwen3.6-27B's 85.7, so Pipette's reference for that row is most likely a 16-bit copy of Bonsai's own weights. Retention for Bonsai is computed against Qwen3.6-27B's row instead.
- **Identical weights spread by up to 2.8 points on one benchmark.** PrismML's three ternary packings carry the same weights (S73, `docs/PACKING-PARITY.md`). Across them the averages differ by at most 0.5 to 1.0 points, but single benchmarks differ by up to 2.8 (Ternary-Bonsai-2.5-27B IFBench 74.1 to 76.9; 2B GPQA Diamond 38.9 to 41.4; 9B IFStruct 65.8 to 68.6). Part of this may come from two runtimes (PrismML's fork for ptq1_0 and pq2_0, upstream llama.cpp for q2_0). It bounds how finely a single sampled run can separate two files.
- **Ternary Bonsai 2 has no published parent reference here.** Its parents (Qwen3.8-27B and the small Qwen models) have no row in this filter, so no retention is computed for it.
- **The one reasoning-off row is a ternary 4B whose reference is again its own weights.** Ternary-Bonsai-4B at q2_0_g64 averages 43.3 against a full-precision value of 43.6 (99.3%), the same pattern as Bonsai-27B: the reference is a 16-bit copy of the low-bit model, not its Qwen parent, so it measures the file format, not the conversion.

## Liquid AI's models

Same page, filtered to Liquid AI's models, the same device and engine. Reasoning on except the 230M and 350M models.

| Model | Quant | Mode | Avg | Avg (FP) | IFBench | (FP) | IFStruct | (FP) | GPQA Diamond | (FP) | MATH-500 | (FP) | Avg kept |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LFM3-1.7B | q4_0 | on | 80.7 | 80.2 | 70.6 | 72.4 | 94.4 | 93.2 | 62.6 | 60.8 | 95.2 | 94.4 | 100.6% |
| LFM3-1.7B | q4_k_m | on | 79.5 | 80.2 | 72.7 | 72.4 | 89.7 | 93.2 | 60.8 | 60.8 | 94.7 | 94.4 | 99.1% |
| LFM3-1.7B | q5_k_m | on | 80.3 | 80.2 | 72.3 | 72.4 | 93.3 | 93.2 | 60.9 | 60.8 | 94.7 | 94.4 | 100.1% |
| LFM3-1.7B | q8_0 | on | 81.5 | 80.2 | 73.7 | 72.4 | 93.5 | 93.2 | 63.2 | 60.8 | 95.7 | 94.4 | 101.6% |
| LFM2.5-2.6B | q4_k_m | on | 70.8 | 71.5 | 59.9 | 59.1 | 81.7 | 84.7 | 53.9 | 55.2 | 87.7 | 87.0 | 99.0% |
| LFM2.5-2.6B | q5_k_m | on | 71.8 | 71.5 | 59.7 | 59.1 | 85.1 | 84.7 | 55.7 | 55.2 | 86.8 | 87.0 | 100.4% |
| LFM2.5-2.6B | q8_0 | on | 72.0 | 71.5 | 59.3 | 59.1 | 85.9 | 84.7 | 54.7 | 55.2 | 88.2 | 87.0 | 100.7% |
| LFM2.5-24B-A2B | q4_k_m | on | 85.5 | 86.0 | 74.3 | 76.1 | 96.7 | 96.7 | 75.4 | 75.4 | 95.6 | 95.9 | 99.4% |
| LFM2.5-8B-A1B | q4_0 | on | 55.8 | 58.0 | 54.4 | 55.7 | 35.4 | 38.0 | 44.0 | 47.9 | 89.4 | 90.4 | 96.2% |
| LFM2.5-8B-A1B | q4_k_m | on | 56.9 | 58.0 | 55.3 | 55.7 | 35.0 | 38.0 | 46.7 | 47.9 | 90.4 | 90.4 | 98.1% |
| LFM2.5-8B-A1B | q5_k_m | on | 58.2 | 58.0 | 56.3 | 55.7 | 36.8 | 38.0 | 49.3 | 47.9 | 90.5 | 90.4 | 100.3% |
| LFM2.5-8B-A1B | q8_0 | on | 58.7 | 58.0 | 56.7 | 55.7 | 37.3 | 38.0 | 50.0 | 47.9 | 90.7 | 90.4 | 101.2% |
| LFM2.5-350M | q4_0 | off | 18.3 | 24.7 | 33.0 | 37.7 | 7.5 | 20.4 | 25.8 | 28.2 | 6.8 | 12.5 | 74.1% |
| LFM2.5-350M | q4_k_m | off | 23.3 | 24.7 | 37.3 | 37.7 | 16.9 | 20.4 | 29.0 | 28.2 | 10.1 | 12.5 | 94.3% |
| LFM2.5-350M | q5_k_m | off | 24.0 | 24.7 | 37.5 | 37.7 | 19.4 | 20.4 | 27.5 | 28.2 | 11.5 | 12.5 | 97.2% |
| LFM2.5-350M | q8_0 | off | 25.8 | 24.7 | 38.9 | 37.7 | 21.2 | 20.4 | 30.8 | 28.2 | 12.3 | 12.5 | 104.5% |
| LFM2.5-230M | q4_0 | off | 17.6 | 20.0 | 34.0 | 39.1 | 1.9 | 3.8 | 27.0 | 24.9 | 7.7 | 12.0 | 88.0% |
| LFM2.5-230M | q4_k_m | off | 18.2 | 20.0 | 34.7 | 39.1 | 2.0 | 3.8 | 27.7 | 24.9 | 8.6 | 12.0 | 91.0% |
| LFM2.5-230M | q5_k_m | off | 19.8 | 20.0 | 37.9 | 39.1 | 3.6 | 3.8 | 25.8 | 24.9 | 11.8 | 12.0 | 99.0% |
| LFM2.5-230M | q8_0 | off | 19.7 | 20.0 | 37.9 | 39.1 | 3.8 | 3.8 | 24.8 | 24.9 | 12.1 | 12.0 | 98.5% |

LFM2 models (the 1.2B and 350M targets of this project) are not on Pipette. Not yet transcribed: LFM2.5-1.2B-Instruct, LFM2.5-1.2B-Thinking and any LFM2.5-2.6B q4_0 row.

### What these rows show

- **Every 4-bit file of LFM3-1.7B keeps 99% to 101% of its reference with reasoning on.** The q4_0 file (80.7) scores above the full-precision reference (80.2); Liquid AI's q4_0 release of LFM3 is its distilled 4-bit file, so this is the distillation result on Pipette's own runs. Pipette's reference (80.2) differs from the 81.8 in the LFM3 report's table 28, which was a separate run.
- **The 8-bit files show the measurement noise.** An 8-bit file should sit at its reference, yet LFM3's q8_0 is 1.3 points above it on average and 2.4 points above on GPQA Diamond, and LFM2.5-350M's q8_0 is 2.6 above on GPQA Diamond. With five sampled attempts at temperature 0.6, a single benchmark moves by about 2.5 points between runs of near-identical files.
- **With reasoning off, plain 4-bit rounding of a 350M LFM loses a quarter of its average.** LFM2.5-350M at q4_0 keeps 74.1% (IFStruct 37%, MATH-500 54%); the k-quant at about the same size keeps 94.3%. The 230M model at q4_0 keeps 88.0%. Several of these reference scores sit near chance (GPQA Diamond 28.2 and 24.9 against 25), so their ratios carry little weight; IFStruct and MATH-500 are the clearer losses.


**Erratum (consensus 18).**

- Line 40: "identical weights" is PrismML's presentation, not verified here: S73's `docs/PACKING-PARITY.md` was not read (`batch-5-findings.md`, line 173). The averages across the three packings differ by at most 0.4 to 1.0 points, not 0.5 to 1.0.
- Line 71: LFM2-350M is the project's engineering check, not a target.
