def bereken_totaal(aantal, prijs):
    return aantal * prijs

uitkomst = bereken_totaal(3, 2.5)
print(uitkomst)

uitkomst = bereken_totaal(5, 10)
print(uitkomst)

def is_bijna_op(aantal):
 return aantal >=1 and aantal < 5
print(is_bijna_op(3))
print(is_bijna_op(6))

def bereken_voorraad(producten):
   totaal = 0
   for artikel in producten:
      totaal = totaal + artikel["aantal"]
   return totaal 

voorraad = [
   {"naam": "Laptop", "aantal": 3},
   {"naam": "Muis", "aantal": 5},
   {"naam": "Printer", "aantal": 2}
] 

print(bereken_voorraad(voorraad)) 
