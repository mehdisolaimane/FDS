# Analyse de capture - LingoPacks

## Page detectee

La capture semble montrer la page d'accueil marketing de **LingoPacks**, une plateforme d'apprentissage de langues certifiante propulsee par l'intelligence artificielle.

Type probable de page :
- Landing page / page d'accueil publique
- Vitrine de packs de langues
- Point d'entree vers inscription, connexion et consultation des packs

Fichier analyse :
- `images.png`
- Dimensions observees : `1366 x 1900`

## Sections UI visibles

### 1. Navigation principale

Position : haut de page.

Elements visibles :
- Logo texte `LingoPacks`
- Liens de navigation :
  - `Accueil`
  - `Packs`
  - `Comment ça marche`
- Bouton primaire ou secondaire :
  - `Se connecter`

Role probable :
- Permettre l'acces aux grandes sections du site
- Donner un acces direct a l'authentification

### 2. Hero

Position : premier ecran, sous la navigation.

Elements visibles :
- Badge : `Cours generes par Intelligence Artificielle`
- Titre principal : `Maitrisez une langue en 90 jours`
- Texte descriptif :
  - Packs complets certifiants
  - Niveau
  - Cours structures IA
  - Exercices
  - Examen
  - Langues : francais, anglais, espagnol
- Boutons d'appel a l'action :
  - `Voir les packs`
  - `Creer un compte`
- Visuel de langues sous forme de bulles :
  - `FR` / `Francais`
  - `GB` / `English`
  - `ES` / `Español`

Role probable :
- Presenter la promesse produit
- Orienter l'utilisateur vers la decouverte des packs ou la creation de compte
- Montrer les langues disponibles des le premier ecran

### 3. Bandeau de statistiques

Position : sous le hero.

Donnees visibles :
- `7200+` etudiants certifies
- `3` langues disponibles
- `96%` taux de reussite

Role probable :
- Construire de la confiance
- Resumer la traction et la credibilite de la plateforme

### 4. Section methode

Position : deuxieme partie visible, fond bleu fonce.

Elements visibles :
- Libelle de section : `METHODE`
- Titre : `4 etapes vers la certification`
- Description :
  - Chaque pack inclut un parcours complet et structure, du test de niveau jusqu'au certificat officiel.

Role probable :
- Expliquer le parcours utilisateur
- Rassurer sur la structure du programme

### 5. Cartes d'etapes

Position : dans la section methode.

Cartes visibles :
- `ETAPE 01` - `Test de Niveau`
  - Evaluation par appel video avec un professeur ou QCM adaptatif
- `ETAPE 02` - `Cours structures`
  - Modules pedagogiques generes par IA, organises par langue et niveau, avec fiches de grammaire et vocabulaire
- `ETAPE 03` - `Documents`
  - Exercices pratiques et resumes de chaque video pour consolider et reviser
- `ETAPE 04` - `Examen & Certificat`
  - Examen final officiel suivi de la delivrance d'un certificat numerique telechargeable et partageable

Composants visibles :
- Carte sombre
- Label d'etape
- Icone coloree
- Titre
- Texte descriptif

Role probable :
- Decomposer le produit en workflow comprehensible
- Montrer la progression vers la certification

### 6. Footer

Position : bas de la capture.

Elements visibles :
- Logo `LingoPacks`
- Description courte :
  - Plateforme d'apprentissage des langues certifiante, propulsee par l'intelligence artificielle
- Groupe de liens `Packs` :
  - Pack Francais
  - Pack Anglais
  - Pack Espagnol
- Groupe de liens `Plateforme` :
  - Comment ca marche
  - Nos certificats
  - Professeurs IA
- Copyright :
  - `© 2026 LingoPacks. Tous droits reserves.`
- Mention securite paiement :
  - `Paiement securise · SSL · 256-bit`

Role probable :
- Navigation secondaire
- Liens SEO ou pages de detail
- Mentions de confiance et legales

## Composants UI probables

### Layout

- `Header`
- `NavigationMenu`
- `HeroSection`
- `CTAButton`
- `LanguageBubble`
- `StatsBar`
- `MethodSection`
- `StepCard`
- `Footer`
- `FooterLinkGroup`

### Composants atomiques probables

- `Logo`
- `NavLink`
- `Button`
- `Badge`
- `Metric`
- `IconBadge`
- `Card`
- `SectionHeading`
- `FooterLink`

### Composants de donnees probables

```ts
type LanguagePack = {
  code: "FR" | "GB" | "ES";
  label: string;
  packName: string;
  href: string;
};

type Stat = {
  value: string;
  label: string;
};

type MethodStep = {
  step: number;
  title: string;
  description: string;
  icon: string;
};

type FooterGroup = {
  title: string;
  links: Array<{
    label: string;
    href: string;
  }>;
};
```

## Donnees affichees

### Donnees marketing

