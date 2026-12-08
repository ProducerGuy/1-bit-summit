"""Batch 15 counts: parameter closures, unit counts, dictionary sizes.

Checks:
1. Qwen3-1.7B and LFM2-1.2B parameter totals from config dimensions,
   against the totals recorded in the plan (2,031,739,904 with the head
   counted twice; 1,170,340,608).
2. Unit counts per mapping level for both models.
3. Llama Scope 2 dictionary sizes for Qwen3-1.7B against the folder sizes
   shown on the host (transcoder/8x 22.6 GB, transcoder/32x 90.2 GB,
   transcoder 113 GB, lorsa 227 GB), assuming FP32 storage, 28 layers,
   three k values per width, and the Lorsa layout in the framework docs.
4. The LFM2 short-convolution block written out as an explicit trilinear
   sum, and the number of exact weight-defined terms it contains.
"""

GB = 1e9

# ---------- 1. Qwen3-1.7B ----------
q = dict(L=28, d=2048, ff=6144, nh=16, nkv=8, hd=128, V=151936)
emb = q["V"] * q["d"]
attn = q["d"] * q["nh"] * q["hd"] * 2 + q["d"] * q["nkv"] * q["hd"] * 2
mlp = 3 * q["d"] * q["ff"]
norms = 2 * q["d"] + 2 * q["hd"]          # input/post norms + q_norm, k_norm
per_layer = attn + mlp + norms
qwen_total_head_twice = 2 * emb + q["L"] * per_layer + q["d"]
print("Qwen3-1.7B")
print("  per layer: attn", attn, "mlp", mlp, "norms", norms)
print("  total, head counted twice:", qwen_total_head_twice,
      "match 2,031,739,904:", qwen_total_head_twice == 2031739904)
print("  total, one matrix:", qwen_total_head_twice - emb)

# ---------- 1b. LFM2-1.2B ----------
l = dict(L=16, d=2048, ff_cfg=12288, nh=32, nkv=8, V=65536, conv=10, att=6, k=3)
ff = int(2 * l["ff_cfg"] / 3)
ff = 256 * ((ff + 255) // 256)
hd = l["d"] // l["nh"]
emb_l = l["V"] * l["d"]
mlp_l = 3 * l["d"] * ff
conv_l = l["d"] * 3 * l["d"] + l["d"] * l["d"] + l["d"] * l["k"]
att_l = l["d"] * l["nh"] * hd * 2 + l["d"] * l["nkv"] * hd * 2 + 2 * hd
lfm_total = (emb_l + l["L"] * mlp_l + l["conv"] * conv_l + l["att"] * att_l
             + l["L"] * 2 * l["d"] + l["d"])
print("LFM2-1.2B")
print("  ff after auto-adjust:", ff, "head dim:", hd)
print("  total:", lfm_total, "match 1,170,340,608:", lfm_total == 1170340608)

# ---------- 2. Unit counts ----------
print("Units, Qwen3-1.7B")
print("  MLP neurons:", q["L"] * q["ff"])
print("  attention heads (query):", q["L"] * q["nh"], " key/value heads:", q["L"] * q["nkv"])
print("  residual dimensions per position:", q["d"])
print("  weight matrices:", q["L"] * 7, " parameters in blocks:", q["L"] * per_layer)
print("Units, LFM2-1.2B")
print("  MLP neurons:", l["L"] * ff)
print("  conv channels:", l["conv"] * l["d"], " conv taps (channel x tap):", l["conv"] * l["d"] * l["k"])
print("  attention heads:", l["att"] * l["nh"])

# ---------- 3. Llama Scope 2 sizes ----------
def tc_params(width):
    return 2 * q["d"] * width + width + q["d"]   # W_E, W_D, b_E, b_D

def lorsa_params(width, n_qk):
    ov = 2 * q["d"] * width                       # rank-1 V and O per OV head
    qk = 2 * q["d"] * n_qk * q["hd"]               # Q and K per QK head
    return ov + qk + width + q["d"]

print("Llama Scope 2 (FP32, 28 layers, 3 k values per width)")
for exp, shown in ((8, 22.6), (32, 90.2)):
    w = exp * q["d"]
    size = 28 * 3 * tc_params(w) * 4 / GB
    print(f"  transcoder {exp}x width {w}: {size:.1f} GB computed, {shown} GB shown")
tc_total = sum(28 * 3 * tc_params(e * q['d']) * 4 / GB for e in (8, 32))
print(f"  transcoder total: {tc_total:.1f} GB computed, 113 GB shown")
for rule in ("n_qk = 16 x expansion", "n_qk = 16"):
    tot = 0
    for e in (8, 32):
        n_qk = 16 * e if rule.startswith("n_qk = 16 x") else 16
        tot += 28 * 3 * lorsa_params(e * q["d"], n_qk) * 4 / GB
    print(f"  lorsa total with {rule}: {tot:.1f} GB computed, 227 GB shown")

one_crm_8x = q["L"] * (tc_params(8 * q["d"]) + lorsa_params(8 * q["d"], 16 * 8))
print("  one 8x complete replacement (28 transcoders + 28 Lorsas):", one_crm_8x,
      f"parameters = {one_crm_8x / (q['L'] * per_layer):.2f}x the model's block parameters")

# ---------- 4. LFM2 short convolution as an explicit sum ----------
# y_t = W_out ( C_t * sum_j w_j * (B_{t-j} * x_{t-j}) ),  [B;C;x] = W_in u
# For channel c:  y_t = sum_c o_c (C_c . u_t) sum_{j=0..2} w_{j,c} (B_c . u_{t-j}) (x_c . u_{t-j})
# Every term is a product of three fixed linear read-outs of the normalized
# input at two positions, so the whole layer is a degree-3 polynomial in the
# inputs of a 3-token window with weight-defined terms and no hidden state.
terms = l["conv"] * l["d"] * l["k"]
print("LFM2 short convolution")
print("  exact trilinear terms across the 10 conv layers:", terms)
print("  window per layer (tokens):", l["k"], " receptive field of 10 stacked conv layers alone:",
      1 + l["conv"] * (l["k"] - 1), "tokens")
