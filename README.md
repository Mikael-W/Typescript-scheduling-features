# Scheduling — Gestion des congés

## Lancer l'application

```bash
npx tsx scheduling.ts <developer> <date>
```

**Exemple :**
```bash
npx tsx scheduling.ts thibaud 2025-04-01
```

---

## Ce qui a été implémenté (quick-wins)

### Correction — `SCHEDULE` class variable
`private static SCHEDULE = []` était partagé entre toutes les instances de `Scheduling`.
Remplacé par une propriété d'instance `private schedule: Schedule[] = []`.

### Correction — Typage TypeScript
Ajout des interfaces `Schedule` et `Squad` pour typer explicitement les données, et suppression des paramètres implicitement `any` dans `add()`.

### Ajout — Validation de la date
La date est vérifiée via regex et `Date.parse` avant toute insertion. Une erreur explicite est levée si le format est invalide.

### Ajout — Logique d'approbation
Une demande est automatiquement **approved** ou **rejected** selon la disponibilité de la squad ce jour-là.

Règle : après l'absence, la squad doit conserver :
- au moins **1 lead dev** présent
- au moins **la moitié des développeurs** présents (`Math.floor(total / 2)`)

Cette règle scale automatiquement si la squad grandit.

---

## Améliorations proposées (si temps illimité)

### Techniques

- **Persistance** : remplacer le tableau en mémoire par une base de données (PostgreSQL via Prisma, ou SQLite pour du léger) — les données sont perdues à chaque exécution actuellement.
- **API REST** : exposer les fonctionnalités via Express ou Fastify (endpoints `POST /schedules`, `GET /schedules`, `PATCH /schedules/:id/approve`) pour permettre une intégration frontend ou inter-services.
- **Tests unitaires** : couvrir `canBeAbsent()` et `add()` avec Jest — les cas limites (dernier lead, 50% des devs, date invalide) méritent une suite de tests dédiée.
- **Configuration externalisée** : sortir `TEAMS` du code source vers un fichier de config (JSON/YAML) ou une table en base, pour permettre l'ajout de squads sans modifier le code.
- **Logs structurés** : remplacer les `console.log` par un logger (Winston, Pino) avec niveaux et format JSON pour faciliter l'observabilité en production.

### Fonctionnelles

- **Support multi-jours** : accepter une plage de dates (`date_start`, `date_end`) et vérifier la disponibilité de la squad sur chaque jour de la période.
- **Types d'absence** : distinguer congés payés, RTT, maladie — avec des règles métier potentiellement différentes selon le type.
- **Workflow de validation** : ajouter un statut `pending` et permettre à un manager de valider ou refuser manuellement avant l'approbation automatique.
- **Notifications** : envoyer un email ou message Slack au développeur et à son lead dès qu'une demande change de statut.
- **Solde de congés** : suivre un quota par développeur et bloquer les demandes si le solde est épuisé.
- **Vue calendrier** : exposer un endpoint ou générer un fichier iCal pour visualiser les absences par squad sur une période donnée.
