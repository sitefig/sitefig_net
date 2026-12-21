---
title: Gérer les redirections lors d'une refonte de site
slug: redirections-refonte
description: De nouvelles adresses demandent des redirections depuis les anciennes. Évitez erreurs et longues chaînes après la mise en ligne.
plan: golive
keyword: redirections nouveau site
week: 3
cta: golive
lang: fr
---

Une refonte change souvent les adresses. Les favoris, les liens d'autres sites et les résultats de recherche pointent encore vers les anciennes. Sans redirection, le visiteur arrive sur une page d'erreur et la page perd sa place dans les résultats.

## Faites d'abord une liste

Rassemblez toutes les adresses actuelles à partir du sitemap, de l'export du CMS et des statistiques avant la mise en ligne du nouveau site. Ensuite, l'ancien site n'existe plus. Décidez pour chaque adresse :

- déplacée : notez la nouvelle adresse ;
- fusionnée : notez la page qui l'a reprise ;
- supprimée volontairement sans remplacement : répondez avec le statut 410.

## Une seule étape avec le statut 301

Redirigez chaque ancienne adresse directement vers la destination finale. Chaque étape de plus prend du temps, et les robots d'exploration n'en suivent qu'un nombre limité. Regardez aussi les règles d'une refonte précédente, car c'est là que naissent les chaînes.

```
location = /ancien-chemin {
    return 301 https://www.example.com/nouveau-chemin;
}
```

N'envoyez pas tout vers la page d'accueil. Le visiteur n'y trouve pas ce que le lien promettait, et les moteurs de recherche traitent ce renvoi comme une page manquante.

## Vos liens et les variantes du domaine

Adaptez le menu, le pied de page et les textes pour qu'ils pointent directement vers la nouvelle adresse. Testez aussi http et https, avec et sans www. Les quatre doivent arriver à la même adresse en une étape.

## Après la mise en ligne

Demandez chaque ancienne adresse et notez le résultat. sus.bot signale les [codes de statut et les redirections](/checks/seo-status-and-redirects/), dont les chaînes, les boucles et les liens internes qui redirigent encore.

Le [contrôle avant mise en ligne](/go-live/) coûte 49 EUR TVA incluse pour 500 pages et les résultats restent dans votre compte. Voyez la [checklist](/checklist/), les [tarifs](/pricing/) et [le noindex après la mise en ligne](/blog/noindex-apres-mise-en-ligne/).
