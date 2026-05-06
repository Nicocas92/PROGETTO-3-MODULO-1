# PROGETTO 3 MODULO 1 

#Realizzare un sistema informatico per gestire le prenotazioni dei clienti. 
#Il sistema deve permettere di : 
#Memorizzare le informazioni dei clienti e dei viaggi prenotati
#Calcolare statistiche sulle vendite 
#Analizzare i dati con strumenti avanzati 
#Visualizzare i risultati in forma grafica 

#Parte 1 

nome = "Valerio"
eta = 35
saldo_conto = 1400.50
stato_vip = True
destinazioni = ["America", "Francia", "Inghilterra", "Asia", "Italia"]
prezzi_listino = {"America":1500, "Francia": 800, "Inghilterra": 950, "Asia": 2000, "Italia": 650}

#Parte 2 

class Cliente: 
    def __init__(self, nome, eta, stato_vip = False):
        self.nome = nome 
        self.eta = eta
        self.stato_vip = stato_vip

    
    def stampa_scheda_cliente(self):
        print(f"Nome cliente: {self.nome}\n Età cliente: {self.eta}\n Stato registrazione cliente: {self.stato_vip}\n")


class Viaggio:
    def __init__(self, destinazione, prezzo, durata_giorni, giorno_partenza):
        self.destinazione = destinazione 
        self.prezzo = prezzo
        self.durata_giorni = durata_giorni
        self.giorno_partenza = giorno_partenza


class Prenotazione:

    Registro_prenotazioni = [] 
    def __init__(self, Cliente_oggetto, Viaggio_oggetto):
        self.Cliente_oggetto = Cliente_oggetto
        self.Viaggio_oggetto = Viaggio_oggetto

        Prenotazione.Registro_prenotazioni.append(Cliente_oggetto.nome)


    def calcolo_preventivo (self):

        prezzo_listino = self.Viaggio_oggetto.prezzo

        if self.Cliente_oggetto.stato_vip == True:
            Preventivo_finale = prezzo_listino * 0.90
        else:
            Preventivo_finale = prezzo_listino
        
        return Preventivo_finale 


    def dettagli(self):
        print(f"Nome cliente: {self.Cliente_oggetto.nome}\n  Stato registrazione cliente: {self.Cliente_oggetto.stato_vip}\n  Destinazione scelta: {self.Viaggio_oggetto.destinazione}\n Preventivo finale: {self.calcolo_preventivo()}")

    

        
#Parte 3 

import numpy as np

prenotazioni_simulate = np.random.randint(200,2000, size = 100)

Prezzo_medio = prenotazioni_simulate.mean()
print(f"Prezzo medio: {Prezzo_medio}")

Prezzo_minimo = prenotazioni_simulate.min()
print(f"Prezzo minimo: {Prezzo_minimo}")
        
Prezzo_massimo = prenotazioni_simulate.max()
print(f"Prezzo massimo: {Prezzo_massimo}")

Deviazione_standard = prenotazioni_simulate.std()
print(f"Deviazione standard: {Deviazione_standard}")

Sopra_media = (prenotazioni_simulate > Prezzo_medio).sum()

Percentuale_sopra_media = (Sopra_media / prenotazioni_simulate.size) * 100
print(f"Percentuale sopra la media: {Percentuale_sopra_media}")


#Parte 4 

import pandas as pd 

