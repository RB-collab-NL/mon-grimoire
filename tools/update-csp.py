#!/usr/bin/env python3
"""Recalcule l'empreinte (hash) du script de index.html dans la politique de sécurité (CSP).
À lancer après TOUTE modification du <script> de index.html, sinon le navigateur le bloque et la page reste vide.
Usage : python3 tools/update-csp.py          (met à jour)   |   python3 tools/update-csp.py --check   (vérifie seulement)"""
import base64,hashlib,re,sys,pathlib
p=pathlib.Path(__file__).resolve().parent.parent/"index.html"
s=p.read_text(encoding="utf-8")
scripts=re.findall(r"<script>(.*?)</script>",s,re.S)
if len(scripts)!=1: sys.exit(f"Erreur : {len(scripts)} script(s) en ligne trouvé(s), 1 attendu")
h="sha256-"+base64.b64encode(hashlib.sha256(scripts[0].encode("utf-8")).digest()).decode()
m=re.search(r"'sha256-[A-Za-z0-9+/=]+'",s)
if not m: sys.exit("Erreur : balise CSP introuvable dans index.html")
if m.group(0)=="'"+h+"'": print("CSP à jour :",h); sys.exit(0)
if "--check" in sys.argv: sys.exit("CSP PÉRIMÉE : lancer python3 tools/update-csp.py")
p.write_text(s.replace(m.group(0),"'"+h+"'",1),encoding="utf-8");print("CSP mise à jour :",h)
