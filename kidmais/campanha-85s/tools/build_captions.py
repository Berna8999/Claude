"""Gera compositions/legendas.html (palavra a palavra) e legendas.srt a partir do TIMELINE.json."""
import json, html, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
d = json.load(open("TIMELINE.json"))
caps, words = d["legendas"], d["palavras_no_video"]
toks = [c["texto"].split() for c in caps]
assert sum(map(len, toks)) == len(words), (sum(map(len, toks)), len(words))

def srt_t(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

with open("legendas.srt", "w") as f:
    for i, c in enumerate(caps, 1):
        f.write(f"{i}\n{srt_t(c['inicio'])} --> {srt_t(c['fim'])}\n{c['texto']}\n\n")

divs, js, k = [], [], 0
for i, (c, tk) in enumerate(zip(caps, toks)):
    ws = words[k:k + len(tk)]; k += len(tk)
    if not c["na_tela"]:
        continue
    spans = " ".join(f'<span id="lg{i}w{j}">{html.escape(t)}</span>' for j, t in enumerate(tk))
    divs.append(f'    <div class="lg" id="lg{i}" data-layout-allow-safe-zone><div class="lg-box">{spans}</div></div>')
    a, b = c["inicio"], c["fim"]
    js.append(f'    tl.fromTo("#lg{i}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.14, ease: "power2.out" }}, {a:.2f});')
    for j, w in enumerate(ws):
        js.append(f'    tl.fromTo("#lg{i}w{j}", {{ color: "#ffffff" }}, {{ color: "#ffc61a", duration: 0.08 }}, {w["tempo"]:.2f});')
    js.append(f'    tl.to("#lg{i}", {{ opacity: 0, duration: 0.1 }}, {b - 0.1:.2f});')

out = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "Fredoka", sans-serif; pointer-events: none; }}
    .lg {{ position: absolute; left: 70px; right: 70px; top: 1275px; text-align: center; opacity: 0; }}
    .lg-box {{ display: inline-block; max-width: 860px; padding: 14px 34px 18px; border-radius: 28px;
      background: rgba(10,79,97,.88); color: #fff; font-weight: 600; font-size: 46px; line-height: 1.15; }}
  </style>
  <div id="root" data-composition-id="legendas" data-width="1080" data-height="1920">
{chr(10).join(divs)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
    tl.set({{}}, {{}}, 85);
    window.__timelines["legendas"] = tl;
  </script>
</template>
'''
open("compositions/legendas.html", "w").write(out)
print(len(divs), "legendas na tela;", len(caps), "no SRT")
