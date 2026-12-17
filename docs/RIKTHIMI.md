# Rikthimi te një version i mirë

Çdo version i qëndrueshëm i faqes ka një etiketë `faqja-vNN` (NN = numri i service worker-it te `site/sw.js`, p.sh. `faqja-v167`).

## Si rikthehet faqja
1. Gjej etiketën e fundit të mirë: `git tag -l "faqja-v*"`.
2. Rikthe vetëm faqen: `git checkout faqja-vNN -- site/ index.html` pastaj `python3 motor/kontrollo_gjithcka.py`.
3. Ngrite numrin `V` te `site/sw.js` (që pajisjet ta marrin versionin e ri), bëj commit dhe push te `main`.
4. Të dhënat (`data/`) nuk rikthehen me këtë komandë; ndryshimet e tyre ruhen te historiku i git.

## Etiketimi
Pas çdo commit-i të suksesshëm që ndryshon `site/`: `git tag faqja-v$(grep -o 'monitori-v[0-9]*' site/sw.js | grep -o '[0-9]*') && git push -q --tags`.
