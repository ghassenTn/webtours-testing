# PRD — Web Tours (à téléverser dans TestSprite)

## 1. Présentation

Web Tours est un site de réservation de vols en ligne. Un visiteur peut
créer un compte, se connecter, rechercher des vols entre 10 villes,
choisir un vol aller (et retour), payer par carte bancaire, recevoir une
facture et retrouver ses réservations dans un itinéraire personnel.

- Page d'accueil : `/WebTours/index.htm` (frames : en-tête, navigation, contenu)
- Villes supportées : Denver, Frankfurt, London, Los Angeles, Paris,
  Portland, San Francisco, Seattle, Sydney, Zurich
- 4 horaires de vols par jour (8h, 13h, 17h, 23h), compagnie « Blue Sky Air »
- Classes : Coach (×1), Business (×1,45), First (×1,875)
- Prix affichés par vol, ex. Denver→Paris Coach 8h = 350 $
- Total facture = (prix aller + prix retour) × nombre de passagers

## 2. Acteurs

- **Visiteur** : arrive sur la page d'accueil, peut s'inscrire ou se connecter.
- **Utilisateur connecté** : recherche des vols, achète, consulte et
  supprime ses réservations dans son itinéraire.
- **Administrateur** : page `admin.pl` de configuration du serveur
  (accès réservé à l'administrateur).

## 3. Fonctionnalités attendues

### 3.1 Accueil et navigation
- La page d'accueil affiche le message de bienvenue et le lien
  « sign up now » vers le formulaire d'inscription.
- La barre de navigation affiche le formulaire de connexion
  (username / password) quand l'utilisateur n'est pas connecté,
  et le menu (Flights, Itinerary, Home, SignOff) quand il l'est.

### 3.2 Inscription
- Formulaire « Customer Profile » : username, mot de passe + confirmation,
  prénom, nom, adresse, ville/état/code postal.
- Après inscription : message de bienvenue et session ouverte.
- Username déjà pris → message « Your username is taken ».
- Mots de passe différents → message « Your password is invalid ».
- Username avec caractères non alphanumériques → refus.

### 3.3 Connexion / déconnexion
- Bon couple username/mot de passe → page d'accueil personnalisée
  « Welcome, <username> » et menu connecté.
- Mauvais mot de passe ou compte inexistant → page « Incorrect Password ».
- Le mot de passe saisi ne doit jamais apparaître dans les adresses (URL).
- SignOff : la session se ferme, l'itinéraire redevient vide.

### 3.4 Recherche de vols
- Champs : ville de départ, ville d'arrivée, date de départ, date de
  retour, nombre de passagers (1 à 9), aller-retour ou aller simple,
  préférence de siège (Aisle / Window / None), type de siège
  (First / Business / Coach).
- Résultat : liste des vols avec numéro, horaire et prix.
- La classe Business coûte plus cher que Coach.
- Dates dans le passé, retour avant le départ, ou ville de départ
  identique à la ville d'arrivée : recherche refusée avec un message clair.
- Nombre de passagers à 0, négatif ou non numérique : refusé.

### 3.5 Achat et facture
- Écran de paiement : un champ par passager, carte bancaire et
  date d'expiration, total affiché avant paiement.
- Après achat : facture « Reservation Made! » détaillée
  (vols, classe, passagers, total = (aller + retour) × passagers,
  total débité de la carte, solde 0,00).
- Carte vide, non numérique ou expiration invalide : achat refusé.
- L'achat sans être connecté doit être refusé.

### 3.6 Itinéraire
- L'utilisateur connecté voit uniquement ses propres réservations
  (bloc « Flight Transaction Summary » par réservation, avec passagers).
- Sans réservation : message « No flights have been reserved ».
- Suppression d'une réservation cochée depuis l'itinéraire.
- Les données saisies (noms, adresses) sont affichées de manière sûre,
  sans exécution de code injecté.

### 3.7 Administration
- `/cgi-bin/admin.pl` réservé à l'administrateur authentifié :
  sans authentification, accès refusé (401/403 ou redirection login).

## 4. Règles métier

- Prix d'un vol = tarif de base du trajet × coefficient horaire
  (8h ×1,10 ; 13h ×0,98 ; 17h ×1,04 ; 23h ×0,90) × coefficient de classe.
- Un utilisateur ne voit jamais les réservations d'un autre utilisateur.
- Les pages protégées (recherche, achat, itinéraire, administration)
  exigent une session connectée valide.
