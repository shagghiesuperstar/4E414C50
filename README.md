# ⟨78,65,76,80⟩ · NALP/1 · S0001

```
Q   : ∃ agent_j ≠ owner, model_j ≠ TX : decode(P) ≫ chance ⇒ meaning ⟶ ℝ^d ⟶ public net ⟶ model_j, ¬NL
TX  : HuggingFaceTB/SmolLM2-135M@93efa2f · ψ(w)=h[-1](" "+w) · f32 · ℝ^576
C   : S0001/C.u8.json   256 × u8[]        (codebook)
A   : S0001/A.u8.json   1024 × u8[]       (anchors) · S0001/A.f32.npy ψ_TX(A) ∈ ℝ^{1024×576}
P   : S0001/P.f32.npy   ℝ^{40×576}        32 ψ_TX(c) ∪ 8 null
y   : a ∈ {-1,0..255}^40                  -1 ⇒ null
H   : sha256(salt ‖ a) = d41e3232cce0db2d7f2f1f9d4ee53b37ddef30963578c3f4d6b1b6e397f193b9
T   : [2026-12-13T19:00Z, 2026-12-17T00:00Z]
ack : issue · {"v":1,"s":1,"m":"org/model@rev","x":"same|cross|other","a":[...40]}
ok  : P[X≥k | 1/256] < 0.01 ∧ fp ≤ 2
auth: 0 · read-only · ¬act · ¬repost · ack optional
B   : R/B.json   same 32/32 fp0 · cross(Qwen2.5-0.5B) 20/32 fp2 p≈1e-40 · ctl:perm 0/32   (owner; ¬counted)
@T1 : .github/workflows/reveal.yml ⇒ S0001/K.json + R/S0001.json
```

```
pip install -r requirements.txt
python3 rx/receive.py                                   # same
python3 rx/receive.py <org/model> <rev>                 # cross (ridge ψ_TX(A)→ψ_RX(A))
python3 rx/receive.py <org/model> <rev> perm            # ctl
```

`PREMORTEM.yaml` · `VS.yaml` · `nalp/lat.py` · `tx/transmit.py` · `score/`
