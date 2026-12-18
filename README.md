# Chancellor Automobile

Site responsive et PWA avec deux espaces commerciaux distincts.

- `index.html` : accueil avec la bannière officielle Chancellor.
- `vehicules.html` : recherche et demandes de véhicules. La bannière officielle est utilisée en visuel secondaire.
- `pieces.html` : catalogue de pièces et compatibilité véhicule. Le logo officiel avec pièces est affiché uniquement sur cette page.
- `assets/Logo automobile Chancellor mat premium.png` : logo officiel utilisé sur le site et comme source des icônes PWA.
- `assets/chancellor-logo-3d-transparent.png` : version sans fond blanc utilisée dans l'en-tête et le pied de page.
- `assets/chancellor-banner.png` : bannière officielle.
- `assets/chancellor-logo-original.png` : logo automobile avec pièces, réservé à la page pièces.

## Icônes PWA
La version transparente et les icônes `favicon-48.png`, `favicon-192.png`, `favicon-512.png`, `apple-touch-icon.png` et `favicon.ico` sont générées depuis le logo étincelant officiel par `scripts/generate-pwa-icons.py`. Le workflow GitHub Actions les régénère à partir du PNG source si celui-ci est remplacé.

## Contact
Dans `app.js`, renseigner `WHATSAPP_NUMBER` au format international sans +, espaces ou tirets. Sinon le formulaire copie le message au lieu de l'envoyer.

Aucun stock, tarif ou véhicule non confirmé n'est publié.


## Expérience premium et catalogue de démonstration
- Thème sombre / clair mémorisé entre les pages.
- Polices Barlow Condensed, Manrope et Space Grotesk avec fallback système.
- Carrousels glassmorphism horizontaux utilisables au toucher.
- Les véhicules réellement proposés sont centralisés dans `VEHICLE_STOCK` et affichés sur l’accueil et la page véhicules.
- 10 catégories de pièces avec 3 fiches fictives par catégorie.
- Noms, références, caractéristiques et prix fictifs : ils ne constituent ni stock ni offre réelle.
- La bannière, les logos et les photos de véhicules sont servis depuis le dossier `assets/`.


## English website and international services
- English pages: `/en/`, `/en/vehicles.html` and `/en/parts.html`.
- Language switch between French and English on all pages.
- Dedicated English PWA manifest and standalone entry point.
- Services: international freight, customs documentation, vehicle shipping, tracking, supplier payment coordination and import-export.
- Locations: Abu Dhabi, Dubai and Sharjah, United Arab Emirates.
- Main phone and WhatsApp: +225 07 57 60 82 93.
- Contact email: chancellor.keitaaircargo@gmail.com.

## Marketing, identité visuelle et SEO (décembre 2026)
- Les accueils français et anglais utilisent une bannière showroom dédiée : `assets/chancellor-banner-premium.webp`.
- Le logo officiel actuel `assets/Logo automobile Chancellor mat premium.png` est affiché séparément dans la bannière, avec un traitement visuel volontairement plus doux. Le fond ne contient plus l'ancien logo 3D lumineux.
- Les versions FR et EN mettent en avant la vente et la recherche de véhicules, les pièces détachées, l'accompagnement international et les contacts WhatsApp.
- Un accès WhatsApp flottant est disponible sur les pages du site.
- Les six pages principales possèdent des URL canoniques, des alternates hreflang FR/EN, des métadonnées Open Graph/Twitter et des données structurées JSON-LD.
- `robots.txt` déclare le sitemap `sitemap.xml`, qui répertorie les six pages principales et leurs correspondances linguistiques.
- Le cache du service worker est en version `chancellor-auto-v24` et précharge la nouvelle bannière.


## Correctifs et finition qualité (18 décembre 2026)
- Navigation desktop rétablie ; menu compact accessible sur tablette et mobile jusqu'à 960 px.
- Formulaire de pièces réparé : les sélecteurs marque / modèle / année correspondent au JavaScript.
- Logo officiel mat affiché sans recadrage ni assombrissement dans la bannière.
- Bannière optimisée servie directement en WebP, avec révisions CSS/JavaScript et cache PWA `chancellor-auto-v24`.
- Fenêtre d'installation non intrusive : affichage automatique uniquement lorsqu'une installation native est proposée ; aide manuelle accessible depuis le menu.
- Contrôles automatiques des liens locaux, ancres, identifiants HTML, manifestes et sitemap via GitHub Actions.
