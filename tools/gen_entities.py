#!/usr/bin/env python3
"""Génère les 5 pages d'entités de SEYS GROUP (export autonome, statique).

Usage : python3 site/tools/gen_entities.py
Sortie : site/entities/<slug>.html pour chaque slug de ENTITIES.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons import icon
from entities_data import ENTITIES

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "entities")

NAV_HEAD = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{meta_desc}">
<link rel="icon" type="image/svg+xml" href="../assets/svg/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<script src="https://cdn.tailwindcss.com"></script>
<script>
tailwind.config = {{
  theme: {{ extend: {{
    colors: {{ nuit:'#0F2E4B', bleu:'#1E5FA8', turquoise:'#0CCBDA', ambre:'#F5B31B', gris:'#A9A9A9', cyan:'#9CFDFD', texte:'#1B2A3A', doux:'#5A6878', fond:'#EAF1FA' }},
    fontFamily: {{ sans: ['Poppins','system-ui','sans-serif'] }},
    boxShadow: {{ soft:'0 20px 60px -24px rgba(15,46,75,.35)' }}
  }} }}
}}
</script>
<link rel="stylesheet" href="../assets/css/style.css">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>
</head>
<body class="bg-blanc antialiased">
"""

NAV = """<header class="nav fixed top-0 inset-x-0 z-50">
  <div class="container-seys flex items-center justify-between py-3">
    <a href="../index.html" class="nav-brand flex items-center gap-2.5 group">
      <svg viewBox="-2 -2 124 52" class="h-10 w-auto" aria-hidden="true">
        <path d="M34 24 C34 10 56 10 60 24 C64 10 114 10 118 24 C114 38 64 38 60 24 C56 38 34 38 34 24 Z" stroke="#0CCBDA" stroke-width="4" stroke-linecap="round" fill="none"/>
      </svg>
      <span class="font-display text-xl text-white leading-none">seys <span class="text-turquoise group-hover:text-ambre transition-colors">group</span></span>
    </a>
    <nav class="hidden lg:flex items-center gap-7">
      <a class="nav-link" href="../index.html#accueil">Accueil</a>
      <a class="nav-link" href="../index.html#qui-sommes-nous">Qui sommes-nous</a>
      <a class="nav-link" href="../index.html#univers">Nos univers</a>
      <a class="nav-link" href="../index.html#entites">Nos entités</a>
      <a class="nav-link" href="../index.html#contact">Contact</a>
    </nav>
    <div class="flex items-center gap-3">
      <a href="../index.html#contact" class="btn-primary hidden sm:inline-flex">Nous contacter</a>
      <button class="burger md:hidden" aria-label="Ouvrir le menu" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>

<div class="mobile-menu fixed inset-0 z-40 bg-nuit/97 backdrop-blur-xl flex flex-col justify-center px-8">
  <p class="section-tag text-turquoise mb-6">Menu</p>
  <nav class="flex flex-col gap-2">
    <a href="../index.html#accueil">Accueil</a>
    <a href="../index.html#qui-sommes-nous">Qui sommes-nous</a>
    <a href="../index.html#univers">Nos univers</a>
    <a href="../index.html#entites">Nos entités</a>
    <a href="../index.html#contact">Contact</a>
  </nav>
  <div class="mt-10 flex flex-col gap-4">
    <a class="btn-primary text-center w-fit" href="../espace-membre.html">Espace membre</a>
    <p class="text-white/60 text-sm">Lot IM 43 A Anjomakely · Antananarivo · seys@seys.mg</p>
  </div>
</div>
"""

