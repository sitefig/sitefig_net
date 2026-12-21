---
title: Vérifiez le noindex avant de mettre votre site en ligne
slug: noindex-apres-mise-en-ligne
description: Un seul réglage du site de test peut écarter votre nouveau site de Google. Voici comment le vérifier avant la mise en ligne.
plan: golive
keyword: noindex après mise en ligne
week: 1
cta: golive
lang: fr
---

Un site de test n'a rien à faire dans les résultats de recherche, donc quelqu'un désactive l'indexation. Puis le site passe en ligne et le réglage reste. Tout fonctionne, personne ne remarque rien, et les moteurs de recherche font exactement ce que le site demande : ne pas reprendre les pages.

## Où se trouve le réglage

- Dans le CMS ou le créateur de sites. WordPress a une case qui demande aux moteurs de recherche de ne pas indexer le site.
- Dans la configuration du serveur ou du CDN, qui ajoute un en-tête X-Robots-Tag. Vous ne le voyez pas dans le code source.
- Dans un gabarit qui place dans le head une balise meta robots avec la valeur noindex.

## Comment le vérifier

1. Affichez le code source d'une page et cherchez name="robots".
2. Demandez les en-têtes :

```
curl -sI https://www.example.com/ | grep -i x-robots-tag
```

3. Faites-le pour chaque type de page et chaque langue. La page d'accueil en dit peu sur le reste.

Si vous trouvez un noindex, retirez-le là où il est défini. Modifier une seule page ne sert à rien si un gabarit ou une règle du serveur le remet.

## Regardez aussi robots.txt

Les sites de test ont souvent Disallow: /. Cette ligne peut partir en production. Attention aussi à cette combinaison : si robots.txt bloque une page en noindex, un robot d'exploration ne peut pas lire le noindex. La page peut alors rester dans les résultats, sans description.

Vérifiez après le dernier déploiement, pas seulement sur l'environnement de test. Regardez encore une semaine plus tard.

## Besoin d'aide

sus.bot vérifie l'[indexabilité](/checks/seo-indexability/) et le fichier [robots.txt](/checks/seo-robots-txt/) sur les pages explorées. Vous connectez les résultats à votre assistant IA et vous pouvez demander quelles pages sont en noindex.

Le [contrôle avant mise en ligne](/go-live/) coûte 49 EUR TVA incluse pour 500 pages. Voyez aussi la [checklist](/checklist/) et les [tarifs](/pricing/).
