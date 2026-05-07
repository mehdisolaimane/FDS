# Analyse de capture - LingoPacks Signup Page

## Page detectee

La capture analysee montre une page ou un panneau de creation de compte pour **LingoPacks**.

Fichier source utilise :
- `signuppages.png`

Note :
- Le fichier demande `signuppage.png` n'existe pas dans le dossier courant.
- Le fichier disponible correspondant est `signuppages.png`.
- L'analyse n'est pas basee sur `images.png`.

Type probable :
- Page d'inscription
- Formulaire de creation de compte
- Etape pre-achat ou onboarding

## Sections UI visibles

### Panneau d'inscription

Elements visibles :
- Titre : `Créer un compte`
- Texte : `Rejoignez plus de 7 200 étudiants certifiés.`
- Formulaire dans un panneau bleu nuit
- Scrollbar verticale, indiquant que le formulaire continue sous la zone visible

### Champs visibles

- `Prénom` avec exemple `Sophie`
- `Nom` avec exemple `Martin`
- `Adresse email` avec placeholder `vous@exemple.com`
- `Téléphone` avec placeholder `+33 6 12 34 56 78`
- `Ville` avec exemple `Paris`
- `Pays` avec valeur selectionnee `MA Maroc`
- `Mot de passe` avec placeholder `Minimum 8 caractères`

### Arriere-plan

La partie droite montre un fond sombre avec formes colorees floues, probablement decoratives.

## Composants UI probables

- `SignupPage`
- `SignupPanel`
- `SignupForm`
- `FormRow`
- `TextInput`
- `EmailInput`
- `PhoneInput`
- `CountrySelect`
- `PasswordInput`
- `SubmitButton` probablement plus bas, non visible
- `LoginRedirect` probable, non visible
- `BackgroundVisual`

## Donnees affichees

```ts
const visibleFields = [
  { name: "firstName", label: "Prénom", placeholder: "Sophie", type: "text" },
  { name: "lastName", label: "Nom", placeholder: "Martin", type: "text" },
  { name: "email", label: "Adresse email", placeholder: "vous@exemple.com", type: "email" },
  { name: "phone", label: "Téléphone", placeholder: "+33 6 12 34 56 78", type: "tel" },
  { name: "city", label: "Ville", placeholder: "Paris", type: "text" },
  { name: "country", label: "Pays", selectedValue: "MA Maroc", type: "select" },
  { name: "password", label: "Mot de passe", placeholder: "Minimum 8 caractères", type: "password" }
];
```

Texte marketing :
- `Créer un compte`
- `Rejoignez plus de 7 200 étudiants certifiés.`

## Flux utilisateur probables

### Creation de compte

1. L'utilisateur renseigne ses informations personnelles.
2. Il selectionne son pays.
3. Il definit un mot de passe.
4. Il descend dans le formulaire.
5. Il soumet la creation de compte.
6. Le systeme cree le compte ou affiche des erreurs.

### Inscription apres choix d'un pack

1. L'utilisateur choisit un pack.
2. Il est redirige vers la creation de compte.
3. Le compte est cree et associe au pack.
4. L'utilisateur poursuit vers paiement ou onboarding.

### Verification email

1. Le compte est cree.
2. Un email de verification est envoye.
3. L'utilisateur valide son email.
4. Le compte devient actif.

## System Design Map

### Frontend

Routes probables :

```txt
/signup
/login
/packs
/checkout
/verify-email
/dashboard
```

Structure probable :

```txt
SignupPage
  BackgroundVisual
  SignupPanel
    SignupHeader
    SignupForm
      FormRow
        TextInput firstName
        TextInput lastName
      EmailInput
      PhoneInput
      FormRow
        TextInput city
        CountrySelect
      PasswordInput
      SubmitButton
```

### Backend

Services probables :
- Authentification
- Creation de compte
- Validation email
- Profil utilisateur
- Association pack/utilisateur

Entites probables :

```ts
type User = {
  id: string;
  firstName: string;
  lastName: string;
  email: string;
  phone?: string;
  city?: string;
  countryCode?: string;
  emailVerified: boolean;
  createdAt: string;
};
```

API possible :

```txt
POST /api/auth/signup
POST /api/auth/login
POST /api/auth/verify-email
GET  /api/countries
```

## Hypotheses d'implementation

- Le formulaire est scrollable et continue sous la capture.
- Les valeurs visibles semblent etre des placeholders ou exemples.
- Le pays `MA Maroc` suggere une liste de pays avec code.
- Le mot de passe exige au moins 8 caracteres.
- La page peut etre utilisee avant un achat pour creer le compte client.

## Limites de l'analyse

- FDS n'est pas disponible localement.
- Le fichier exact `signuppage.png` est absent.
- L'analyse utilise `signuppages.png`, le seul fichier signup trouve.
- La partie basse du formulaire n'est pas visible.
- Les boutons, conditions, liens secondaires et messages d'erreur sont inferes.
- Aucun code source, DOM, CSS ou comportement JavaScript n'a ete inspecte.