FOOTER = """<footer class="bg-nuit text-white/80 pt-16 pb-8">
  <div class="container-seys grid gap-12 md:grid-cols-[1.2fr_1fr_1fr]">
    <div>
      <a href="../index.html" class="flex items-center gap-2.5">
        <svg viewBox="-2 -2 124 52" class="h-10 w-auto" aria-hidden="true"><path d="M34 24 C34 10 56 10 60 24 C64 10 114 10 118 24 C114 38 64 38 60 24 C56 38 34 38 34 24 Z" stroke="#0CCBDA" stroke-width="4" stroke-linecap="round" fill="none"/></svg>
        <span class="font-display text-xl text-white leading-none">seys <span class="text-turquoise">group</span></span>
      </a>
      <p class="mt-5 text-sm leading-relaxed text-white/60 font-light max-w-xs">Conseil, formation, informatique, mobilité et énergie solaire. Un seul groupe, un seul interlocuteur, à Antananarivo.</p>
      <p class="mt-5 text-xs text-white/40 leading-relaxed">NIF 3020265527 · STAT 70202 11 2026 0 11592</p>
    </div>
    <div>
      <p class="text-[0.7rem] font-bold uppercase tracking-[0.22em] text-turquoise">Navigation</p>
      <ul class="mt-4 space-y-2.5 text-sm">
        <li><a href="../index.html#qui-sommes-nous" class="hover:text-white transition-colors">Qui sommes-nous</a></li>
        <li><a href="../index.html#univers" class="hover:text-white transition-colors">Nos univers</a></li>
        <li><a href="../index.html#entites" class="hover:text-white transition-colors">Nos entités</a></li>
        <li><a href="../espace-membre.html" class="hover:text-white transition-colors">Espace membre</a></li>
      </ul>
    </div>
    <div>
      <p class="text-[0.7rem] font-bold uppercase tracking-[0.22em] text-turquoise">Nous joindre</p>
      <ul class="mt-4 space-y-2.5 text-sm">
        <li>Lot IM 43 A Anjomakely<br>Antananarivo, Madagascar</li>
        <li><a href="tel:+261344192443" class="hover:text-white transition-colors">+261 34 41 924 43</a><br><a href="tel:+261360876283" class="hover:text-white transition-colors">+261 36 08 762 83</a></li>
        <li><a href="mailto:seys@seys.mg" class="hover:text-white transition-colors">seys@seys.mg</a></li>
        <li><a href="https://wa.me/261344192443" target="_blank" rel="noopener" class="hover:text-white transition-colors">WhatsApp +261 34 41 924 43</a></li>
      </ul>
    </div>
  </div>
  <div class="container-seys mt-12 pt-6 border-t border-white/10 flex flex-col md:flex-row items-center justify-between gap-3 text-xs text-white/45">
    <p>© 2026 SEYS GROUP. Tous droits réservés.</p>
    <div class="flex items-center gap-5">
      <a href="../index.html" class="hover:text-white transition-colors">Mentions légales</a>
      <a href="../index.html" class="hover:text-white transition-colors">Politique de confidentialité</a>
    </div>
  </div>
</footer>
"""

