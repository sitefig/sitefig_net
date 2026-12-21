---
title: Des formulaires qui semblent envoyés mais n'arrivent jamais
slug: tester-formulaires
description: Un formulaire en panne vous coûte des demandes sans que vous le sachiez. Les contrôles à faire avant la mise en ligne.
plan: golive
keyword: tester formulaire site web
week: 5
cta: golive
lang: fr
---

Le visiteur remplit le formulaire, clique sur envoyer et pense que c'est fait. La demande n'arrive jamais et vous n'en savez rien. C'est un client manqué.

## Les causes

- Un champ sans attribut name. Le navigateur n'envoie alors pas sa valeur.
- Une action qui renvoie une erreur, parce que le traitement n'a pas suivi lors du déménagement.
- Une action qui pointe encore vers le serveur de test.
- Une action mailto:, qui ne fonctionne que si le visiteur a configuré un logiciel de messagerie.

## Testez comme un visiteur

1. Envoyez chaque formulaire avec des données valides et vérifiez qu'il arrive là où quelqu'un le lit. Regardez aussi le dossier des courriers indésirables.
2. Laissez un champ obligatoire vide et lisez le message d'erreur. Dit-il quel champ et comment corriger ?
3. Collez du texte dans chaque champ. Bloquer le collage complique la vie des personnes qui utilisent un gestionnaire de mots de passe ou qui ont un handicap moteur.
4. Testez sur un téléphone.

Safari sur iPhone zoome sur les champs dont le texte est inférieur à 16 pixels. Donnez donc aux champs de saisie au moins 16px. Ne désactivez pas le zoom, car certains visiteurs en ont besoin.

## La vie privée dans la même passe

Vérifiez que le formulaire envoie en HTTPS, qu'un lien vers la politique de confidentialité se trouve près du bouton, que la case marketing est décochée et que vous ne demandez que le nécessaire.

## Contrôle sur tout le site

sus.bot vérifie les [formulaires qui perdent la saisie](/checks/qa-broken-forms/), le [collage bloqué](/checks/qa-usability-rules/) et la [vie privée dans les formulaires](/checks/privacy-forms/). Vous seul pouvez vérifier que le courriel arrive dans votre boîte.

Le [contrôle avant mise en ligne](/go-live/) coûte 49 EUR TVA incluse pour 500 pages. Voyez la [checklist](/checklist/) et les [tarifs](/pricing/).
