````md
# 🌦️ Weather App (Open-Meteo)

## 📌 Panoramica del progetto
Questa è una semplice applicazione meteo scritta in Python che permette di ottenere le condizioni meteorologiche attuali a partire dal nome di una città.

L’app funziona in due passaggi:
1. Converte il nome della città in coordinate geografiche (latitudine e longitudine) tramite l’API di geocoding di Open-Meteo.
2. Usa queste coordinate per ottenere i dati meteo attuali tramite l’API forecast di Open-Meteo.

Il risultato finale è un oggetto JSON contenente le condizioni meteo oppure un messaggio di errore se la città non viene trovata.

---

## ⚙️ Istruzioni di installazione

### 1. Requisiti
- Python 3.7 o superiore
- Libreria `requests`

### 2. Installazione dipendenze
Installa la libreria necessaria eseguendo:

```bash
pip install requests
````

### 3. Download del progetto

Copia il file Python in una cartella locale, ad esempio:

```
weather_app.py
```

---

## 🚀 Guida all’utilizzo

1. Apri il terminale nella cartella del progetto.
2. Esegui il file Python:

```bash
python weather_app.py
```

3. Il programma chiamerà automaticamente la funzione:

```python
get_weather("Tokyo")
```

4. Riceverai in output un dizionario JSON con i dati meteo correnti.

### Esempio di utilizzo personalizzato

Puoi modificare la città direttamente nel codice:

```python
print(get_weather("Milan"))
print(get_weather("Rome"))
```

---

## 📤 Output di esempio

### Caso valido:

```json
{
  "latitude": 35.6895,
  "longitude": 139.6917,
  "current_weather": {
    "temperature": 22.5,
    "windspeed": 10.2,
    "weathercode": 0,
    "time": "2026-05-27T10:00"
  }
}
```

### Caso errore:

```
Città non trovata
```

---

## ✨ Funzionalità

* Conversione nome città → coordinate geografiche
* Recupero meteo in tempo reale
* Utilizzo di API gratuite (Open-Meteo)
* Output in formato JSON facile da leggere
* Gestione base degli errori

---

## ⚠️ Gestione degli errori

L’app gestisce alcuni casi di errore:

* ❌ Città non trovata: se l’API di geocoding non restituisce risultati
* ❌ Risposta API non valida: se manca il campo `results`
* ❌ Problemi di rete: possono causare errori nella richiesta HTTP

In caso di errore nella città, viene restituito:

```python
"Città non trovata"
```

---

## 🌐 Informazioni API

Questa applicazione utilizza le API gratuite di Open-Meteo:

### 🔎 Geocoding API

* Endpoint: `https://geocoding-api.open-meteo.com/v1/search`
* Scopo: convertire nomi di città in coordinate geografiche

### 🌦️ Forecast API

* Endpoint: `https://api.open-meteo.com/v1/forecast`
* Scopo: ottenere dati meteo attuali

Non è necessaria alcuna chiave API.

---

## 🔮 Miglioramenti futuri

Ecco alcune possibili estensioni del progetto:

* Supporto per input da riga di comando (CLI interattiva)
* Interfaccia grafica (GUI)
* Previsioni meteo per più giorni
* Migliore gestione degli errori HTTP (status code)
* Traduzione dei codici meteo in descrizioni (es. "sole", "pioggia")
* Cache delle città per ridurre chiamate API
* Supporto per unità di misura (°C / °F)

---

```
```
## Licenze e Dipendenze

Questo progetto utilizza la libreria [requests](https://requests.readthedocs.io/) con licenza **Apache 2.0**.

Vedi il file [LICENSE](LICENSE) per i termini della licenza e [ATTRIBUTIONS.md](ATTRIBUTIONS.md) per i dettagli sulle dipendenze.