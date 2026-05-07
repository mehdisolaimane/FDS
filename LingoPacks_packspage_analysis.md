# Analyse de capture - LingoPacks Packs Page

## Page detectee

La capture `packspage.png` montre une page catalogue de **LingoPacks** dediee au choix d'un pack de langue.

Type probable de page :
- Page catalogue publique
- Page de selection de packs
- Etape pre-achat avant inscription, paiement ou connexion

Fichier analyse :
- `packspage.png`

Le contenu visible est centre sur trois offres :
- Pack Francais
- Pack Anglais
- Pack Espagnol

## Sections UI visibles

### 1. Header / Navigation

Elements visibles :
- Logo `LingoPacks`
- Navigation principale : `Accueil`, `Packs`, `Comment ça marche`
- Bouton : `Se connecter`

Role probable :
- Navigation entre les pages publiques
- Acces a la connexion

### 2. En-tete de catalogue

Elements visibles :
- Libelle : `CATALOGUE`
- Titre : `Choisissez votre langue cible`
- Texte : `Chaque pack contient les 4 étapes complètes. Un seul achat, un parcours certifiant.`

Role probable :
- Presenter la page de choix des packs
- Expliquer que chaque pack inclut un parcours complet

### 3. Grille de packs

La page affiche trois cartes de pricing.

#### Pack Francais

Donnees visibles :
- Code : `FR`
- Nom : `Pack Français`
- Niveau : `Tous niveaux · A1 → C1`
- Prix : `49€ / pack`
- CTA : `Acheter →`
- Inclus :
  - Test de niveau, video ou QCM
  - Grammaire, conjugaison et orthographe francaise
  - Exercices + resumes PDF
  - Certificat officiel LingoPacks

#### Pack Anglais

Donnees visibles :
- Code : `GB`
- Nom : `Pack Anglais`
- Niveau : `Tous niveaux · A1 → C2`
- Prix : `59€ / pack`
- CTA : `Acheter →`
- Inclus :
  - Test de niveau, video ou QCM
  - Business English, IELTS et preparation aux entretiens
  - Exercices + resumes PDF
  - Certificat officiel LingoPacks

#### Pack Espagnol

Donnees visibles :
- Code : `ES`
- Nom : `Pack Espagnol`
- Niveau : `Tous niveaux · A1 → C1`
- Prix : `49€ / pack`
- CTA : `Acheter →`
- Inclus :
  - Test de niveau, video ou QCM
  - Espagnol conversationnel, subjuntivo et DELE prep
  - Exercices + resumes PDF
  - Certificat officiel LingoPacks

### 4. Footer

Elements visibles :
- Logo `LingoPacks`
- Description de la plateforme
- Liens `Packs` : Pack Français, Pack Anglais, Pack Espagnol
- Liens `Plateforme` : Comment ça marche, Nos certificats, Professeurs IA
- Copyright `© 2026 LingoPacks. Tous droits réservés.`
- Mention `Paiement sécurisé · SSL · 256-bit`

## Composants UI probables

- `PacksPage`
- `Header`
- `CatalogHero`
- `PricingGrid`
- `PackCard`
- `LanguageCodeBadge`
- `LevelBadge`
- `FeatureList`
- `FeatureItem`
- `Price`
- `PurchaseButton`
- `Footer`
- `FooterLinkGroup`

## Donnees affichees

```ts
const packs = [
  {
    code: "FR",
    name: "Pack Français",
    levels: "A1 → C1",
    price: 49,
    features: [
      "Test de niveau (vidéo ou QCM)",
      "Grammaire, conjugaison & orthographe française",
      "Exercices + résumés PDF",
      "Certificat officiel LingoPacks"
    ]
  },
  {
    code: "GB",
    name: "Pack Anglais",
    levels: "A1 → C2",
    price: 59,
    features: [
      "Test de niveau (vidéo ou QCM)",
      "Business English, IELTS & préparation aux entretiens",
      "Exercices + résumés PDF",
      "Certificat officiel LingoPacks"
    ]
  },
  {
    code: "ES",
    name: "Pack Espagnol",
    levels: "A1 → C1",
    price: 49,
    features: [
      "Test de niveau (vidéo ou QCM)",
      "Espagnol conversationnel, subjuntivo & DELE prep",
      "Exercices + résumés PDF",
      "Certificat officiel LingoPacks"
    ]
  }
];
```

## Flux utilisateur probables

### Acheter un pack

1. L'utilisateur arrive sur `/packs`.
2. Il compare les trois cartes.
3. Il clique sur `Acheter →`.
4. Il est dirige vers une page checkout, inscription ou detail de pack.

### Connexion avant achat

1. L'utilisateur clique sur `Se connecter`.
2. Il s'authentifie.
3. Il revient au catalogue ou arrive dans son espace apprenant.

### Navigation informative

1. L'utilisateur clique sur `Comment ça marche`.
2. Il consulte le parcours.
3. Il revient choisir un pack.

## System Design Map

### Frontend

Routes probables :

```txt
/packs
/packs/francais
/packs/anglais
/packs/espagnol
/checkout?pack=fr
/checkout?pack=gb
/checkout?pack=es
/login
/comment-ca-marche
```

Structure probable :

```txt
PacksPage
  Header
  CatalogHero
  PricingGrid
    PackCard
      LanguageCode
      PackTitle
      LevelBadge
      FeatureList
      Price
      PurchaseButton
  Footer
```

### Backend

Services probables :
- Catalogue
- Authentification
- Paiement
- Inscriptions aux packs
- Progression pedagogique
- Certificats

Entites probables :

```ts
type Pack = {
  id: string;
  languageCode: string;
  title: string;
  levelMin: string;
  levelMax: string;
  priceCents: number;
  currency: "EUR";
  features: string[];
  active: boolean;
};

type Enrollment = {
  id: string;
  userId: string;
  packId: string;
  status: "active" | "completed" | "cancelled";
};
```

API possible :

```txt
GET  /api/packs
GET  /api/packs/:id
POST /api/checkout/session
```

## Hypotheses d'implementation

- Les cartes peuvent etre rendues depuis un tableau statique ou une API catalogue.
- Les prix sont publics et probablement fixes.
- Le bouton `Acheter →` declenche une redirection vers checkout ou signup.
- Le pack Anglais est plus cher car il va jusqu'a C2 et inclut IELTS/entretiens.
- Le footer est partage avec les autres pages publiques.

## Limites de l'analyse

- Analyse basee uniquement sur `packspage.png`.
- FDS n'etait pas disponible localement.
- Aucun DOM, code source, CSS ou comportement JavaScript n'a ete inspecte.
- Les routes, APIs et schemas sont inferes.
- Les etats mobile, hover, focus, loading et erreurs ne sont pas visibles.