- Nom de marque : `LingoPacks`
- Promesse principale : maitriser une langue en `90 jours`
- Positionnement : cours generes par intelligence artificielle
- Offre : packs complets certifiants
- Langues disponibles :
  - Francais
  - English
  - Español

### Donnees de preuve sociale

- `7200+` etudiants certifies
- `3` langues disponibles
- `96%` taux de reussite

### Donnees de parcours

- Test de niveau
- Cours structures
- Documents
- Examen et certificat

### Donnees de footer

- Liens vers packs par langue
- Liens vers pages de plateforme
- Copyright 2026
- Paiement securise SSL 256-bit

## Flux utilisateur probables

### Flux 1 - Decouverte des packs

1. L'utilisateur arrive sur la page d'accueil.
2. Il lit la promesse du hero.
3. Il clique sur `Voir les packs`.
4. Il consulte les packs disponibles.
5. Il choisit un pack francais, anglais ou espagnol.

### Flux 2 - Creation de compte

1. L'utilisateur arrive sur la page d'accueil.
2. Il clique sur `Creer un compte`.
3. Il accede a une page ou modale d'inscription.
4. Il cree son compte.
5. Il peut ensuite selectionner ou acheter un pack.

### Flux 3 - Connexion utilisateur existant

1. L'utilisateur clique sur `Se connecter`.
2. Il accede au formulaire de connexion.
3. Apres authentification, il arrive probablement dans un tableau de bord ou espace apprenant.

### Flux 4 - Comprendre la methode

1. L'utilisateur clique sur `Comment ça marche` ou descend dans la page.
2. Il consulte les 4 etapes.
3. Il comprend le parcours depuis l'evaluation initiale jusqu'au certificat.

## System Design Map

### Frontend

Pages probables :
- `/` : page d'accueil
- `/packs` : liste des packs
- `/packs/francais`
- `/packs/anglais`
- `/packs/espagnol`
- `/comment-ca-marche`
- `/login`
- `/register`
- `/certificats`
- `/professeurs-ia`

Modules UI probables :
- `Header`
- `Hero`
- `LanguagePackPreview`
- `Stats`
- `MethodSteps`
- `Footer`

Etat frontend probable :
- Etat minimal sur la page publique
- Navigation statique
- Event tracking possible sur les CTA

### Backend

Services probables :
- Authentification
- Catalogue des packs
- Gestion des inscriptions
- Paiement
- Suivi de progression
- Generation ou personnalisation IA des cours
- Gestion des examens
- Generation de certificats

Entites probables :

```ts
User
Language
Pack
CourseModule
Lesson
Exercise
PlacementTest
Exam
Certificate
Payment
Enrollment
```

### Modele de donnees possible

```ts
type User = {
  id: string;
  name: string;
  email: string;
  role: "student" | "teacher" | "admin";
};

type Pack = {
  id: string;
  languageCode: string;
  title: string;
  durationDays: number;
  includesCertificate: boolean;
  modules: CourseModule[];
};

type Enrollment = {
  id: string;
  userId: string;
  packId: string;
  status: "active" | "completed" | "cancelled";
  progressPercent: number;
};

type Certificate = {
  id: string;
  userId: string;
  packId: string;
  issuedAt: string;
  verificationUrl: string;
};
```

### Integrations probables

- Fournisseur de paiement
- Service d'email transactionnel
- Stockage de documents ou certificats PDF
- Service IA pour generation de cours, exercices ou resumes
- Outil de visioconference ou appel video pour le test de niveau
- Analytics produit pour mesurer conversions et clics CTA

### Evenements produit utiles

```ts
LandingViewed
HeroCtaClicked
PackListOpened
PackViewed
AccountCreated
LoginStarted
PlacementTestStarted
EnrollmentCreated
PaymentCompleted
CertificateIssued
```

## Hypotheses d'implementation

- La page est probablement une landing page statique ou semi-statique.
- Les statistiques peuvent etre hardcodees ou provenir d'une API marketing.
- Les packs de langues peuvent etre geres depuis un CMS ou une base de donnees.
- Les boutons `Voir les packs`, `Creer un compte` et `Se connecter` declenchent probablement des navigations.
- Les bulles `FR`, `GB`, `ES` sont des elements decoratifs cliquables ou des apercus de packs.

## Limites de l'analyse

- L'analyse repose uniquement sur une capture PNG, pas sur le code source.
- Les comportements interactifs ne peuvent pas etre verifies depuis l'image seule.
- Les routes, composants et schemas de donnees proposes sont inferes.
- Les valeurs statistiques affichees ne peuvent pas etre validees.
- Les etats non visibles ne sont pas observables :
  - menu mobile
  - hover/focus
  - erreurs de formulaire
  - modales
  - pages de destination
  - responsive mobile
- Le contenu sous le footer ou hors capture n'existe probablement pas ou n'est pas visible.