def page(e, all_slugs):
    c = e["color"]; on = e["on_color"]
    others = [o for o in ENTITIES if o["slug"] != e["slug"]]
    activities = []
    for i, (t, d) in enumerate(e["activities"]):
        ico = icon(e["icons"][i], "w-7 h-7", on, 2)
        activities.append(f"""
        <article class="reveal card-tile reveal-inner rounded-2xl border border-gris/20 bg-white p-6 flex flex-col gap-4 shadow-soft">
          <div class="flex items-center gap-4">
            <span class="grid place-items-center w-14 h-14 rounded-2xl" style="background:{c};color:{on}">{ico}</span>
            <span class="font-display text-3xl leading-none" style="color:{c}">{i+1:02d}</span>
          </div>
          <h3 class="font-semibold text-lg text-texte">{t}</h3>
          <p class="text-sm leading-relaxed text-doux">{d}</p>
        </article>""")
    act_html = "".join(activities)

    forts = []
    for j, f in enumerate(e["forts"]):
        forts.append(f"""
        <div class="reveal flex items-start gap-4">
          <span class="grid place-items-center w-10 h-10 shrink-0 rounded-full" style="background:{c};color:{on}">{icon("check","w-5 h-5",on,2.5)}</span>
          <p class="pt-1.5 font-medium text-texte">{f}</p>
        </div>""")
    fort_html = "".join(forts)

    related = []
    for o in others:
        onc = o["on_color"]
        related.append(f"""
        <a class="reveal entity-link group flex items-center gap-4 rounded-2xl border border-gris/25 bg-white p-5 hover:-translate-y-1 transition-all" href="{o['slug']}.html" style="box-shadow:0 12px 30px -18px rgba(15,46,75,.3)">
          <span class="grid place-items-center w-12 h-12 rounded-xl shrink-0 transition-transform group-hover:scale-110" style="background:{o['color']};color:{onc}">{icon(o['icons'][0],"w-6 h-6",onc,2)}</span>
          <span><span class="block text-[0.62rem] font-bold tracking-[0.22em]" style="color:{o['color']}">{o['name']}</span><span class="block font-semibold text-texte leading-snug">{o['tagline']}</span></span>
          <span class="ml-auto text-gris transition-all group-hover:translate-x-1 group-hover:text-ambre">{icon("arrow","w-5 h-5")}</span>
        </a>""")
    related_html = "".join(related)

    title = f"{e['name']} — SEYS GROUP"
    meta_desc = f"{e['name']} — {e['tagline']}. {e['intro']}"

    return f"""{NAV_HEAD.format(title=title, meta_desc=meta_desc)}
<a href="../index.html" class="fixed top-4 left-4 z-[60] hidden lg:inline-flex items-center gap-1.5 rounded-full bg-nuit/80 hover:bg-nuit text-white text-sm font-medium px-4 py-2 backdrop-blur transition-colors">← Accueil</a>

<!-- ══════════ HERO BANDEAU ══════════ -->
<section class="entity-hero relative overflow-hidden bg-nuit text-white">
  <div class="hero-grid"></div>
  <div class="hero-orb a" data-depth="0.35"></div>
  <div class="hero-orb b" data-depth="0.55"></div>
  <div class="container-seys relative z-[2] py-24 md:py-32">
    <p class="section-tag"><span class="dot"></span> SEYS GROUP · ENTITÉ</p>
    <h1 class="entity-name font-display mt-6 leading-none" style="color:{c}">{e['name']}</h1>
    <p class="entity-tagline mt-7 text-xl md:text-2xl text-white/85 font-light max-w-2xl">{e['tagline']}</p>
    <div class="mt-9 flex flex-wrap gap-4">
      <a href="../index.html#contact" class="btn-primary inline-flex items-center gap-2">Nous contacter {icon("arrow","w-4 h-4")}</a>
      <a href="tel:+261344192443" class="inline-flex items-center gap-2 rounded-full border border-white/25 text-white px-7 py-3.5 font-semibold transition-all hover:bg-white/10 hover:-translate-y-0.5">{icon("phone","w-4 h-4")} +261 34 41 924 43</a>
    </div>
    <div class="mt-12 flex flex-wrap gap-x-8 gap-y-3 text-[0.72rem] uppercase tracking-[0.2em] text-white/50">
      <span class="inline-flex items-center gap-2">{icon("pin","w-4 h-4")} Lot IM 43 A Anjomakely, Antananarivo</span>
      <span class="inline-flex items-center gap-2">{icon("mail","w-4 h-4")} seys@seys.mg</span>
    </div>
  </div>
</section>

<main>
<!-- ══════════ PRÉSENTATION ══════════ -->
<section class="container-seys py-16 md:py-20">
  <div class="grid gap-12 md:grid-cols-[1fr_1.4fr] items-start">
    <div class="reveal">
      <p class="section-tag text-bleu"><span class="dot"></span> Présentation</p>
      <h2 class="font-display text-3xl md:text-4xl mt-4 text-texte">Le pôle<br>{e['name']}</h2>
    </div>
    <div class="reveal">
      <p class="text-lg leading-relaxed text-doux font-light">{e['intro']}</p>
      <p class="mt-5 inline-flex items-center gap-2 rounded-full px-4 py-2 text-xs font-semibold" style="background:{c}1A;color:{c}">Sous le groupe SEYS · Antananarivo</p>
    </div>
  </div>
</section>

<!-- ══════════ ACTIVITÉS ══════════ -->
<section class="bg-fond/60 border-y border-gris/20 py-16 md:py-20">
  <div class="container-seys">
    <div class="reveal flex flex-wrap items-end justify-between gap-6 mb-10">
      <div>
        <p class="section-tag text-bleu"><span class="dot"></span> Nos activités</p>
        <h2 class="font-display text-3xl md:text-4xl mt-4 text-texte">Ce que nous faisons</h2>
      </div>
      <p class="max-w-md text-sm text-doux">{len(e['activities'])} activités principales, pensées pour votre structure.</p>
    </div>
    <div class="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
      {act_html}
    </div>
  </div>
</section>

<!-- ══════════ POURQUOI ══════════ -->
<section class="container-seys py-16 md:py-24">
  <div class="reveal max-w-3xl">
    <p class="section-tag text-bleu"><span class="dot"></span> Pourquoi nous choisir</p>
    <h2 class="font-display text-3xl md:text-4xl mt-4 text-texte">Le meilleur du groupe</h2>
  </div>
  <div class="reveal mt-10 grid gap-6 md:grid-cols-3">
    {fort_html}
  </div>
</section>

<!-- ══════════ CTA ══════════ -->
<section class="container-seys pb-16 md:pb-24">
  <div class="reveal rounded-3xl overflow-hidden relative" style="background:linear-gradient(135deg,{c},{c}DD)">
    <div class="absolute -right-16 -top-16 w-72 h-72 rounded-full opacity-20" style="background:#fff"></div>
    <div class="relative p-8 md:p-12 text-center" style="color:{on}">
      <h2 class="font-display text-2xl md:text-3xl">Un projet, une demande ?</h2>
      <p class="mt-3 text-sm opacity-85 max-w-lg mx-auto">Parlons de vos besoins — ce groupe vous accompagne du premier contact à la mise en œuvre.</p>
      <div class="mt-7 flex flex-wrap justify-center gap-4">
        <a href="../index.html#contact" class="inline-flex items-center gap-2 rounded-full bg-nuit text-white font-semibold px-7 py-3.5 transition-all hover:-translate-y-0.5 hover:shadow-xl">Nous contacter {icon("arrow","w-4 h-4")}</a>
        <a href="tel:+261344192443" class="inline-flex items-center gap-2 rounded-full border-2 font-semibold px-7 py-3.5 transition-all hover:-translate-y-0.5" style="border-color:{on};color:{on}">{icon("phone","w-4 h-4")} +261 34 41 924 43</a>
      </div>
    </div>
  </div>
</section>

<!-- ══════════ AUTRES ENTITÉS ══════════ -->
<section class="container-seys pb-20 md:pb-24">
  <p class="section-tag text-bleu text-center mb-8"><span class="dot"></span> Nos univers</p>
  <div class="grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
    {related_html}
  </div>
</section>
</main>

{FOOTER}

<!-- bouton retour en haut -->
<button id="back-top" aria-label="Retour en haut" class="fixed bottom-6 right-6 z-40 w-12 h-12 rounded-full bg-ambre text-nuit shadow-[0_10px_30px_-8px_rgba(245,179,27,.7)] grid place-items-center opacity-0 pointer-events-none transition-all duration-300">
  <svg class="w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5m0 0-6 6m6-6 6 6"/></svg>
</button>

<!-- toast -->
<div id="toast" role="status" aria-live="polite" class="fixed bottom-6 left-1/2 -translate-x-1/2 z-[60] max-w-md w-[92%] rounded-2xl border bg-white/95 backdrop-blur px-5 py-3.5 text-center text-sm font-medium opacity-0 -translate-y-3 pointer-events-none transition-all duration-300 shadow-soft"></div>

<script src="../assets/js/main.js"></script>
<script>
if (window.gsap && window.ScrollTrigger && !matchMedia('(prefers-reduced-motion: reduce)').matches) {{
  gsap.registerPlugin(ScrollTrigger);
  gsap.fromTo('.entity-hero .section-tag', {{y:24, opacity:0}}, {{y:0, opacity:1, duration:.8, ease:'power3.out', delay:.15}});
  gsap.fromTo('.entity-name', {{y:40, opacity:0}}, {{y:0, opacity:1, duration:1, ease:'power3.out', delay:.3}});
  gsap.fromTo('.entity-tagline', {{y:30, opacity:0}}, {{y:0, opacity:1, duration:.9, ease:'power3.out', delay:.5}});
}}
</script>
</body>
</html>
"""

def main():
    os.makedirs(OUT, exist_ok=True)
    for e in ENTITIES:
        path = os.path.join(OUT, e["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(page(e, [o["slug"] for o in ENTITIES]))
        print("wrote", path)

if __name__ == "__main__":
    main()
