"""Gera TIMELINE.json (fonte única de tempos) a partir dos cortes reais da narração.
Tempos de mídia (media_*) foram medidos com silencedetect em assets/audio/narracao-kidmais.mp3.
Rode: python3 tools/make_timeline.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, DUR = 30, 85.0

scenes = [
  ("cena-01-gancho", 0.0, 8.4, "Gancho comercial"),
  ("cena-02-rotina", 8.4, 19.4, "Identificação com os pais"),
  ("cena-03-marca", 19.4, 26.4, "Apresentação da marca"),
  ("cena-04-acolhimento", 26.4, 35.6, "Acolhimento"),
  ("cena-05-experiencia", 35.6, 46.6, "Experiência das crianças"),
  ("cena-06-memorias", 46.6, 57.0, "Conexão emocional"),
  ("cena-07-beneficio", 57.0, 66.4, "Benefício para os pais"),
  ("cena-08-convite", 66.4, 75.8, "Convite e conversão"),
  ("cena-09-assinatura", 75.8, 85.0, "Assinatura final"),
]
# (id, start no vídeo, início na mídia, duração) — uma frase por cena
vo = [("vo1",0.5,0.00,7.40),("vo2",9.0,8.08,8.80),("vo3",20.4,17.17,4.10),("vo4",27.2,21.49,6.30),
      ("vo5",36.4,28.05,6.85),("vo6",47.6,35.17,5.45),("vo7",57.8,40.92,5.00),("vo8",67.0,46.20,7.10),
      ("vo9",76.2,53.49,6.19)]
# legendas: cada trecho consome as palavras transcritas em ordem (assets/audio/narracao-palavras.json)
chunks = ["Você é de Sertãozinho e precisa","de um lugar de confiança","para cuidar do seu filho enquanto","trabalha ou resolve seus compromissos?",
  "A gente sabe que,","com uma rotina tão corrida,","encontrar um lugar onde seu filho","possa receber carinho, atenção e cuidado","faz toda a diferença.",
  "É por isso que você precisa conhecer","o Hotelzinho Espaço Kid Mais!",
  "Um espaço pensado","para acolher as crianças","e tornar cada momento da infância","ainda mais especial.",
  "Aqui, brincar é descobrir,","compartilhar sorrisos,","fazer novas amizades","e viver momentos cheios de alegria.",
  "Porque a infância é feita","de pequenas experiências","que se transformam em grandes memórias.",
  "E enquanto seu filho se diverte,","você pode cuidar dos seus compromissos","com mais tranquilidade.",
  "Que tal conhecer de perto tudo isso?","Clique em Enviar mensagem,","converse com nossa equipe pelo WhatsApp","e agende sua visita.",
  "Hotelzinho Espaço Kid Mais.","Mais tranquilidade para os pais.","Mais alegria para as crianças!"]
words = [w for w in json.load(open(os.path.join(ROOT,"assets/audio/narracao-palavras.json")))["words"] if not w["text"].startswith("[")]
def to_root(m):
    for _, st, ms, d in vo:
        if ms - 0.05 <= m <= ms + d + 0.05: return round(st + m - ms, 2)
    raise ValueError(m)
caps, wi = [], 0
for ch in chunks:
    n = len(ch.split()); ws = words[wi:wi+n]; wi += n
    assert [w["text"] for w in ws] == ch.split(), (ch, [w["text"] for w in ws])
    caps.append({"inicio": to_root(ws[0]["start"]), "fim": to_root(min(ws[-1]["end"], 59.68)), "texto": ch})
palavras = [{"palavra": w["text"], "tempo": to_root(w["start"])} for w in words]
# fecha lacunas curtas para a legenda não piscar
for i in range(len(caps) - 1):
    if 0 < caps[i+1]["inicio"] - caps[i]["fim"] < 0.6: caps[i]["fim"] = caps[i+1]["inicio"]
# legendas na tela: ocultas nas cenas 8 e 9, onde o texto principal já diz o mesmo
hide_from = 66.4
for c in caps: c["na_tela"] = c["inicio"] < hide_from

sfx = [  # (tempo no vídeo, tipo, volume) — alinhados às batidas das composições
  (0.02,"whoosh",0.5),(0.05,"pop",0.5),(0.30,"pop",0.5),(0.62,"whoosh",0.25),(0.92,"pop",0.4),(1.07,"pop",0.4),(1.45,"tick",0.4),
  (3.20,"whoosh",0.4),(3.45,"brilho",0.4),(4.32,"pop",0.28),(4.57,"pop",0.28),(4.82,"pop",0.28),(6.90,"tick",0.4),
  (8.08,"whoosh",0.5),(8.70,"whoosh",0.35),(9.60,"whoosh",0.35),(10.00,"tick",0.35),(10.35,"tick",0.35),(10.20,"pop",0.3),(10.80,"pop",0.45),
  (13.40,"whoosh",0.4),(13.95,"brilho",0.4),(14.42,"pop",0.45),(15.20,"pop",0.3),(15.72,"pop",0.3),(16.95,"brilho",0.35),
  (19.08,"whoosh",0.5),(19.45,"whoosh",0.3),(20.32,"destaque",0.5),(20.60,"brilho",0.35),(20.82,"whoosh",0.22),(21.02,"whoosh",0.22),(21.77,"pop",0.4),(23.17,"pop",0.5),
  (26.08,"whoosh",0.45),(26.55,"whoosh",0.25),(26.97,"pop",0.35),(27.42,"pop",0.35),(28.62,"pop",0.5),(29.30,"brilho",0.3),(30.42,"pop",0.45),(32.02,"pop",0.45),
  (35.28,"whoosh",0.5),(36.00,"whoosh",0.35),(36.24,"whoosh",0.3),(37.45,"whoosh",0.3),(37.67,"pop",0.4),(37.78,"brilho",0.4),
  (40.25,"whoosh",0.25),(40.55,"whoosh",0.3),(40.90,"tick",0.35),(41.12,"pop",0.45),(42.67,"pop",0.45),(42.92,"confete",0.5),
  (46.28,"whoosh",0.25),(46.80,"whoosh",0.2),(49.10,"brilho",0.25),(51.65,"pop",0.25),(51.87,"destaque",0.45),(52.22,"pop",0.4),
  (56.68,"whoosh",0.4),(57.30,"whoosh",0.22),(57.77,"pop",0.35),(58.02,"pop",0.4),(58.42,"pop",0.25),(61.75,"whoosh",0.35),(61.97,"pop",0.45),(62.52,"pop",0.25),
  (66.08,"whoosh",0.55),(66.57,"pop",0.35),(66.67,"pop",0.35),(66.77,"pop",0.35),(66.92,"whoosh",0.3),(67.22,"pop",0.55),(69.12,"pop",0.4),(69.32,"tick",0.35),
  (70.77,"whoosh",0.4),(72.30,"tick",0.4),(72.96,"destaque",0.45),
  (75.48,"whoosh",0.5),(76.02,"destaque",0.5),(76.27,"pop",0.35),(76.42,"brilho",0.35),(76.62,"pop",0.35),(78.67,"pop",0.35),(80.47,"pop",0.35),(82.32,"brilho",0.45),(82.62,"tick",0.4),
]
music = [  # seções da trilha (evolução pedida no briefing)
  {"inicio":0.0,"fim":8.4,"clima":"dinamico"},{"inicio":8.4,"fim":19.4,"clima":"leve"},
  {"inicio":19.4,"fim":35.6,"clima":"alegre"},{"inicio":35.6,"fim":46.6,"clima":"alegre_cheio"},
  {"inicio":46.6,"fim":57.0,"clima":"delicado"},{"inicio":57.0,"fim":66.4,"clima":"acolhedor"},
  {"inicio":66.4,"fim":85.0,"clima":"comercial"}]
transitions = [{"tempo":t,"forma":f} for t,f in [(8.4,"circulo"),(19.4,"diagonal"),(26.4,"bolhas"),(35.6,"onda"),(46.6,"suave"),(57.0,"circulo"),(66.4,"diagonal"),(75.8,"onda")]]

out = {
  "projeto":"Hotelzinho Espaço Kid Mais — campanha 85s","fps":FPS,"duracao":DUR,"frames":int(FPS*DUR),
  "resolucao":[1080,1920],
  "narracao":{"arquivo":"assets/audio/narracao-kidmais.mp3","voz":"Vitoria (vjVNnbXz7eaZxrKoH3V8)","modelo":"eleven_v4",
              "trechos":[{"id":i,"inicio":s,"media_inicio":m,"duracao":d} for i,s,m,d in vo]},
  "cenas":[{"id":i,"inicio":s,"fim":e,"titulo":t} for i,s,e,t in scenes],
  "legendas":caps,
  "palavras_no_video":palavras,
  "sfx":[{"tempo":t,"tipo":k,"volume":v} for t,k,v in sfx],
  "trilha":{"arquivo":"assets/audio/trilha-kidmais.wav","bpm":96,"secoes":music,"ducking_db":-9},
  "transicoes":transitions,
}
json.dump(out, open(os.path.join(ROOT,"TIMELINE.json"),"w"), ensure_ascii=False, indent=2)
print(len(caps),"legendas;",len(sfx),"sfx; ultima fala termina em", max(s+d for _,s,_,d in vo))
