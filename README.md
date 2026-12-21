# mon-grimoire
## Sécurité : politique CSP

`index.html` contient une politique de sécurité (balise `Content-Security-Policy`) qui n'autorise que le script de l'application (par empreinte), les images et l'API de Scryfall, et le serveur Supabase du projet.

**Après toute modification du `<script>` de `index.html`, lancer :** `python3 tools/update-csp.py` (ou `--check` pour vérifier). Sans cela le navigateur bloque le script et la page reste vide.
Si un nouveau site doit être contacté (autre API, autres images), l'ajouter dans la balise CSP.
