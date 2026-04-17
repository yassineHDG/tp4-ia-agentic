# 🧠 Guide Complet — TP Agentic RAG avec LangGraph

Ce document explique **toutes les étapes réalisées** depuis le début du TP jusqu’au chatbot fonctionnel avec LangGraph, RAG et Streamlit.

---

# 📁 1. Création du projet

### 📌 Terminal

```bash
mkdir agentic-rag-chatbot
cd agentic-rag-chatbot
```

---

# ⚙️ 2. Création de l’environnement virtuel (venv)

```bash
python -m venv venv
venv\Scripts\activate
```

---

# 📂 3. Création de l’arborescence

```powershell
mkdir resources
ni main.py, .env, .gitignore, requirements.txt, README.md
```

Structure obtenue :

```
agentic-rag-chatbot/
│
├── main.py
├── .env
├── .gitignore
├── requirements.txt
├── README.md
│
└── resources/
```

---

# 📦 4. Installation des dépendances

```bash
pip install -r requirements.txt
```

---

# 🔐 5. Configuration des variables d’environnement

### 📄 .env

```
OPENAI_API_KEY=sk-xxxx
LANGSMITH_API_KEY=lsv2_xxxx
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=agentic-rag
```

---

# 🧠 6. Implémentation du système RAG

### Étapes réalisées :

* Chargement des PDFs
* Découpage en chunks
* Création des embeddings
* Stockage dans ChromaDB
* Création du retriever

---

# 🔧 7. Création du Tool RAG

* Fonction `retriever_tool`
* Permet à l’agent d’interroger les documents

---

# 🤖 8. Création de l’Agent LangGraph

### Concepts utilisés :

* **State** → messages
* **Node agent** → appel LLM
* **Node tools** → exécution du retriever
* **Edges conditionnelles** → décider de continuer ou non

### Workflow :

```
START → agent → tools → agent → END
```

---

# 🔁 9. Logique Agentic (ReAct)

* LLM décide d’utiliser un tool
* Tool retourne le contexte
* LLM génère la réponse finale

---

# 🖥️ 10. Interface Streamlit

### Lancement

```bash
streamlit run main.py
```

Fonctionnalités :

* Interface chat
* Mémoire session
* Affichage des réponses

---

# 🧪 11. Test du chatbot

Exemples de requêtes :

```
résume le document
quelles sont les idées principales
```

---

# 🧠 12. Test avec LangGraph Studio

### Création fichier config

```bash
ni langgraph.json
```

### Contenu :

```json
{
  "dependencies": ["."],
  "graphs": {
    "agent": "./main.py:graph"
  },
  "env": "./.env"
}
```

### Lancement

```bash
langgraph dev
```

### Résultat :

* Visualisation du graphe
* Debug des étapes
* Suivi des tool calls

---

# 📊 13. Activation de LangSmith (optionnel mais recommandé)

Permet :

* Tracing des appels LLM
* Debug avancé
* Analyse du workflow

---



# 🎯 Résultat final

Le projet contient :

* ✅ Agent LangGraph
* ✅ RAG avec PDF
* ✅ Tool intelligent
* ✅ Interface Streamlit
* ✅ Visualisation avec LangGraph Studio
* ✅ Tracing avec LangSmith

---

# 🧠 Conclusion

Ce TP démontre :

* l’utilisation des agents avec LangGraph
* l’intégration du RAG dans un workflow agentique
* la capacité à construire une application IA complète

---

# ⚠️ Conseils

* Toujours vérifier `.env`
* Toujours activer `venv`
* Ne jamais push la clé API

---