#creazione oggetti
"""
Cliente1 = Cliente("Mario", 46,False)
Cliente2 = Cliente("Roberto", 35,True)
Cliente3 = Cliente("Giovanna", 65,False)
Cliente4 = Cliente("Alessandro", 23,True)
Cliente5 = Cliente("Francesca", 38,False)

Viaggio1 = Viaggio("America", 1500, 15,"Lunedi")
Viaggio2 = Viaggio("Asia", 2000, 15,"Martedi")
Viaggio3 = Viaggio("Italia", 650, 8,"Mercoledi")
Viaggio4 = Viaggio("Francia", 800, 7,"Giovedi")
Viaggio5 = Viaggio("Inghilterra", 900, 10,"Venerdi")

Prenotazione1 = Prenotazione(Cliente1, Viaggio1)
Prenotazione1.calcolo_preventivo()
Prenotazione1.dettagli()

Prenotazione2 = Prenotazione(Cliente2, Viaggio2)
Prenotazione2.calcolo_preventivo()
Prenotazione2.dettagli()

Prenotazione3 = Prenotazione(Cliente3, Viaggio3)
Prenotazione3.calcolo_preventivo()
Prenotazione3.dettagli()

Prenotazione4 = Prenotazione(Cliente4, Viaggio4)
Prenotazione4.calcolo_preventivo()
Prenotazione4.dettagli()
        
Prenotazione5 = Prenotazione(Cliente5, Viaggio5)
Prenotazione5.calcolo_preventivo()
Prenotazione5.dettagli()   
        
        
registro_prenotazioni = {"Cliente": [Cliente1.nome, Cliente2.nome, Cliente3.nome, Cliente4.nome, Cliente5.nome], "Destinazione": [Viaggio1.destinazione, Viaggio2.destinazione, Viaggio3.destinazione, Viaggio4.destinazione, Viaggio5.destinazione], "Prezzo": [Viaggio1.prezzo, Viaggio2.prezzo, Viaggio3.prezzo, Viaggio4.prezzo, Viaggio5.prezzo], "Giorno_partenza": [Viaggio1.giorno_partenza, Viaggio2.giorno_partenza, Viaggio3.giorno_partenza, Viaggio4.giorno_partenza, Viaggio5.giorno_partenza], "Durata": [Viaggio1.durata_giorni, Viaggio2.durata_giorni, Viaggio3.durata_giorni, Viaggio4.durata_giorni, Viaggio5.durata_giorni], "Incasso": [Prenotazione1.calcolo_preventivo(), Prenotazione2.calcolo_preventivo(), Prenotazione3.calcolo_preventivo(), Prenotazione4.calcolo_preventivo(), Prenotazione5.calcolo_preventivo()]}        
        
df = pd.DataFrame(registro_prenotazioni)
print(df)

totale_incasso = df["Incasso"].sum()
print(f"L'incasso totale dell'Agenzia è: {totale_incasso} €")

incasso_medio = df["Incasso"].mean()
print(f"L'incasso medio dell'Agenzia è: {incasso_medio} €")

classifica_destinazioni = df["Destinazione"].value_counts().head(3)
print(f"Le destinazioni più scelte sono: {classifica_destinazioni}")


#Parte 5 Matplotlib
 

lista_destinazioni = df["Destinazione"].tolist()

lista_incassi = df["Incasso"].tolist()

lista_giorni_partenza = df["Giorno_partenza"].tolist()

import matplotlib.pyplot as plt

#grafico a barre

plt.figure(figsize =(8,5))
plt.bar(lista_destinazioni, lista_incassi, color = "skyblue")
plt.title("Analisi incassi per destinazioni")
plt.xlabel("Destinazioni viaggi")
plt.ylabel("Incassi")
plt.show()

#grafico a linee

plt.figure(figsize= (8,5))
plt.plot(lista_giorni_partenza, lista_incassi, color = "orange")
plt.title("Andamento giornaliero degli incassi")
plt.xlabel("Giorni di partenza")
plt.ylabel("Incasso per giorni")
plt.show()

#grafico a torta

plt.figure(figsize=(8,5))
plt.pie(lista_incassi, labels = lista_destinazioni, autopct = '%1.1f%%')
plt.title("Percentuali vendite per destinazione")
plt.show()

"""

#Parte 6 Analisi avanzata 

Cliente1 = Cliente("Mario", 46,False)
Cliente2 = Cliente("Roberto", 35,True)
Cliente3 = Cliente("Giovanna", 65,False)
Cliente4 = Cliente("Alessandro", 23,True)
Cliente5 = Cliente("Francesca", 38,False)
Cliente6 = Cliente("Carlo", 55,True)
Cliente7 = Cliente("Maria", 38,False)
Cliente8 = Cliente("Giuseppe", 22,True)
Cliente9 = Cliente("Kevin", 44,False)
Cliente10 = Cliente("Paolo", 52,True)
Cliente11 = Cliente("Giorgio", 70,False)
Cliente12 = Cliente("Giada", 18,True)
Cliente13 = Cliente("Chiara", 38,False)
Cliente14 = Cliente("Alice", 34,False)


Viaggio1 = Viaggio("New York", 1500, 15,"Lunedi")
Viaggio2 = Viaggio("Pechino", 2000, 15,"Martedi")
Viaggio3 = Viaggio("Roma", 650, 5,"Mercoledi")
Viaggio4 = Viaggio("Parigi", 800, 7,"Giovedi")
Viaggio5 = Viaggio("Madrid", 900, 5,"Venerdi")
Viaggio6 = Viaggio("Londra", 1000, 5,"Lunedi")
Viaggio7 = Viaggio("Tokio", 2500, 10,"Giovedi")
Viaggio8 = Viaggio("Los Angeles", 1500, 7,"Venerdi")
Viaggio9 = Viaggio("Egitto", 1800, 8,"Mercoledi")
Viaggio10 = Viaggio("Namibia", 1950, 8,"Martedi")

