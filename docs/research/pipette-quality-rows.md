# Pipette quality rows for files under 4 bits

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
