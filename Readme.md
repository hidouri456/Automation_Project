# Service REST avec Spring Boot

Ce projet est un exemple simple de service web RESTful créé avec Spring Boot. Il est basé sur le guide ["Building a RESTful Web Service"](https://spring.io/guides/gs/rest-service/) de Spring.

L'application expose un point de terminaison (endpoint) HTTP `/greeting` qui répond avec un message de salutation au format JSON.

## Prérequis

Avant de commencer, assurez-vous d'avoir installé les outils suivants sur votre machine :
- JDK 17 ou une version plus récente
- Apache Maven

## Démarrage rapide

Suivez ces étapes pour lancer le projet localement.

### 1. Cloner le dépôt

```bash
git clone <URL_DE_VOTRE_DEPOT>
cd gs-rest-service
```

### 2. Compiler le projet

Utilisez Maven pour compiler le projet et créer le fichier JAR exécutable.

```bash
mvn clean install
```

### 3. Lancer l'application

Vous pouvez lancer l'application de deux manières :

**Option 1 : Avec le plugin Spring Boot Maven**

```bash
mvn spring-boot:run
```

**Option 2 : En exécutant le fichier JAR**

```bash
java -jar target/gs-rest-service-0.0.1-SNAPSHOT.jar
```

Une fois lancée, l'application sera accessible à l'adresse `http://localhost:8080`.

## Utilisation

Le service expose un unique point de terminaison `GET /greeting`.

### Point de terminaison : `/greeting`

- **Méthode** : `GET`
- **Paramètre optionnel** : `name` (String) - Permet de personnaliser le message de salutation. La valeur par défaut est "World".

#### Exemples avec `curl`

1.  **Appel sans paramètre** :
    ```bash
    curl http://localhost:8080/greeting
    ```
    **Réponse :**
    ```json
    {"id":1,"content":"Hello, World!"}
    ```

2.  **Appel avec le paramètre `name`** :
    ```bash
    curl "http://localhost:8080/greeting?name=Utilisateur"
    ```
    **Réponse :**
    ```json
    {"id":2,"content":"Hello, Utilisateur!"}
    ```

## Lancer les tests

Pour exécuter les tests unitaires et d'intégration, utilisez la commande suivante :

```bash
mvn test
```

