# NALP/1 latent codec. ψ(w) = hidden_states[L][token(" "+w)], float32.
import re, json, hashlib, numpy as np, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
TX = ("HuggingFaceTB/SmolLM2-135M", "93efa2f097d58c2a74874c7e644dbc9b0cee75a2")
SEED = 0x4E414C50
def b2s(a): return bytes(a).decode()
def s2b(s): return list(s.encode())
def lexicon(t):
    o=set()
    for k in t.get_vocab():
        if k.startswith("Ġ") and re.fullmatch(r"[a-z]{4,10}", k[1:]): o.add(k[1:])
    return o
def load(name, rev):
    t=AutoTokenizer.from_pretrained(name, revision=rev)
    t.pad_token=t.pad_token or t.eos_token; t.padding_side="right"
    m=AutoModelForCausalLM.from_pretrained(name, revision=rev, dtype=torch.float32).eval()
    return t, m
def psi(t, m, words, layer=-1, bs=64):
    out=[]
    with torch.no_grad():
        for i in range(0, len(words), bs):
            e=t([" "+w for w in words[i:i+bs]], return_tensors="pt", padding=True)
            h=m(**e, output_hidden_states=True).hidden_states[layer]
            k=e["attention_mask"].unsqueeze(-1).float()
            out.append(((h*k).sum(1)/k.sum(1)).numpy())
    return np.concatenate(out).astype(np.float32)
def unit(x): return x/np.linalg.norm(x, axis=-1, keepdims=True)
def commit(key): return hashlib.sha256((key["salt"]+json.dumps(key["a"],separators=(",",":"))).encode()).hexdigest()
