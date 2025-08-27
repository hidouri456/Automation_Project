# Automatisation de Remplissage de Formulaire avec Selenium

Ce projet est un script Python qui automatise le remplissage d'un formulaire web à plusieurs pages en utilisant Selenium. Il lit les données à partir d'un fichier CSV, soumet le formulaire pour chaque entrée, et enregistre le statut de chaque soumission (succès ou échec) dans une base de données SQLite.

## Fonctionnalités

- Lecture des données d'entrée depuis un fichier CSV.
- Navigation et remplissage d'un formulaire web multi-pages.
- Gestion des erreurs et mécanisme de tentatives multiples (retry) en cas d'échec.
- Journalisation (logging) détaillée des actions et des erreurs dans un fichier de log.
- Suivi des soumissions dans une base de données SQLite pour la persistance et l'analyse.
- Configuration centralisée via un fichier `config.py`.

## Prérequis

Avant de commencer, assurez-vous d'avoir installé les outils suivants sur votre machine :
- Python 3.8+
- Le navigateur web Google Chrome

## Installation et Configuration

### 1. Cloner le dépôt

```bash
git clone <URL_DE_VOTRE_DEPOT>
cd <NOM_DU_DOSSIER_PROJET>
```

### 2. Installer les dépendances

Il est recommandé de créer un environnement virtuel pour isoler les dépendances du projet.

Créez un fichier `requirements.txt` à la racine de votre projet avec le contenu suivant :

```txt
selenium
```

Ensuite, installez les dépendances à l'aide de pip :

```bash
pip install -r requirements.txt
```
> **Note** : Depuis la version 4.6.0, Selenium gère automatiquement le téléchargement de ChromeDriver si celui-ci n'est pas trouvé sur votre système.

### 3. Configurer le projet

Ouvrez et modifiez le fichier `config.py` pour qu'il corresponde à votre environnement et à vos besoins :

- `FORM_URL`: L'URL complète du formulaire web à automatiser.
- `CSV_PATH`: Le chemin d'accès à votre fichier de données `.csv`.
- `DB_NAME`: Le nom du fichier de la base de données SQLite qui sera créé (ex: `submissions.db`).
- `MAX_RETRIES`: Le nombre de tentatives en cas d'échec de soumission.
- `LOG_FILE`: Le nom du fichier où les logs seront enregistrés.

### 4. Préparer le fichier de données CSV

Assurez-vous que votre fichier CSV (défini dans `CSV_PATH`) possède les en-têtes de colonne attendus par le script. Basé sur `form_automation.py`, les colonnes requises sont :

`last_name,first_name,age,gender,occupation,birth_date`

## Utilisation

Une fois l'installation et la configuration terminées, vous pouvez lancer le script d'automatisation avec la commande suivante :

```bash
python form_automation.py
