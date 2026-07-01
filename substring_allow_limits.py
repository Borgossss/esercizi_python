'''
Scrivere una funzione Python che, data:
- una stringa string
- un dizionario max_occurrences le cui entry sono della forma:
    character -> int >= 0

restituisca la porzione più lunga di string che soddisfa la seguente condizione:
se un carattere 'c' della porzione di string in esame è in max_occurrences, 
allora il suo numero di occorrenze (nella porzione) è al massimo max_occurrences['c'].

Ad esempio, se:
- stringa = "ciao mondo"
- max_occurrences = {
    'i': 0,
    'o': 2
}

la funzione restituirà la porzione di 'stringa' più lunga che non contiene 
occorrenze di 'i' e contiene al massimo 2 occorrenze di 'o', ovvero:
"ao mond"

Attenzione: si chiede esplicitamente di implementare da zero tutte le eventuali 
funzioni ausiliarie necessarie, e di non utilizzare le funzionalità avanzate 
offerte dal tipo str di Python (se non gli operatori 'in', '[]', e la funzione 
len()).

Organizzare il programma di modo che:
 - definisca una opportuna funzione 
       substring_allow_limits(string:str, max_occurrences:dict[str,int])->str 
   che effettua il calcolo e restituisca il risultato
 - prenda l'input dell'utente da tastiera, 
   invochi la funzione e ne stampi il risultato a schermo.
'''


string = "ciao mondo"
max_occurences = {}

def substring_allow_limists(string:str, max_occurrences:dict[str,int])->str:
    for start in range(len(string)):
        l = len_sottostr_da(start, d)
        if l > max_occurences or max_l is None:
            max_l = l
    return max_l

substring_allow_limists()













