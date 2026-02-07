# Projet Microservices – E-commerce (Bijoux & Accessoires)

Ce dépôt contient :
- Une première partie monolithique Flask (`app/`)
- Une architecture **microservices** avec JWT + Refresh Token + API Gateway

## Architecture Microservices

Client → API Gateway (5000)  
→ Auth Service (5001) – JWT / Refresh / Verify  
→ Produits Service (5002) – Liste des produits  
→ Commandes Service (5003) – Création de commandes  

Dossiers :
- `auth_service/`
- `produits_service/`
- `commandes_service/`
- `gateway/`

## Lancer les services

Ouvrir 4 terminaux :

```bash
cd auth_service
python app.py

cd produits_service
python app.py

cd commandes_service
python app.py

cd gateway
python gateway.py

Tester via la Gateway (PowerShell):

Produits:

(Invoke-WebRequest -Uri "http://127.0.0.1:5000/api/produits" -UseBasicParsing).Content

Login :

(Invoke-WebRequest -Uri "http://127.0.0.1:5000/api/login" `
  -Method POST `
  -Headers @{"Content-Type"="application/json"} `
  -Body '{"username":"ghita","password":"1234"}' `
  -UseBasicParsing).Content


Créer une commande (JWT):

(Invoke-WebRequest -Uri "http://127.0.0.1:5000/api/commande" `
  -Method POST `
  -Headers @{
      "Content-Type"="application/json";
      "Authorization"="Bearer VOTRE_ACCESS_TOKEN"
  } `
  -Body '{"total": 250}' `
  -UseBasicParsing).Content

Résultat attendu :
{"ok": true}


Auteur

Ghita Benlamin 
Classe 3TD

Ports : 
Gateway : 5000

Auth : 5001

Produits : 5002

Commandes : 5003