Prenotazione1 = Prenotazione(Cliente1, Viaggio1)
Prenotazione1.calcolo_preventivo()

Prenotazione2 = Prenotazione(Cliente1, Viaggio4)
Prenotazione2.calcolo_preventivo()

Prenotazione3 = Prenotazione(Cliente2, Viaggio3)
Prenotazione3.calcolo_preventivo()

Prenotazione4 = Prenotazione(Cliente3, Viaggio2)
Prenotazione4.calcolo_preventivo()

Prenotazione5 = Prenotazione(Cliente4, Viaggio2)
Prenotazione5.calcolo_preventivo()

Prenotazione6 = Prenotazione(Cliente4, Viaggio5)
Prenotazione6.calcolo_preventivo()

Prenotazione7 = Prenotazione(Cliente5, Viaggio6)
Prenotazione7.calcolo_preventivo()

Prenotazione8 = Prenotazione(Cliente6, Viaggio5)
Prenotazione8.calcolo_preventivo()

Prenotazione9 = Prenotazione(Cliente7, Viaggio7)
Prenotazione9.calcolo_preventivo()

Prenotazione10 = Prenotazione(Cliente8, Viaggio8)
Prenotazione10.calcolo_preventivo()

Prenotazione11 = Prenotazione(Cliente5, Viaggio7)
Prenotazione11.calcolo_preventivo()

Prenotazione12 = Prenotazione(Cliente9, Viaggio9)
Prenotazione12.calcolo_preventivo()

Prenotazione13 = Prenotazione(Cliente10, Viaggio10)
Prenotazione13.calcolo_preventivo()

Prenotazione14 = Prenotazione(Cliente11, Viaggio8)
Prenotazione14.calcolo_preventivo()

Prenotazione15 = Prenotazione(Cliente12, Viaggio1)
Prenotazione15.calcolo_preventivo()

Prenotazione16 = Prenotazione(Cliente12, Viaggio8)
Prenotazione16.calcolo_preventivo()

Prenotazione17 = Prenotazione(Cliente13, Viaggio9)
Prenotazione17.calcolo_preventivo()

Prenotazione18 = Prenotazione(Cliente14, Viaggio5)
Prenotazione18.calcolo_preventivo()

Prenotazione19 = Prenotazione(Cliente13, Viaggio4)
Prenotazione19.calcolo_preventivo()

import pandas as pd
categorie_viaggi = {"Europa":[Viaggio3,Viaggio4, Viaggio5, Viaggio6], "Asia":[Viaggio2, Viaggio7], "America":[Viaggio1, Viaggio8], "Africa":[Viaggio9,Viaggio10]}

Analisi_viaggi = []

for categorie, lista_viaggi in categorie_viaggi.items():
    for v in lista_viaggi:
        Analisi_viaggi.append({"Categoria":categorie, "Prezzo":v.prezzo, "Durata":v.durata_giorni})

Analisi_viaggidf = pd.DataFrame(Analisi_viaggi)
Incasso_totale = Analisi_viaggidf.groupby("Categoria")["Prezzo"].sum()
Incasso_medio_viaggi = Analisi_viaggidf.groupby("Categoria")["Prezzo"].mean()
Durata_media_viaggi = Analisi_viaggidf.groupby("Categoria")["Durata"].mean()
print(Analisi_viaggidf)
print(Incasso_medio_viaggi)
print(Incasso_totale)
print(Durata_media_viaggi)

#salvataggio del Dataframe in un csv

Analisi_viaggidf.to_csv("prenotazioni_analizzate.csv")


#Parte 7 Estensioni 

#Ho inserito una lista vuota nella classe prenotazioni e ho messo nel metodo init un comando automatico che aggiunge il nome del cliente alla lista ogni volta che si crea un oggetto prenotazioni 
#ora trasformo la lista in un dataframe su cui faro il calcolo 

Registro_prenotazionidf = pd.DataFrame(Prenotazione.Registro_prenotazioni, columns=["Nome cliente"])

def migliori_clienti(n):
    conteggio_clienti = Registro_prenotazionidf["Nome cliente"].value_counts()

    risultato = conteggio_clienti.head(n)

    print(risultato)

migliori_clienti(3)

import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize = (8,5))
ax.bar(Incasso_medio_viaggi.index,Incasso_medio_viaggi, color = "lightblue", label = "Incasso medio", alpha = 0.8 )
ax.plot(Durata_media_viaggi.index, Durata_media_viaggi, color = "red", label = "Durata media")
ax.set_title("Analisi costo medio a confronto con la durata del viaggio")
ax.legend()
plt.show()






